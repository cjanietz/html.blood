"""Compile the published examples into test-only routes in the temporary client."""
from pathlib import Path
import re

root = Path(__file__).resolve().parents[2]
server = Path("client/server.blood")
source = server.read_text()
assert source.count("fn route(") == 1
server.write_text(source.replace("fn route(", "fn task_route("))
routes = []
for path in sorted((root / "examples").glob("htmx-*.blood.example")):
    name = path.name[5:].split(".")[0]
    example = path.read_text()
    if name == "events":
        Path("client/events.blood").write_text(example)
        continue
    body, assertion = example.split("    assert ", 1)
    result = re.match(r"(\w+) is \.Ok\(v\) && v.read\(\) == ", assertion)[1]
    code = body.split('test "htmx ' + name + '" {\n')[1]
    routes.append(f'        "/example/{name}" => {{\n{code}            {result}\n        }}')
if len(routes) != 12:
    raise SystemExit("Expected twelve render examples plus the native event example")
template = Path(__file__).with_name("probes.blood.example").read_text()
Path("client/probes.blood").write_text(template.replace("        // EXAMPLES", "\n".join(routes)))
