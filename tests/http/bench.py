"""Generate paired Blood workloads in the disposable HTTP client."""
import json
from pathlib import Path
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from receipts import executions, benchmarks

from loopback import DASHBOARD, LARGE


def cases():
    small = 'html_dsl.fragment { h => h.p("A&B") }'
    expected = '<p>A&amp;B</p>'
    yield "convert", small, expected
    yield "response", small, expected
    yield "fragment", small, expected
    yield "dashboard", 'dashboard(User { name: "A&B" }, sample_data())', DASHBOARD
    yield "large", "large_page()", LARGE
    yield "escape", 'html_dsl.fragment { h => for _ in 0..1024 { h.text("<&>") } }', '&lt;&amp;&gt;' * 1024
    yield "repeat", small, expected
    yield "wire", small, expected


def workload(name, render, expected):
    size = len(expected.encode())
    # Use compact independent literals for large outputs.
    if name == "large":
        want = 'let want = "<!doctype html><html><body>"\n    for _ in 0..8192 { want.push("<p>0123456789</p>") }\n    want.push("</body></html>")'
    elif name == "escape":
        want = 'let want = ""\n    for _ in 0..1024 { want.push("&lt;&amp;&gt;") }'
    else:
        want = "let want = " + json.dumps(expected)
    code = f'''
test "http preflight {name}" {{
    {want}
    let .Ok(value) = {render} else {{ assert false
        return }}
    assert value.read() == want && value.len() == {size}
    assert html_dsl_http.into_safe_html(value.clone()).into_str() == want
    let native = http.Response.html(200, html.Html.raw_trusted(value.clone().take()))
    let adapter = html_dsl_http.ok(move value)
    assert native.body == adapter.body && native.body == http.Body.Text(want)
    assert wire(move native) == wire(move adapter)
}}
'''
    for mode in ("native", "adapter"):
        prepare = ""
        create = f'let .Ok(item) = {render} else {{ assert false; return 0 }}'
        if name in ("convert", "response", "wire"):
            prepare = f'let .Ok(seed) = {render} else {{ assert false; return 0 }}'
            create = 'let item = seed.clone()'
        native = "html.Html.raw_trusted(item.take())"
        safe = native if mode == "native" else "html_dsl_http.into_safe_html(move item)"
        reply = f"http.Response.html(200, {native})" if mode == "native" else "html_dsl_http.ok(move item)"
        consume = f"{reply}.body.len()"
        if name == "convert":
            consume = f"{safe}.as_str().len()"
        if name == "wire":
            consume = f"wire({reply}).len()"
        step = f"{create}\n        total = total.wrapping_add({consume})"
        if name == "repeat":
            step = "for _ in 0..100 {\n        " + step + "\n        }"
        code += f'''
pub fn bench_http_{name}_{mode}_{size}(mut b: std.perf.Bencher) -> u64 {{
    {prepare}
    let total = 0u64
    while b.step() {{
        {step}
    }}
    total
}}
'''
    return code


def native_render():
    for mode, body in [
        ("htmlbuf", 'let h = html.Buffer.new()\n    for _ in 0..1000 { h.element("p", [], "A&B") }\n    h.finish().into_str()'),
        ("dsl", '''let r = html_dsl.fragment { h => for _ in 0..1000 { h.p("A&B") } }
    let .Ok(v) = r else { assert false; return "" }
    v.take()'''),
    ]:
        yield f'''
priv fn render_{mode}() -> str {{
    {body}
}}
test "http preflight render {mode}" {{
    let expected = ""
    for _ in 0..1000 {{ expected.push("<p>A&amp;B</p>") }}
    assert render_{mode}() == expected
}}
pub fn bench_http_render_{mode}_14000(mut b: std.perf.Bencher) -> u64 {{
    let total = 0u64
    while b.step() {{ total = total.wrapping_add(render_{mode}().len()) }}
    total
}}
'''


rows = list(cases())
Path("client/bench.blood").write_text("namespace client\n" + "".join(workload(*row) for row in rows) + "".join(native_render()))
result = subprocess.run(["blood", "test", "--release", "-k", "http preflight"],
                        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
print(result.stdout, flush=True)
result.check_returncode()
executions(result.stdout, len(rows) + 2)
bench = subprocess.run(["blood", "bench", "-k", "http_", "--samples", "7",
                        "--warmup-ms", "50", "--min-ms", "50"],
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
print(bench.stdout, flush=True)
bench.check_returncode()
benchmarks(result.stdout + "\n" + bench.stdout, len(rows) + 2, 18)
for name, _, expected in rows:
    for mode in ("native", "adapter"):
        label = f"bench_http_{name}_{mode}_{len(expected.encode())}"
        if bench.stdout.count(label) != 1:
            raise SystemExit(f"expected exactly one result for {label}")
for mode in ("htmlbuf", "dsl"):
    if bench.stdout.count(f"bench_http_render_{mode}_14000") != 1:
        raise SystemExit(f"missing native comparison {mode}")
