"""Generate standalone Blood benchmarks in a temporary copy of the package."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import sys

import reference_core
from receipts import executions
import toolchain


ROOT = Path(__file__).resolve().parents[1]
HELPERS = """
namespace html_dsl

priv fn repeated(unit: str, count: u64) -> str {
    let output = ""
    for _ in 0..count { output.push(unit) }
    output
}

priv fn level0(mut h: Builder) { h.text("") }
"""
# Blood 0.0.20 rejects recursive callback linking. Generate a finite chain
# of named calls so every measured level still takes the real element path.
for depth in range(1, 101):
    HELPERS += f'priv fn level{depth}(mut h: Builder) {{ element(mut h, "div", [], level{depth-1}) }}\n'


def workloads():
    # Build inputs and independent expected strings outside the timed loop.
    for name, unit, expected, count in [
        ("empty", "", "", 0),
        ("plain1k", "abcdefghij", "abcdefghij", 100),
        ("plain10k", "abcdefghij", "abcdefghij", 1000),
        ("plain100k", "abcdefghij", "abcdefghij", 10000),
        ("plain1m", "abcdefghij", "abcdefghij", 100000),
        ("escape", "&<>\"'", "&amp;&lt;&gt;&quot;&#39;", 1000),
        ("unicode", "é漢🙂", "é漢🙂", 1000),
    ]:
        setup = f"let input = repeated({json.dumps(unit, ensure_ascii=False)}, {count})"
        yield name, setup, "h.text(input)", expected, count
    yield "numbers", "", "for _ in 0..1000 { h.i64(-42)\n h.u64(17) }", "-4217", 1000
    for depth in (10, 100):
        yield f"depth{depth}", "", f"level{depth}(mut h)", "<div>" * depth + "</div>" * depth, 1
    setup = 'let .Ok(child) = fragment { h => h.text("A&B") } else { assert false\n return }'
    yield "reuse", setup, "for _ in 0..1000 { h.insert(child) }", "A&amp;B", 1000
    for count in (10, 100, 1000):
        body = f'for _ in 0..{count} {{ void_element(mut h, "input", [.Size(20)]) }}'
        yield f"attrs{count}", "", body, '<input size="20">', count


# Each pair has the same independently specified serialization.
HELPERS += 'priv fn nested0(mut h: Builder) { h.text("") }\n'
for depth in range(1, 101):
    HELPERS += f'priv fn nested{depth}(mut h: Builder) {{ h.div(Attrs.new(), nested{depth-1}) }}\n'


def element_workloads():
    pairs = [
        ("rows", '<tr><td>42</td></tr>' * 1000,
         'for _ in 0..1000 { h.tr { h => h.td("42") } }',
         'for _ in 0..1000 { element(mut h, "tr", []) { h => element(mut h, "td", []) { h => h.text("42") } } }'),
        ("inline", '<mark>&amp;</mark>' * 10000,
         'for _ in 0..10000 { h.mark("&") }',
         'for _ in 0..10000 { element(mut h, "mark", []) { h => h.text("&") } }'),
        ("nested", "<div>" * 100 + "</div>" * 100, 'nested100(mut h)', 'level100(mut h)'),
        ("choices", "<select>" + "<option>X</option>" * 1000 + "</select>",
         'h.select { h => for _ in 0..1000 { h.option("X") } }',
         'element(mut h, "select", []) { h => for _ in 0..1000 { text_element(mut h, "option", [], "X") } }'),
        ("cells", '<th class="n" scope="row" colspan="2" rowspan="3">X</th>' * 1000,
         'for _ in 0..1000 { h.th("X", .{ attrs: .class("n"), scope: .Some(.Row), colspan: .Some(2), rowspan: .Some(3) }) }',
         'for _ in 0..1000 { element(mut h, "th", [.Class { value: "n", enabled: true }, .Scope("row"), .Colspan(2), .Rowspan(3)]) { h => h.text("X") } }'),
        ("mixed", '<ruby>漢&amp;<rt>かん🙂</rt></ruby>' * 1000,
         'for _ in 0..1000 { h.ruby { h => h.text("漢&"); h.rt("かん🙂") } }',
         'for _ in 0..1000 { element(mut h, "ruby", []) { h => h.text("漢&"); element(mut h, "rt", []) { h => h.text("かん🙂") } } }'),
    ]
    for name, expected, public, primitive in pairs:
        for mode, body in (("public", public), ("primitive", primitive)):
            yield f"{name}_{mode}", "", body, expected, 1


def generate(name, setup, body, expected, count, reserve):
    size = len(expected.encode()) * count
    label = f"{name}_{'reserved' if reserve else 'default'}_{size}"
    create = f"Builder.with_capacity({size})" if reserve else "Builder.new()"
    render = f"let h = {create}\n    {body}"
    return f"""
