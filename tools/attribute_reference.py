"""Refresh reviewed keys from local standards snapshots. No network or CI imports."""
import hashlib
from pathlib import Path
import re
import sys

from bs4 import BeautifulSoup


def read(key):
    raw = (Path(sys.argv[1]) / key).read_bytes()
    print(key, hashlib.sha256(raw).hexdigest(), file=sys.stderr)
    return BeautifulSoup(raw, "lxml", from_encoding="utf-8")


def record(*fields):
    keys.add("\t".join(fields))


def clean(node):
    return " ".join(node.text.split())


keys = set()
index = read("index")
for row in index.select("#attributes-1 tr, #ix-event-handlers tr"):
    cell = row.find("td")
    if not cell:
        continue
    name = clean(row.th)
    contexts = re.sub(r"\s*\(in [^)]*\)", "", clean(cell)).replace(";", " ").split()
    if "HTML" in contexts:
        record("html", name, "*")
    else:
        for tag in contexts:
            if tag not in (";", "form-associated", "custom", "elements"):
                record("html", name, tag)
        if "form-associated" in contexts:
            record("html", name, "custom")
for code in read("dom").select_one("#global-attributes").find_next("ul").select("code"):
    record("html", clean(code), "*")
for name in ("data-*", "role"):
    record("html", name, "*")

aria = read("aria")
for section in aria.select("section.role, section.property, section.state"):
    name = section["id"]
    deprecated = "[Deprecated in ARIA" in clean(section)[:120]
    if name.startswith("aria-"):
        domain = next(clean(t) for t in section.select("td") if clean(t.parent.th) == "Value:")
        record("aria", name, domain, "deprecated" if deprecated else "active")
    else:
        kind = "abstract" if section.select_one(".role-abstract") else "concrete"
        props = section.select(".role-properties, .role-inherited, .role-required-properties")
        allowed = {n for td in props for n in re.findall(r'aria-[a-z]+', td.text)}
        for td in section.select(".role-disallowed"):
            allowed.difference_update(re.findall(r'aria-[a-z]+', td.text))
        record("role", name, "deprecated" if deprecated else kind, " ".join(sorted(allowed)) or "-")
desc = read("next").select_one("#aria-description")
assert "string" in clean(desc)
record("aria", desc["id"], "string", "1.3")
for tr in read("htmlaria").select_one("table.data").select("tr")[1:]:
    implicit, policy = tr.select("td")
    roles = {a["href"][12:] for a in policy.select('a[href^="#index-aria-"]')}
    if "any role" in clean(policy).lower():
        roles = {"*"}
    if tr.th["id"] == "el-select-multiple-or-size-greater-1":
        roles = {"listbox"}  # The link target is list, the specification text says listbox.
    record("placement", tr.th["id"][3:], " ".join(sorted(roles)) or "-",
           " ".join(re.findall(r'role=([a-z]+)', clean(implicit))) or "-")
print(*sorted(keys), sep="\n")
