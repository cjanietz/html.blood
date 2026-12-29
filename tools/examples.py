"""Catalog and fixed dispatch for public examples."""

from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from docs import ROOT, require

sys.path.insert(0, str(ROOT / "tests"))
from receipts import executions

CAT = ROOT / "tools/examples.json"
INDEX = ROOT / "examples/README.md"
PREP = {
    "offline": "Blood 0.0.26, Clang 16+, Python 3.9+ and POSIX sh",
    "http": "sh tests/http.sh fetch",
    "browser": "sh tests/http.sh fetch && sh tests/htmx-browser.sh fetch",
    "graphql": "sh tests/graphql.sh fetch",
}
GROUPS = "dsl elements attributes components forms htmx svg extensions rendering limits stories tailwind".split()
SCRIPTS = {g: g + "-consumer" for g in GROUPS}
SCRIPTS.update(
    {
        "basic": "consumer",
        "http": "http",
        "tailwind-app": "tailwind-app",
        "htmx-http": "htmx-http",
        "htmx-browser": "htmx-browser",
        "graphql": "graphql",
    }
)


def unique(pairs):
    d = dict(pairs)
    require(
        len(d) == len(pairs), f"duplicate example or field in {[k for k, _ in pairs]}"
    )
    return d


def catalog():
    return json.loads(CAT.read_text(), object_pairs_hook=unique)


def check(entries, root=ROOT):
    used = set()
    for key, e in entries.items():
        g, s = e["group"], e["selector"]
        require(g in SCRIPTS and re.fullmatch("[a-z0-9-]+", key), key)
        tier = {
            "http": "http",
            "tailwind-app": "http",
            "htmx-http": "http",
            "htmx-browser": "browser",
            "graphql": "graphql",
        }.get(g, "offline")
        require(
            e["tier"] == tier and (root / "docs" / (e["guide"] + ".md")).is_file(), key
        )
        require(e["mode"] == ("serve" if s == "serve" else "check"), key)
        require(e["mode"] == "serve" or e["expect"], key)
        sources = e["sources"]
        require(sources and len(set(sources)) == len(sources), key)
        for src in sources:
            p = root / "examples" / (src + ".blood.example")
            require(p.is_file(), f"{key}: missing {src}")
            used.add(src)
        if tier == "offline":
            src = (root / "examples" / (sources[0] + ".blood.example")).read_text()
            labels = re.findall(r'^test "([^"]+)"', src, re.M)
            require(labels and labels == e["expect"], f"{key}: labels")
            selector = (
                "" if g in ("basic", "rendering", "limits") else labels[0].split()[-1]
            )
            require(s == selector and re.fullmatch("[a-z0-9-]*", s), f"{key}: selector")
            for label, minimum in e["assertions"].items():
                require(
                    len(
                        re.findall(
                            r"\bassert\b",
                            src.split(f'test "{label}"')[1].split("\ntest ")[0],
                        )
                    )
                    >= minimum
                    > 0,
                    f"{key}: missing assertion {label}",
                )
            require(set(labels) == set(e["assertions"]), key)
        else:
            require(
                s == "test" or (s == "serve" and g in ("http", "htmx-browser")), key
            )
    found = {
        str(f.relative_to(root / "examples")).removesuffix(".blood.example")
        for f in (root / "examples").rglob("*.blood.example")
    }
    require(found == used, f"unmapped example sources {found ^ used}")


def render(entries):
    lines = [
        "# Run an example",
        "",
        "From the checkout run \x60sh examples/run.sh list\x60, then \x60sh examples/run.sh homepage\x60.",
        "Use \x60sh examples/run.sh --all-offline\x60 for every offline check. Stop a live server with Ctrl-C.",
        "Checks verify the listed outcomes and exit. Other files in the same row support the main example.",
        "",
    ]
    for tier, prep in PREP.items():
        rows = [(k, e) for k, e in entries.items() if e["tier"] == tier]
        if not rows:
            continue
        lines += [
            f"## {tier.title()}",
            "",
            prep if tier == "offline" else f"Prepare once with \x60{prep}\x60.",
            "",
            "| ID | Guide | Source files | Expected result |",
            "| --- | --- | --- | --- |",
        ]
        for k, e in rows:
            src = ", ".join(f"[{s}]({s}.blood.example)" for s in e["sources"])
            result = ", ".join(e["expect"]) or "Live server prints a loopback URL"
            lines.append(
                f"| \x60{k}\x60 | [{e['group']}](../docs/{e['guide']}.md) | {src} | {result} |"
            )
        lines.append("")
    return "\n".join(lines)


def execute(item):
    key, e = item
    args = ["sh", "tests/" + SCRIPTS[e["group"]] + ".sh"]
    if e["selector"]:
        args.append(e["selector"])
    tier = e["tier"]
    if tier != "offline":
        graph = "http" if tier == "browser" else tier
        if (tier == "browser" and not Path(".tools/htmx/htmx.min.js").is_file()
                or subprocess.run([sys.executable, "-B", "tests/packages.py", graph, "check"],
                                  stdout=subprocess.DEVNULL).returncode):
            raise ValueError(f"{key}: prepare with {PREP[tier]}")
    if e["mode"] == "serve":
        os.execvp("sh", args)
    # Offline clients use one-shot workspaces. Reclaim their private build
    # stores on exit without touching a prepared integration or the root.
    with tempfile.TemporaryDirectory() as cache:
        env = dict(os.environ, BLOOD_CACHE_DIR=cache, BLOOD_OFFLINE="1") if tier == "offline" else None
        r = subprocess.run(args, text=True, stdout=subprocess.PIPE,
                           stderr=subprocess.STDOUT, timeout=600, env=env)
    require(r.returncode == 0, f"{key}: {r.stdout}")
    if tier == "graphql":
        print(r.stdout, end="")
    for label in e["expect"]:
        if e["group"] in ("rendering", "basic"):
            n = 5 if e["group"] == "rendering" else 1
            executions(r.stdout, n)
        else:
            marker = label + " passed" if tier == "offline" else label
            require(marker in r.stdout.splitlines(), f"{key}: missing {marker}")
    return key


def main(args):
    entries = catalog()
    check(entries)
    if args == ["--generate"]:
        INDEX.write_text(render(entries))
        return
    if args == ["list"]:
        print(render(entries), end="")
        return
    if args == ["--all-offline"]:
        selected = {k: e for k, e in entries.items() if e["tier"] == "offline"}
    else:
        require(
            len(args) == 1 and args[0] in entries,
            f"Unknown example {args}. Run sh examples/run.sh list",
        )
        selected = {args[0]: entries[args[0]]}
    require(selected, "empty example selection")
    print("Expected", *selected, flush=True)
    if len(selected) == 1:
        observed = [execute(next(iter(selected.items())))]
    else:
        with ThreadPoolExecutor(max_workers=int(os.environ.get("HTML_TEST_WORKERS", "4"))) as pool:
            observed = list(pool.map(execute, selected.items()))
    require(observed == list(selected), "missing example result")
    print("Verified", *observed)


if __name__ == "__main__":
    try:
        main(sys.argv[1:])
    except ValueError as exc:
        sys.exit(str(exc))
