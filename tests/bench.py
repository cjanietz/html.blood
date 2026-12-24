"""Generate standalone Blood benchmarks in a temporary copy of the package."""
import json
from pathlib import Path
import shutil
import subprocess
import tempfile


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


with tempfile.TemporaryDirectory() as work:
    for source in ROOT.glob("*.blood"):
        if source.is_file():
            shutil.copy(source, work)
    cases = [generate(*case, reserve) for case in workloads() for reserve in (False, True)]
    Path(work, "workloads.blood").write_text(HELPERS + "".join(cases))
    result = subprocess.run(["blood", "test", "--release", "-k", "preflight"], cwd=work,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    print(result.stdout, flush=True)
    result.check_returncode()
    if f" passed={len(cases)} " not in result.stdout:
        raise SystemExit("Missing preflight case")
    subprocess.run(["blood", "bench", "--samples", "7", "--warmup-ms", "50",
                    "--min-ms", "50"], cwd=work, check=True)
