"""Compare the public, compiler-visible contract with the reviewed 1.0 inventory."""
import hashlib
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


def approved():
    """Derive 2.0 from the immutable 1.0 inventories, allowing one exact result change."""
    adapter = ROOT / "tools/adapter-api.json"
    for path, digest in [(BASELINE, "842fddcdea19e53e74de4ba34cd4ce24236e15afedf6a1148ab5b2ca7efd42ad"),
                         (adapter, "6fa7e6ee696d085eab9004f2db6e8804612ed9d6b8c26ff6cc76581844beff61")]:
        require(hashlib.sha256(path.read_bytes()).hexdigest() == digest, f"changed 1.0 inventory {path}")
    baseline = json.loads(BASELINE.read_text())
    require({k: v for k, v in baseline.items() if k.startswith("html_dsl_http.")} ==
            json.loads(adapter.read_text()), "inconsistent 1.0 adapter")
    key = "html_dsl_http.into_safe_html"
    prefix = "pub fn into_safe_html(move html: html_dsl.Html) -> "
    require(baseline[key] == ["http", prefix + "http.SafeHtml", []], "unexpected 1.0 conversion")
    baseline[key] = ["http", prefix + "html.Html", []]
    return baseline


def compare(surface, baseline=None):
    if baseline is None:
        baseline = approved()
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
