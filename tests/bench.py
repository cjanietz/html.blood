"""Generate standalone Blood benchmarks in a temporary copy of the package."""
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import sys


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
        if h.finish() is .Ok(v) {{ total = total.wrapping_add(v.len() + 1) }}
    }}
    total
}}
"""


def attribute_cases():
    for count in (5, 10, 25, 50, 100):
        expected = '<div' + ''.join(f' data-k{i}="v"' for i in range(count)) + '></div>'
        for duplicate in (False, True):
            name = f"data_{count}_{'duplicate' if duplicate else 'valid'}"
            setup = f"""let items = Attrs.new()
    for i in 0..{count} {{
        let key = "k"
        std.text.push_u64(mut key, i)
        items = items.data(key, "v")
    }}"""
            if duplicate:
                setup += '\n    items = items.data("k0", "v")'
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
        if (fragment {{ h => h.div(items) {{ _ => }} }}) {trace} {{ total += 1 }}
    }}
    total
}}
"""


with tempfile.TemporaryDirectory() as work:
    for source in ROOT.glob("*.blood"):
        if source.is_file():
            shutil.copy(source, work)
    cases = [generate(*case, reserve) for case in workloads() for reserve in (False, True)]
    cases.extend(generate(*case, False) for case in element_workloads())
    if sys.argv[1:] == ["--attributes"]:
        cases = []
    cases.extend(attribute_cases())
    Path(work, "workloads.blood").write_text(HELPERS + "".join(cases))
    result = subprocess.run(["blood", "test", "--release", "-k", "preflight"], cwd=work,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    print(result.stdout, flush=True)
    result.check_returncode()
    if f" passed={len(cases)} " not in result.stdout:
        raise SystemExit("Missing preflight case")
    subprocess.run(["blood", "bench", "--samples", "7", "--warmup-ms", "50",
                    "--min-ms", "50"], cwd=work, check=True)