test "preflight {label}" {{
    {setup}
    {render}
    let expected = repeated({json.dumps(expected, ensure_ascii=False)}, {count})
    assert h.finish() is .Ok(v) && v.len() == {size} && v.read() == expected
}}

pub fn bench_{label}(mut b: std.perf.Bencher) -> u64 {{
    {setup.replace("return", "return 0")}
    let total = 0u64
    while b.step() {{
        {render}
        if h.finish() is .Ok(v) {{ total = total.wrapping_add(v.len() + 1) }} else {{ assert false }}
    }}
    total
}}
"""


def attribute_cases(counts=(5, 10, 25, 50, 100), prefix="k"):
    for count in counts:
        expected = '<div' + ''.join(f' data-{prefix}{i}="v"' for i in range(count)) + '></div>'
        for duplicate in (False, True):
            label = "data" if prefix == "k" else "long_data"
            name = f"{label}_{count}_{'duplicate' if duplicate else 'valid'}"
            setup = f"""let items = Attrs.new()
    for i in 0..{count} {{
        let key = "{prefix}"
        std.text.push_u64(mut key, i)
        items = items.data(key, "v")
    }}"""
            if duplicate:
                setup += f'\n    items = items.data("{prefix}0", "v")'
            check = 'is .Err(.DuplicateAttribute)' if duplicate else f'is .Ok(v) && v.read() == {json.dumps(expected)}'
            trace = 'is .Err(.DuplicateAttribute)' if duplicate else 'is .Ok(_)'
            yield f"""
test "preflight {name}" {{
    {setup}
    assert fragment {{ h => h.div(items) {{ _ => }} }} {check}
}}

pub fn bench_{name}(mut b: std.perf.Bencher) -> u64 {{
    {setup}
    let total = 0u64
    while b.step() {{
        if (fragment {{ h => h.div(items) {{ _ => }} }}) {trace} {{ total += 1 }} else {{ assert false }}
    }}
    total
}}
"""


def component_helpers():
    # Compile the actual client candidates against the same builder as the direct calls.
    source = (ROOT / "examples/components/iteration.blood.example").read_text()
    return source.removeprefix("namespace client").replace("html_dsl.Builder", "Builder") + """
