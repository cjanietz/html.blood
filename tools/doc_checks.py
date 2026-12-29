"""Join Markdown to reviewed sources, example runners and verification records."""

from concurrent.futures import ThreadPoolExecutor
import json
import re
import subprocess
import sys
import textwrap

from docs import ROOT, MAP, audit, inventory, require, snapshot
from examples import INDEX, catalog, check, render
import api_reference as api
import stable

BLOCKS = {
    "README.md": ["examples/homepage"],
    "docs/getting-started.md": ["examples/homepage"],
    "docs/api-design.md": [None],
    "docs/elements.md": [
        "tests/dsl-control",
        "examples/recipes",
        "tests/element-forms",
    ],
    "docs/custom-elements.md": ["examples/extensions-slots"],
    "docs/http-responses.md": ["tests/http/response"],
    "docs/limits.md": ["examples/recipes"],
    "docs/rendering.md": ["examples/recipes"],
    "docs/svg.md": ["examples/recipes"],
    "docs/tailwind.md": [None, None],
    "docs/tailwind-build.md": [None, None],
    "docs/tailwind-css.md": [None],
    "docs/tailwind-http.md": [None],
}


def excerpt(body, source, where):
    # Allow a constant indentation offset. Preserve spaces within string literals.
    first = body.splitlines()[0]
    matches = 0
    lines = source.splitlines()
    for i, line in enumerate(lines):
        if line.strip() == first:
            part = "\n".join(lines[i : i + len(body.splitlines())])
            matches += int(textwrap.dedent(part) == body)
    if "\n" not in body:
        matches = source.count(body)
    require(matches == 1, f"{where}: expected one excerpt, found {matches}")


def snippets(pages):
    seen = {}
    for path, (_, _, blocks) in pages.items():
        items = [(b, n) for lang, b, n in blocks if lang == "blood"]
        sources = BLOCKS.get(path, [])
        require(len(items) == len(sources), f"{path}: classify all Blood blocks")
        for (body, n), source in zip(items, sources):
            where = f"{path}:{n}"
            if source is None:
                require(
                    "Illustration" in (ROOT / path).read_text().splitlines()[n - 3],
                    where,
                )
                continue
            original = (ROOT / (source + ".blood.example")).read_text()
            if body.startswith("namespace "):
                require(body == original.strip(), where + ": client changed")
            else:
                excerpt(body, original, where)
            seen[where] = source
    expected = [
        (b, n) for kind, b, n in pages["docs/getting-started.md"][2] if kind == "html"
    ]
    client = (ROOT / "examples/homepage.blood.example").read_text()
    require(
        len(expected) == 1
        and "assert page.read() == " + json.dumps(expected[0][0]) in client,
        f"docs/getting-started.md:{expected[0][1] if expected else 0}: expected HTML mismatch",
    )
    require(BLOCKS.keys() <= pages.keys(), "missing snippet source")
    return seen


def procedures(pages):
    return {
        f"{p}:{n}": b
        for p, (_, _, blocks) in pages.items()
        if p.startswith(("docs/tutorials/", "docs/installation.", "docs/applications/"))
        for lang, b, n in blocks
        if lang == "sh"
    }


def security(index, coverage):
    require(index and index == coverage["security"], "security evidence mismatch")
    return sorted(f"{k}/{label}" for k, cases in index.items() for label in cases)


def versions(root=ROOT):
    for name, token in [
        ("package.blood", 'version: "2.1.0"'),
        ("http/package.blood", 'version: "2.1.0"'),
        ("lib.blood", '"2.1.0"'),
        ("tailwind/package.blood", 'version: "2.1.0"'),
        ("tailwind/lib.blood", '"2.1.0"'),
        ("tailwind_build/package.blood", 'version: "2.1.0"'),
        ("tailwind_build/lib.blood", '"2.1.0"'),
        ("tailwind_http/package.blood", 'version: "2.1.0"'),
        ("tailwind_http/lib.blood", '"2.1.0"'),
        ("docs/compatibility.md", "The renderer, HTTP adapter, and Tailwind companions declare `2.1.0`"),
        ("README.md", "version `2.1.0`"),
        ("CHANGELOG.md", "## 2.1.0"),
    ]:
        require(token in (root / name).read_text(), f"release version mismatch: {name}")


