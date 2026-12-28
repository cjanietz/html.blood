"""Validate the intentionally minimal dependency graph of an isolated client."""
from pathlib import Path
import re
import sys


def check(text, url, revision, mode):
    if not re.fullmatch("[0-9a-f]{40}", revision):
        raise ValueError("expected full commit")
    fields = dict(name="html_dsl", url=url, version="2.0.1", commit=revision)
    if mode in ("main", "tag"):
        fields["ref"] = "refs/heads/main" if mode == "main" else "refs/tags/v2.0.1"
    match = re.fullmatch(r'\s*Lock\s*\{\s*deps:\s*\[\s*LockedDep\s*\{([^{}]*)\}\s*\]\s*\}\s*', text)
    if not match:
        raise ValueError("expected exactly one dependency")
    rows = match[1].strip().splitlines()
    actual = {}
    for row in rows:
        pair = re.fullmatch(r'\s*(\w+): "([^"]+)"\s*', row)
        if not pair or pair[1] in actual:
            raise ValueError("unexpected grant, dependency or duplicate")
        actual[pair[1]] = pair[2]
    if not re.fullmatch("blake3:[a-f0-9]{64}", actual.pop("hash", "")) or actual != fields:
        raise ValueError("wrong origin, version, package, ref or commit")


if __name__ == "__main__":
    check(Path("package.lock").read_text(), *sys.argv[1:])
