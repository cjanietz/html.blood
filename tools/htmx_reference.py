"""Reproduce the reviewed HTMX release inventory from a pinned Git checkout."""
import hashlib
import json
import re
from pathlib import Path
from urllib.request import urlopen

REVISION = "fa978b24e75fb03c137bf2cdae4fef0e711cf8a1"
BASE = f"https://raw.githubusercontent.com/bigskysoftware/htmx/{REVISION}/"
URLS = {"reference": BASE + "www/content/reference.md", "source": BASE + "src/htmx.js",
        "runtime": "https://cdn.jsdelivr.net/npm/htmx.org@2.0.11/dist/htmx.min.js"}


def snapshot():
    data = {}
    for key, url in URLS.items():
        with urlopen(url, timeout=30) as response:
            data[key] = response.read()
    names = {}
    for group in ("attributes", "attributes-additional", "request_headers", "response_headers"):
        section = data["reference"].decode().split("{#" + group + "}", 1)[1].split("</div>", 1)[0]
        names[group] = re.findall(r"^\| \[?`((?:hx|HX)-[A-Za-z*-]+)`", section, re.M)
    return dict(version="2.0.11", revision=REVISION, reviewed="2026-12-24", urls=URLS,
                sha256={k: hashlib.sha256(v).hexdigest() for k, v in data.items()}, names=names)


if __name__ == "__main__":
    print(json.dumps(snapshot(), indent=2))
