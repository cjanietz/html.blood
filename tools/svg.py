"""Audit the inline SVG profile offline. Only --write regenerates files."""
from collections import Counter
import hashlib
import json
import re
from pathlib import Path
import sys
from svg_codegen import code
from svg_catalog import ACCESS, FAMILY, CHILD, COMMON, FIELDS, RESTRICTED, method, policy

ROOT = Path(__file__).resolve().parents[1]
DIGEST = "28fba762c68d424963c9e71f717ddf0210b8b27077ac3b73b7e8cd97418f0e93"


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def inventory():
    data = (ROOT / "tools/svg-reference.tsv").read_bytes()
    keys = [tuple(line.split("\t")) for line in data.decode().splitlines()]
    require(len(keys) == len(set(keys)), "Duplicate SVG key")
    tags = {k[1] for k in keys if k[0] == "element"}
    require(tags == FIELDS.keys() | RESTRICTED.keys(), f"SVG names differ: {tags ^ (FIELDS.keys() | RESTRICTED.keys())}")
    require(len(FIELDS) == 53 and len(RESTRICTED) == 10, "Unexpected SVG scope")
    require(hashlib.sha256(data).hexdigest() == DIGEST, "Unreviewed SVG reference keys or contexts")
    pairs = {(k[1], k[2]) for k in keys if k[0] == "attribute"}
    props = {k[1] for k in keys if k[0] == "presentation"}
    require(FAMILY.keys() == FIELDS.keys(), "Incomplete SVG family mapping")
    fields = {(name, "svg") for name in ACCESS}
    for tag in FIELDS:
        seq = [item.split(":")[0] for item in COMMON[tag] + FIELDS[tag]]
        require(len(seq) == len(set(seq)), f"{tag}: duplicate field")
        fields.update((name, tag) for name in seq)
    regular = {(name, t): policy(name, t) for name, t in pairs}
    extra = sorted((n, t) for n, t in fields - pairs if n not in props)
    return tags, regular, props, extra


def guide():
    tags, regular, props, extra = inventory()
    counts = Counter(v.split(":")[0] if ": " in v else "supported" for v in regular.values())
    lines = ["# Inline SVG coverage", "", "See the [reference and refresh procedure](../tools/README.md#inline-svg-reference).",
             "53 supported names, 10 restricted names and 54 element calls including nested svg.",
             f"{len(regular):,} regular attribute contexts ({counts['supported']} supported, {counts['restricted']} restricted, {counts['deferred']} deferred).",
             f"{len(props)} presentation properties. These counts measure API coverage only.",
             "", "ID and joined classes come first, followed by common options in supplied order and the listed fields in order. ! means required.",
             "An omitted option leaves the browser default intact. Full per-context decisions are in the [policy table](svg-policy.tsv).",
             "", "| Name | Family | Call or restriction | Children | Fields |", "| --- | --- | --- | --- | --- |"]
    for tag in sorted(tags):
        if tag in RESTRICTED:
            lines.append(f"| {tag} | {RESTRICTED[tag]} | Restricted | — | — |")
        else:
            call = "Builder.svg and SvgBuilder.svg" if tag == "svg" else "SvgBuilder." + method(tag)
            lines.append(f"| {tag} | {FAMILY[tag]} | {call} | {CHILD[tag]} | {' '.join(FIELDS[tag])} |")
    lines += ["", "## Common options", "",
              "Each group lists eligible elements followed by their accepted shared options.",
              "The svg access setting additionally controls " + ", ".join(sorted(ACCESS)) + ".", ""]
    for options in sorted({tuple(v) for v in COMMON.values()}):
        group = sorted(t for t, fields in COMMON.items() if tuple(fields) == options)
        lines.append(f"- {', '.join(group)} — {' '.join(options)}")
    lines += ["", "## Presentation properties", ""]
    for name in sorted(props):
        kinds = sorted({policy(name, t) for t in FIELDS if ':' not in policy(name, t)})
        lines.append(f"- {name} — {', '.join(kinds) or 'deferred outside typed profile'}")
    lines += ["", "## Supplemental contexts", "", "Checked fields outside the regular index and presentation list.", ""]
    lines.extend(f"- {t} — {n} ({policy(n, t)})" for n, t in extra)
    table = "".join(f"{n}\t{t}\t{v}\n" for (n, t), v in sorted(regular.items()))
    return {"svg_elements.blood": code(), "docs/svg-coverage.md": "\n".join(lines)+"\n", "docs/svg-policy.tsv": table}


def check_clients():
    from elements import public_methods
    source = "\n".join(p.read_text() for p in ROOT.glob("*.blood") if p.is_file())
    exports = public_methods(source, "SvgBuilder")
    require("svg" in public_methods(source, "Builder"), "Missing Builder.svg")
    calls = {method(t) for t in FIELDS}
    require(len(calls) == len(FIELDS) and set(exports) == calls | {"run"}, "SVG method drift")
    fixture_path = ROOT / "tests/svg-forms.blood.example"
    require(fixture_path.is_file(), f"Missing {fixture_path.name}")
    fixture = fixture_path.read_text()
    seen = set()
    for _, block, raw in re.findall(r'let (result\d+) = html_dsl.fragment (.*?)\n    assert \1 is \.Ok\(v\) && v.read\(\) == ("[^\n]*")', fixture, re.S):
        tags = set(re.findall(r"<(\w+)[ >]", json.loads(raw))) - {"p"}
        for tag in tags:
            require(tag in FIELDS and re.search(rf"\.\b{method(tag)}\b", block), f"{tag}: missing matching call")
        seen.update(tags)
    require(seen == FIELDS.keys(), f"Missing SVG examples: {seen ^ FIELDS.keys()}")
    require("g.svg(" in fixture and ".run(" in fixture, "Missing nested SVG or run")
    rejects = (ROOT / "tests/svg-rejections.sh").read_text()
    for name in RESTRICTED:
        require(re.search(rf"\b{method(name)}\b", rejects), f"No rejection for {name}")


if __name__ == "__main__":
    require(sys.argv[1:] in ([], ["--write"]), "Usage: python3 tools/svg.py [--write]")
    for name, body in guide().items():
        target = ROOT / name
        if sys.argv[1:]:
            target.write_bytes(body.encode())
        else:
            require(target.read_bytes() == body.encode(), f"Stale {name}. Run python3 tools/svg.py --write")
    if not sys.argv[1:]:
        check_clients()
    print("SVG: 53 supported, 10 restricted, 54 element calls, 3938 regular contexts and 61 properties")
