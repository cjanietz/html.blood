"""Audit public Markdown without executing text from a document."""

import collections
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import re
import sys
import unicodedata
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
MAP = ROOT / "tools/documentation.json"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(s):
    return hashlib.sha256(s.encode()).hexdigest()


def scan(text):
    headings, links, blocks = [], [], []
    fence = None
    for line, s in enumerate(text.splitlines(), 1):
        if fence is not None:
            if s.strip() == fence:
                blocks.append((lang, "\n".join(body), start))
                fence = None
            else:
                body.append(s)
            continue
        if m := re.match(r"^ *(\x60{3,}|~{3,})(\S*)", s):
            fence, lang, body, start = *m.groups(), [], line
            continue
        if m := re.match(r"^#{1,6}\s+(.+)", s):
            base = "".join(
                c
                for c in m[1].lower()
                if c in "_- " or unicodedata.category(c)[0] in "LN"
            ).replace(" ", "-")
            name, n = base, 0
            while name in headings:
                n += 1
                name = f"{base}-{n}"
            headings.append(name)
        headings.extend(re.findall(r'<a (?:id|name)="([^"]+)"', s))
        for url in re.findall(r"\]\(([^) ]+)\)", re.sub(r"\x60[^\x60]*\x60", "", s)):
            links.append((url, line))
    require(fence is None, f"unclosed code block at {start if fence else 0}")
    return headings, links, blocks


def inventory(root=ROOT):
    paths = [
        *root.glob("*.md"),
        *(root / "docs").rglob("*.md"),
        *(root / "examples").rglob("*.md"),
        *(root / "tools").rglob("*.md"),
        *(root / "tests").rglob("*.md"),
    ]
    return {p.relative_to(root).as_posix(): scan(p.read_text()) for p in sorted(paths)}


def snapshot(pages):
    return {
        p: dict(
            anchors=h,
            links=sorted(set(u for u, _ in links)),
            blocks=[
                f"{kind}:{digest(body)[:16]}"
                for kind, body, _ in blocks
                if kind in ("blood", "sh", "html")
            ],
        )
        for p, (h, links, blocks) in pages.items()
    }


def audit(pages, expected, root=ROOT):
    @lru_cache(None)
    def children(path):
        return {entry.name for entry in path.iterdir()} if path.is_dir() else set()

    def exact(dest):
        current = root
        for part in Path(dest).parts:
            if part not in children(current):
                return False
            current = current / part
        return True

    issues, graph, external = [], collections.defaultdict(set), set()
    for p in expected.keys() ^ pages.keys():
        issues.append(f"{p}: missing or unregistered document")
    for p, (heads, links, blocks) in pages.items():
        for h in set(expected.get(p, {}).get("anchors", [])) - set(heads):
            issues.append(f"{p}: lost #{h}")
        for url, line in links:
            if url.startswith(("https://", "http://")):
                external.add(url)
                continue
            if url.startswith("mailto:"):
                continue
            rel, _, anchor = unquote(url).partition("#")
            target = (root / p).parent / rel if rel else root / p
            try:
                dest = target.resolve().relative_to(root).as_posix()
            except ValueError:
                issues.append(f"{p}:{line}: outside checkout {url}")
                continue
            if (
                not exact(dest)
                or not target.exists()
                or (anchor and anchor not in pages.get(dest, ([],))[0])
            ):
                issues.append(f"{p}:{line}: broken {url}")
            if dest in pages:
                graph[p].add(dest)
    reached = {"README.md"}
    for _ in range(3):
        reached |= {t for p in reached for t in graph[p]}
    for p in pages.keys() - reached:
        if p.startswith(("docs/", "examples/")):
            issues.append(f"{p}: unreachable within three links")
    require(not issues, "\n".join(sorted(issues)))
    return sorted(external)


def main():
    pages = inventory()
    old = json.loads(MAP.read_text())
    current = snapshot(pages)
    if sys.argv[1:] == ["--refresh"]:
        for p, entry in old.items():
            require(
                p in pages and set(entry["anchors"]) <= set(pages[p][0]),
                f"{p}: preserve previous anchors",
            )
        audit(pages, current)
        MAP.write_text(json.dumps(current, indent=2) + "\n")
    else:
        audit(pages, old)
        for p in pages:
            require(old[p] == current[p], f"{p}: documentation inventory changed")
    print("Verified", len(pages), "documents")


if __name__ == "__main__":
    main()
