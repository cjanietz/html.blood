"""Offline agreement between the pinned vocabulary, per-context policy and client calls."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
DIGEST = "7d20b14b777485a26d0aa99902b33df52a33bf3f3de23487b8c3ca397f8178a6"


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def form_reference(root, keys):
    raw = (root / "tools/form-reference.json").read_bytes()
    require(hashlib.sha256(raw).hexdigest() == "ef66df13e64428544c6e81f0c1925b39d62a5df9096d45c05f665cd125f8c392",
            "Unreviewed form reference")
    ref = json.loads(raw)
    ids = ref["contexts"]
    require(len(set(ids)) == len(ids) == 75 and len(ref["inputs"]) == 22, "Incomplete forms")
    require(Counter(k.split("/")[0] for k in ids[:71]) ==
            dict(input=31, textarea=13, button=12, form=6, select=4, output=3, fieldset=2),
            "Wrong form context totals")
    for key in ids:
        tag, name = key.split("/")
        require((name, tag) in keys, f"Unknown form context {key}")
    return ref


def inventory(root=ROOT):
    raw = (root / "tools/attribute-reference.tsv").read_bytes()
    require(hashlib.sha256(raw).hexdigest() == DIGEST, "Unreviewed attribute reference")
    keys = set()
    for line in raw.decode().splitlines():
        family, name, domain, *_ = line.split("\t")
        if family != "placement":
            keys.add((name, domain if family == "html" else family))
    forms = form_reference(root, keys)
    tags = {r["tag"] for r in json.loads((root / "tools/elements.json").read_text())}
    rows = []
    for stem in ("attributes", "aria", "roles"):
        for row in json.loads((root / f"tools/{stem}.json").read_text()):
            name, tag = row["name"], row["context"]
            require(tag in tags | {"*", "custom", "aria", "role"}, f"{name}: unknown context {tag}")
            require((name, tag) in keys, f"Unexpected or duplicate {tag}/{name}")
            keys.remove((name, tag))
            status = row.get("status")
            if status == "supported":
                require(all(row.get(k) for k in ("value", "policy", "call", "presence")), f"Incomplete {name}")
                prefix = "html" if tag == "*" else tag
                require(row.get("evidence") == f"{prefix}/{name}", f"Wrong evidence for {tag}/{name}")
            else:
                require(status in ("obsolete", "deferred", "restricted") and row.get("reason"),
                        f"Unclassified {tag}/{name}")
            rows.append(row)
    require(not keys, f"Missing entries {sorted(keys)}")
    live = {r["context"] + "/" + r["name"] for r in rows if r["status"] == "supported"}
    missing = set(forms["contexts"]) - live
    require(not missing, f"Missing form contexts {sorted(missing)}")
    return rows


def guide(rows):
    html = [r for r in rows if r["context"] not in ("aria", "role")]
    supported = [r for r in html if r["status"] == "supported"]
    active = Counter(r["context"] for r in rows if r["status"] == "supported")
    lines = ["# Attribute coverage", "",
             f"HTML covers {len({r['name'] for r in html})} distinct names across {len(html)} contexts.",
             f"Of these, {len({r['name'] for r in supported})} names are supported in {len(supported)} contexts.",
             f"The API also supports {active['aria']} ARIA attributes and {active['role']} role values.", "",
             "See [sources and counting](../tools/README.md), [options](attributes.md) and [security](security.md).",
             "Each HTML row is one name and context. A star covers calls accepting shared options.",
             "The document root accepts a subset. The role and aria contexts cover typed choices.",
             "Custom denotes form-associated custom elements. The legacy div extensions are counted separately",
             "and consist of data-id, aria-label, hx-get and hx-target.",
             "See the [attribute assertions](../tests/attribute-forms.blood.example) and",
             "[form assertions](../tests/form-attributes.blood.example) for evidence keys.", "",
             "| Context | Name | Status | Call | Value | Presence | Policy or reason | Evidence |",
             "|---|---|---|---|---|---|---|---|"]
    for row in rows:
        fields = [row.get(k, "-") for k in ("context", "name", "status", "call", "value", "presence")]
        fields += [row.get("policy", row.get("reason")), row.get("evidence", "-")]
        lines.append("| " + " | ".join(f"`{x}`" for x in fields) + " |")
    return "\n".join(lines) + "\n"


def evidence(rows):
    fixture = (ROOT / "tests/attribute-forms.blood.example").read_text()
    fixture += (ROOT / "tests/form-attributes.blood.example").read_text()
    source = "\n".join(p.read_text() for p in ROOT.glob("*.blood") if p.is_file())
    methods = set(re.findall(r"^pub fn Attrs\.(\w+)\(", source, re.M))
    elements = {r["tag"]: r["calls"] for r in json.loads((ROOT / "tools/elements.json").read_text())
                if r["status"] == "supported"}
    supported = {r["evidence"]: r for r in rows if r["status"] == "supported"}
    seen = set()
    calls = {}
    enums = dict(re.findall(r"^pub enum (\w+) \{\s*([^{}]+?)\s*\}", source, re.M))
    aria_types = dict(re.findall(r"^pub fn Attrs\.(aria_\w+)\([^,]+, \w+: \[?(\w+)", source, re.M))
    for ids, expected, body in re.findall(r'^    verify\("([^"]+)", "(.*?)"\) \{ (.*)$', fixture, re.M):
        for key in ids.split():
            require(key in supported, f"Unlisted evidence {key}")
            row = supported[key]
            tag, name, call = row["context"], row["name"], row["call"]
            if tag == "role":
                require(f'.{call}' in body and f' role=\\"{name}\\"' in expected, f"Wrong role for {key}")
            else:
                attr = r"data-[a-z0-9-]+" if name == "data-*" else re.escape(name)
                element = r"[a-z0-9]+" if tag in ("*", "aria") else tag
                require(re.search(fr"<{element} [^>]*?(?<!\S){attr}(?=[ =>])", expected),
                        f"Missing literal for {key}")
            calls.setdefault(key, []).append(body)
            if tag in ("*", "aria"):
                require(call in methods, f"Missing Attrs.{call} for {key}")
                if f".{call}(" not in body:
                    continue  # Another spelling can demonstrate the same output.
            elif tag != "role":
                require(any(re.search(fr"\bh\.{method}\b", body) for method in elements[tag]),
                        f"Missing element call for {key}")
                if key not in {"bdo/dir", "input/type", "data/value"}:
                    require(re.search(fr"\b{re.escape(call)}\b", body), f"Missing {call} for {key}")
            seen.add(key)
    require(set(supported) == seen, f"Missing client evidence {sorted(set(supported) - seen)}")
    for key, row in supported.items():
        kind = aria_types.get(row["call"], row["value"])
        if kind in enums and row["context"] != "role":
            for variant in re.split(r"[,\s]+", enums[kind].strip()):
                choice = variant.split("(")[0]
                require(any(re.search(fr"\.{choice}\b", body) for body in calls[key]),
                        f"Missing client choice {key} .{choice}")
    for kind in ("AutofillField", "AddressGroup", "ContactHint"):
        for variant in re.split(r"[,\s]+", enums[kind].strip()):
            require(any(re.search(fr"\.{variant}\b", body) for body in calls["input/autocomplete"]),
                    f"Missing autofill choice {kind}.{variant}")
    for method in methods:
        if method.startswith("aria_"):
            require(f".{method}(" in fixture, f"Missing client call {method}")


def form_matrix():
    states = json.loads((ROOT / "tools/form-reference.json").read_text())["inputs"]
    names = sorted(set().union(*states.values()))
    lines = ["// Generated by tools/attributes.py --write from the reviewed input matrix.",
             "namespace html_dsl", "",
             "priv fn check_input_row(k: InputKind, expected: str) {",
             "    for name in " + json.dumps(names) + " {",
             '        let token = " "',
             "        token.push(name)",
             '        token.push(" ")',
             "        assert applies(k, name) == expected.contains(token)",
             "    }", "}", "", 'test "form input applicability matrix" {']
    for state, fields in states.items():
        variant = "DateTimeLocal" if state == "datetime-local" else state.title()
        lines.append(f'    check_input_row(.{variant}, " {" ".join(fields)} ")')
    return "\n".join(lines + ["}", ""])


if __name__ == "__main__":
    rows = inventory()
    path = ROOT / "docs/attribute-coverage.md"
    matrix = ROOT / "tests/form_matrix_tests.blood"
    if sys.argv[1:] == ["--write"]:
        matrix.write_text(form_matrix())
        path.write_text(guide(rows))
    else:
        require(not sys.argv[1:], "Usage: python3 tools/attributes.py [--write]")
        require(path.read_text() == guide(rows), "Stale docs/attribute-coverage.md")
        require(matrix.read_text() == form_matrix(), "Stale form applicability test")
        evidence(rows)
    print(dict(Counter(r["status"] for r in rows)))
