"""Generate independent output checks and release workloads in a temporary client."""
import json
from pathlib import Path
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from receipts import executions, benchmarks


def workloads():
    yield "button", 'h.button("Reload", .{ attrs: html_dsl.Attrs.new().hx_get("/tasks") })', \
        '<button hx-get="/tasks">Reload</button>'
    yield "search", '''h.input("q", .Search, .{ attrs: html_dsl.Attrs.new().hx_get("/tasks")
        .hx_target(.Id("tasks")).hx_trigger(.{ event: .Input, changed: true, delay_ms: .Some(300) })
        .hx_sync(.This, .Replace), name: .Some("q") })''', \
        '<input id="q" hx-get="/tasks" hx-target="#tasks" hx-trigger="input changed delay:300ms" hx-sync="this:replace" type="search" name="q">'
    for count in (100, 1000):
        yield f"rows{count}", '''for i in 0..COUNT {
            h.li(.id("row-${i}")) { h =>
                h.button("Edit", .{ attrs: html_dsl.Attrs.new().hx_get("/edit?id=${i}").hx_target(.Closest("li")).hx_swap(.OuterHtml) })
            }
        }'''.replace("COUNT", str(count)), "".join(
            f'<li id="row-{i}"><button hx-get="/edit?id={i}" hx-target="closest li" hx-swap="outerHTML">Edit</button></li>'
            for i in range(count))
    yield "json", '''h.div(html_dsl.Attrs.new().hx_vals([.{ key: "q", value: .Text("A&B") }])
        .hx_request(.{ timeout_ms: .Some(500) })) { _ => }''', \
        '<div hx-vals="{&quot;q&quot;:&quot;A&amp;B&quot;}" hx-request="{&quot;timeout&quot;:500}"></div>'
    yield "siblings", '''h.p("Edited")
        h.span("2", html_dsl.Attrs.id("count").hx_swap_oob())
        h.p("Saved", html_dsl.Attrs.id("notice").hx_swap_oob())''', \
        '<p>Edited</p><span id="count" hx-swap-oob="true">2</span><p id="notice" hx-swap-oob="true">Saved</p>'
    yield "events", "", ('HX-Trigger: {"saved":{"title":"A & \\"\\u8336\\ud83c\\udf75\\""}}\r\n'
                         'HX-Trigger-After-Swap: {"updated":2}\r\nHX-Trigger-After-Settle: {"ready":true}\r\n')
    content = 'h.section(.id("tasks")) { h => h.button("More", .{ attrs: html_dsl.Attrs.new().hx_get("/more") }) }'
    expected = '<section id="tasks"><button hx-get="/more">More</button></section>'
    yield "fragment", content, expected
    yield "page", 'h.head { h => h.title("Tasks") }\n        h.body { h => ' + content + ' }', \
        '<!doctype html><html><head><title>Tasks</title></head><body>' + expected + '</body></html>'


def generate(name, code, expected):
    size = len(expected.encode())
    if name == "events":
        step = "let output = event_reply().headers"
    else:
        render = "document" if name == "page" else "fragment"
        step = f"""let .Ok(value) = html_dsl.{render} {{ h => {code} }} else {{ return 0 }}
        let output = value.take()"""
    check = step.replace("return 0", "fail std.NotFound {}")
    step = step.replace("return 0", "assert false; return 0")
    return f'''
test "hx preflight {name}" {{
    {check}
    assert output.len() == {size} && output == {json.dumps(expected)}
}}

pub fn bench_hx_{name}_{size}(mut b: std.perf.Bencher) -> u64 {{
    let total = 0u64
    while b.step() {{
        {step}
        total = total.wrapping_add(output.len())
    }}
    total
}}
'''


rows = list(workloads())
source = "namespace client\n" + "".join(generate(*row) for row in rows)
Path("client/bench.blood").write_text(source)
result = subprocess.run(["blood", "test", "--release", "--no-color", "-k", "hx preflight"],
                        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
print(result.stdout, flush=True)
result.check_returncode()
executions(result.stdout, len(rows))
bench = subprocess.run(["blood", "bench", "-k", "hx_", "--samples", "7",
                        "--warmup-ms", "50", "--min-ms", "50"],
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
print(bench.stdout, flush=True)
bench.check_returncode()
benchmarks(result.stdout + "\n" + bench.stdout, len(rows), 9)
for name, _, expected in rows:
    label = f"bench_hx_{name}_{len(expected.encode())}"
    if bench.stdout.count(label) != 1:
        raise SystemExit(f"Expected one result for {label}")
