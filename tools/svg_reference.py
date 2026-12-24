"""Refresh the independent SVG key inventory from local W3C snapshots."""
from pathlib import Path
import sys
from bs4 import BeautifulSoup


def read(name):
    return BeautifulSoup((Path(sys.argv[1]) / name).read_bytes(), "lxml")


elements = sorted(i.get_text(strip=True).strip("‘’") for i in read("eltindex.html").select("li .element-name"))
assert len(set(elements)) == len(elements) == 63
for tag in elements:
    print("element", tag, sep="\t")
attrs = read("attindex.html")
pairs = set()
for row in attrs.select("table.attrtable tr")[1:]:
    name = row.th.get_text(strip=True).strip("‘’")
    tags = [i.get_text(strip=True).strip("‘’") for i in row.select("td .element-name")]
    if not tags:
        assert name.startswith("on")
        tags = ["-"]
    pairs.update((name, tag) for tag in tags)
for pair in sorted(pairs):
    print("attribute", *pair, sep="\t")
for name in sorted({i.get_text(strip=True).strip("‘’") for i in attrs.select("#PresentationAttributes ~ .attr-name")}):
    print("presentation", name, sep="\t")