priv fn badge(mut h: Builder) { h.small("A&B") }
priv fn profile_card(mut h: Builder) { h.article { h => badge(mut h) } }
priv fn row_view(mut h: Builder, n: u64) { h.tr { h => h.td_block { h => h.u64(n) } } }
priv fn frame(mut h: Builder, child: (mut Builder) -> ()) {
    h.header { h => h.text("H") }
    h.main_block(child)
    h.footer { h => h.text("F") }
}
priv fn styled(mut h: Builder, defaults: Attrs, options: Attrs) {
    h.div(Attrs.combine(defaults, options)) { h => badge(mut h) }
}
"""


def component_cases(selected):
    rows = "let rows: Vec<u64> = []\n    for _ in 0..10000 { rows.push(7) }"
    badge = "<small>A&amp;B</small>"
    card = f"<article>{badge}</article>"
    # name, common setup, direct, component, expected unit, repetitions
    pairs = [
        ("badge", "", 'h.small("A&B")', "badge(mut h)", badge, 1),
        ("nested", "", 'h.section { h => h.article { h => h.small("A&B") } }',
         'h.section { h => profile_card(mut h) }', f"<section>{card}</section>", 1),
        ("cards", "", 'for _ in 0..1000 { h.article { h => h.small("A&B") } }',
         "for _ in 0..1000 { profile_card(mut h) }", card, 1000),
        ("rows", rows, "for n in rows { row_view(mut h, n) }",
         "each_or_else(mut h, rows, { _ => }, row_view)", "<tr><td>7</td></tr>", 10000),
        ("separated", rows,
         'for i in 0..rows.len() { if i > 0 { h.text("/") }; h.u64(rows[i]) }',
         'let _ = separated(mut h, rows, { _ => true }, { h => h.text("/") }) { h, n, _ => h.u64(n) }',
         "/".join(["7"] * 10000), 1),
        ("layout", "",
         'h.header { h => h.text("H") }; h.main_block { h => h.article { h => h.small("A&B") } }; h.footer { h => h.text("F") }',
         'frame(mut h, profile_card)', f"<header>H</header><main>{card}</main><footer>F</footer>", 1),
        ("reuse", 'let .Ok(child) = fragment(badge) else { assert false\n return }',
         "for _ in 0..1000 { badge(mut h) }", "for _ in 0..1000 { h.insert(child) }", badge, 1000),
        ("forward", 'let base = Attrs.class("card")\n    let extra = Attrs.id("offer")',
         'h.div(Attrs.class("card").with_id("offer")) { h => badge(mut h) }',
         "styled(mut h, base, extra)", f'<div id="offer" class="card">{badge}</div>', 1),
    ]
    if selected and selected not in {pair[0] for pair in pairs}:
        raise SystemExit(f"Unknown component pair: {selected}")
    for name, setup, direct, component, expected, count in pairs:
        if selected and selected != name:
            continue
        for mode, body in (("direct", direct), ("component", component)):
            yield generate(f"{name}_{mode}", setup, body, expected, count, False)


def form_cases():
    # Keep expected bytes independent of the Blood implementation.
    for name in ("login", "registration"):
        src = (ROOT / f"examples/{name}-form.blood.example").read_text()
        body, expected = src.split("let result = html_dsl.fragment { h =>\n")[1].split(
            "\n    }\n    assert result is .Ok(v) && v.read() == ")
        setup = 'let email = "a&b@example.org"' if name == "registration" else ""
        yield generate(name, setup, body, json.loads(expected.splitlines()[0]), 1, False)
    for count in (50, 500):
        setup = f"""let ids: Vec<str> = []
    for i in 0..{count} {{
        let id = "field"
        std.text.push_u64(mut id, i)
        ids.push(move id)
    }}"""
        body = 'for id in ids { h.input(id, .Text, .{ required: true }) }'
        expected = ''.join(f'<input id="field{i}" type="text" required>' for i in range(count))
        yield generate(f"fields{count}", setup, body, expected, 1, False)
    for count in (1000, 10000):
        body = 'h.select { h => for _ in 0..%d { h.option("X") } }' % count
        expected = '<select>' + '<option>X</option>' * count + '</select>'
        yield generate(f"select{count}", "", body, expected, 1, False)
    yield generate("dense", "", 'h.input("x", .Text, .{ name: .Some("q"), value: .Some("A&B"), '
                   'required: true, placeholder: .Some("Search"), size: .Some(20), minlength: .Some(1), '
                   'maxlength: .Some(50), pattern: .Some(".+"), autocomplete: .Some(.Off) })',
                   '<input id="x" type="text" name="q" value="A&amp;B" required placeholder="Search" '
                   'size="20" minlength="1" maxlength="50" pattern=".+" autocomplete="off">', 1, False)
    yield """
