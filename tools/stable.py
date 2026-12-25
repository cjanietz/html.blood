"""Compare the public, compiler-visible contract with the reviewed 1.0 inventory."""
import json
import re

from api_reference import FAMILIES, ROOT, require

BASELINE = ROOT / "tools/stable-api.json"
EXCLUDED = {"html_dsl.Eq_for_Content": "private owner"}


def declarations(surface):
    result = {}
    for key, (family, signature, fields) in surface.items():
        require(family in FAMILIES, f"unclassified {key}")
        guide, client = FAMILIES[family][1:3]
        require((ROOT / "docs" / (guide + ".md")).is_file() and
                (ROOT / (client + ".blood.example")).is_file(), f"missing guide or client for {key}")
        result[key] = [family, signature, fields]
    return result


def compare(surface, baseline=None):
    if baseline is None:
        baseline = json.loads(BASELINE.read_text())
    actual = declarations(surface)
    changes = [f"{key}: {baseline.get(key)} -> {actual.get(key)}"
               for key in sorted(actual.keys() | baseline.keys())
               if actual.get(key) != baseline.get(key)]
    require(not changes, "stable API drift\n" + "\n".join(changes))
    require(EXCLUDED.keys() <= actual.keys(), "missing exclusion")
    members = [key + "." + re.match(r"(?:r#)?\w+", m)[0]
               for key, (_, _, fields) in actual.items() for m in fields]
    require(len(set(members) | actual.keys()) == len(members) + len(actual), "duplicate member")
    return members
