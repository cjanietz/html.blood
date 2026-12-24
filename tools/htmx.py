"""Offline agreement between the reviewed HTMX release, policy and client calls."""
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
DIGEST = "826973c15da32288fcb9d1036ebcc52c64c004710d630da07ba06004f926e44e"


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def guide():
    raw = (ROOT / 'tools/htmx-reference.json').read_bytes()
    require(hashlib.sha256(raw).hexdigest() == DIGEST, "Unreviewed HTMX reference")
    names = json.loads(raw)['names']
    expected = {(g, n) for g, values in names.items() for n in values}
    methods = {name for f in ROOT.glob("htmx*.blood")
               for name in re.findall(r"pub fn Attrs\.(hx_\w+)\(", f.read_text())}
    variants = {"hx-trigger": ["hx_triggers", "hx_poll_ms"], "hx-swap": ["hx_swap_with"],
                "hx-swap-oob": ["hx_swap_oob_with"]}
    lines = ["# HTMX 2.0.11 coverage", "",
             "See [reference and refresh procedure](../tools/README.md#htmx-2011). "
             "Inheritance describes runtime behavior. The renderer never copies options onto descendants.",
             "", "| Group | Name | Status | Inherited | API | Policy | Evidence |", "|---|---|---|---|---|---|---|"]
    for row in json.loads((ROOT / "tools/htmx.json").read_text()):
        group, name, status, inherit, api, policy, evidence = row
        key = group, name
        require(key in expected, f"Unexpected or repeated {key}")
        expected.remove(key)
        require(status in ("supported", "restricted", "deferred", "unsupported", "deprecated")
                and inherit in ("yes", "no", "special", "-") and policy, f"Unclassified {key}")
        if status in ("supported", "restricted"):
            source = (ROOT / evidence).read_text()
            require(api != "-" and name in source and api in source, f"Missing client evidence for {key}")
            if group.startswith("attributes"):
                options = [api, *variants.get(name, [])]
                for option in options:
                    require(option in methods, f"Missing or repeated method {option}")
                    methods.remove(option)
                    require(any(line.strip().startswith("expect(") and f".{option}(" in line
                                and f" {name}=" in line for line in source.splitlines()),
                            f"Missing expected markup for {option}")
                api = "`, `".join(options)
            else:
                require(f"{name}:" in source, f"Missing header case for {name}")
                require(any(f"pub fn {api}(" in f.read_text() for f in (ROOT / "http").glob("htmx*.blood")),
                        f"Missing adapter function {api}")
            evidence = f"[client](../{evidence})"
        lines.append(f"| {group} | `{name}` | {status} | {inherit} | `{api}` | {policy} | {evidence} |")
    require(not methods, f"Unclassified methods {sorted(methods)}")
    require(not expected, f"Missing entries {sorted(expected)}")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    path = ROOT / "docs/htmx-coverage.md"
    output = guide()
    if sys.argv[1:] == ["--write"]:
        path.write_text(output)
    else:
        require(len(sys.argv) == 1 and path.read_text() == output, "Stale docs/htmx-coverage.md")
    print("HTMX reference and coverage agree")