priv fn late_failure() -> Result<Html, RenderError> {
    fragment { h =>
        for _ in 0..500 { h.button("OK") }
        h.input("file", .File, .{ value: .Some("invalid") })
    }
}
test "preflight late_failure" {
    assert late_failure() is .Err(.UnsupportedAttribute)
}
pub fn bench_late_failure(mut b: std.perf.Bencher) -> u64 {
    let count = 0u64
    while b.step() {
        if late_failure() is .Err(.UnsupportedAttribute) { count += 1 } else { assert false }
    }
    count
}
"""


def runtime_cases():
    # Keep both renderers inside the same callback boundary.
    cases = [case for case in workloads() if case[0] in
             ("empty", "plain1m", "escape", "depth100", "reuse", "numbers", "attrs1000")]
    cases.extend([
        ("table", "", 'for _ in 0..1000 { h.tr { h => h.td("42") } }', "<tr><td>42</td></tr>", 1000),
        ("list", "", 'for _ in 0..10000 { h.li_text("x") }', "<li>x</li>", 10000),
        ("component", "", 'for _ in 0..1000 { profile_card(mut h) }',
         "<article><small>A&amp;B</small></article>", 1000),
        ("forms", "", 'for _ in 0..1000 { h.input("q", .Text, .{ value: .Some("a&b") }) }',
         '<input id="q" type="text" value="a&amp;b">', 1000),
        ("mixed", "", '''for _ in 0..100 {
            h.custom("user-card") { h =>
                h.form(.{ attrs: Attrs.new().hx_post("/save") }) { h => h.button("OK") }
                h.svg { s => s.path(.{ d: .Data("M0 0 1 1") }) }
            }
        }''', '<user-card><form hx-post="/save"><button>OK</button></form>'
        '<svg><path d="M0 0 L1 1"></path></svg></user-card>', 100),
    ])
    for flag in (True, False):
        setup = 'let items = Attrs.new()\n    for _ in 0..100 { items.items.push(.Class { value: "a", enabled: %s }) }' % str(flag).lower()
        expected = '<div class="' + " ".join(["a"] * 100) + '"></div>' if flag else "<div></div>"
        cases.append(("merged" if flag else "omitted", setup, "h.div(items) { _ => }", expected, 1))
    for name, setup, body, unit, count in cases:
        for mode, call in (("original", "fragment"), ("web", "fragment_limited(.web())")):
            size = len(unit.encode()) * count
            label = f"{name}_{mode}_{size}"
            yield f'''
test "preflight {label}" {{
    {setup}
    let actual = {call} {{ h => {body} }}
    let expected = repeated({json.dumps(unit)}, {count})
    assert actual is .Ok(v) && v.len() == {size} && v.read() == expected
}}
pub fn bench_{label}(mut b: std.perf.Bencher) -> u64 {{
    {setup.replace("return", "return 0")}
    let total = 0u64
    while b.step() {{
        let result = {call} {{ h => {body} }}
        let .Ok(v) = result else {{ assert false; return 0 }}
        total = total.wrapping_add(v.len() + 1)
    }}
    total
}}
'''
    for name, cap in [("early", 0), ("late", 999)]:
        yield f'''
priv fn {name}_budget() -> bool {{
    let r = fragment_limited(.{{ max_elements: {cap} }}) {{ h =>
        for _ in 0..1000 {{ h.p("a") }}
    }}
    r is .Err(.Limit(.Elements))
}}
test "preflight {name}_budget" {{ assert {name}_budget() }}
pub fn bench_{name}_budget(mut b: std.perf.Bencher) -> u64 {{
    let total = 0u64
    while b.step() {{
        let correct = {name}_budget()
        assert correct
        if correct {{ total += 1 }}
    }}
    total
}}
'''


toolchain.identity()
os.environ["BLOOD_OFFLINE"] = "1"
with tempfile.TemporaryDirectory() as work, tempfile.TemporaryDirectory() as cache:
    os.environ["BLOOD_CACHE_DIR"] = cache
    if sys.argv[1:2] == ["--m10"]:
        del sys.argv[1]
        if sys.argv[1:] not in ([], ["--components"], ["--forms"]):
            raise SystemExit("unknown reference workload")
        reference_core.materialize(work)
    else:
        for source in ROOT.glob("*.blood"):
            if source.is_file():
                shutil.copy(source, work)
    if sys.argv[1:] == ["--runtime"]:
        HELPERS += component_helpers()
        cases = list(runtime_cases())
    elif sys.argv[1:] == ["--forms"]:
        cases = list(form_cases())
    elif sys.argv[1:] == ["--attributes-scale"]:
        cases = list(attribute_cases((5, 16, 17, 128, 512, 4096)))
        cases.extend(attribute_cases((16, 128, 1024), "configuration-option-"))
    elif sys.argv[1:2] == ["--components"]:
        if len(sys.argv) > 3:
            raise SystemExit("Pass at most one component pair")
        HELPERS += component_helpers()
        cases = list(component_cases(sys.argv[2] if len(sys.argv) == 3 else None))
    else:
        cases = []
        if sys.argv[1:] != ["--attributes"]:
            cases.extend(generate(*case, reserve) for case in workloads() for reserve in (False, True))
            cases.extend(generate(*case, False) for case in element_workloads())
        cases.extend(attribute_cases())
    Path(work, "workloads.blood").write_text(HELPERS + "".join(cases))
    print("Workload SHA256", hashlib.sha256(Path(work, "workloads.blood").read_bytes()).hexdigest(), flush=True)
    result = subprocess.run(["blood", "test", "--release", "-k", "preflight"], cwd=work,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    print(result.stdout, flush=True)
    result.check_returncode()
    n = len(cases)
    executions(result.stdout, n)
    subprocess.run(["blood", "bench", "--samples", "7", "--warmup-ms", "50",
                    "--min-ms", "50"], cwd=work, check=True)