def report():
    versions()
    pages = inventory()
    saved = json.loads(MAP.read_text())
    urls = audit(pages, saved)
    current = snapshot(pages)
    for path in pages:
        require(
            saved[path] == current[path], f"{path}: documentation inventory changed"
        )
    entries = catalog()
    check(entries)
    require(render(entries) == INDEX.read_text(), "stale example index")
    steps = procedures(pages)
    reviewed = json.loads((ROOT / "tools/procedures.json").read_text())
    for key in steps.keys() | reviewed.keys():
        require(
            steps.get(key) == reviewed.get(key),
            f"{key}: installation or tutorial commands changed",
        )
    local = (
        (ROOT / "tests/local-client.sh")
        .read_text()
        .split("# Begin installation procedure\n")[1]
        .split("# End installation procedure")[0]
        .strip()
    )
    require(
        local in steps.values(), "docs/installation.md: workspace procedure changed"
    )
    surface = api.inspect("html_dsl")
    surface.update(json.loads(api.ADAPTER.read_text()))
    for file, body in api.pages(surface):
        api.compare(api.OUT / file, body)
    ids = stable.compare(surface)
    coverage = json.loads((ROOT / "build/conformance.json").read_text())
    assert_ids = security(
        json.loads((ROOT / "tests/security.json").read_text()), coverage
    )
    sources = {src for entry in entries.values() for src in entry["sources"]}
    require(sources == coverage["examples_by_suite"].keys(), "example source mismatch")
    for p, expected in [
        ("tests/http/package.lock", "v0.0.26"),
        ("tests/experiments/package.lock", "v0.0.26"),
        ("tests/graphql/package.lock", "0.1.1"),
        ("tests/htmx-browser.sh", "1.58.0"),
        ("tools/htmx-reference.json", "2.0.11"),
    ]:
        require(
            expected in (ROOT / p).read_text()
            and expected in (ROOT / "docs/compatibility.md").read_text(),
            f"compatibility drift: {p}",
        )
    return dict(
        pages=sorted(pages),
        symbols=sorted(surface) + sorted(ids),
        entries=sorted(set(surface) - stable.EXCLUDED.keys()) + sorted(ids),
        excluded=stable.EXCLUDED,
        sources=sorted(sources),
        examples={k: e["tier"] for k, e in entries.items()},
        blocks=snippets(pages),
        procedures=steps,
        protections=assert_ids,
        links=sorted(
            f"{p}:{n} {url}"
            for p, (_, links, _) in pages.items()
            for url, n in links
            if not url.startswith(("https://", "http://"))
        ),
        external=urls,
        installs=["checkout", "workspace", "git", "http", "browser", "graphql"],
    )


def probe(url, run=subprocess.run):
    result = run(
        [
            "curl",
            "-fsSL",
            "--proto",
            "=https",
            "--proto-redir",
            "=https",
            "--retry",
            "2",
            "--max-time",
            "15",
            "--retry-max-time",
            "40",
            "-o",
            "/dev/null",
            url,
        ],
        capture_output=True,
        text=True,
        timeout=60,
    )
    require(result.returncode == 0, f"{url}: {result.stderr.strip()}")
    return url


REPO = "https://github.com/cjanietz/html.blood"
DESTINATIONS = {
    "remote": [REPO, REPO + "/security/advisories/new"],
    "released": [REPO + "/releases/tag/v2.1.0"],
}


def local_urls(urls):
    pending = {u for group in DESTINATIONS.values() for u in group}
    require(pending <= set(urls), "missing publication destination")
    return sorted(set(urls) - pending)


def external():
    urls = local_urls(audit(inventory(), json.loads(MAP.read_text())))
    for stage, destinations in DESTINATIONS.items():
        print("Pending", stage, *destinations)
    require(urls, "empty link audit")
    with ThreadPoolExecutor(max_workers=4) as pool:
        for url in pool.map(probe, urls):
            print("External link verified", url, flush=True)
    print("External links passed")


if __name__ == "__main__":
    if sys.argv[1:] == ["--external"]:
        external()
    else:
        results = report()
        print("Documentation counts", {k: len(v) for k, v in results.items()})
        (ROOT / "build/documentation.json").write_text(
            json.dumps(results, sort_keys=True, indent=2) + "\n"
        )
