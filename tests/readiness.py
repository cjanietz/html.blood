"""Collect and check local evidence for one clean Git candidate."""
import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import platform
import re
import subprocess
import sys
import tempfile

from measure import BASE, command, compare, environment, require

OUT = Path("build/qualification")
COVERAGE = {"html": 159, "attribute": 202, "role": 81, "aria": 47, "htmx": 32,
            "svg": 54, "svg-attribute": 390, "custom": 4}
INVENTORY = {"html": 113, "attributes_aria_roles": 529, "htmx": 55, "svg": 63,
             "svg_regular": 3938, "svg_presentation": 61}
SUITES = {
    "core": ("sh tests/verify.sh", 230),
    "install": ("sh tests/git-consumer.sh", 6),
    "http": ("sh tests/http.sh test", 22),
    "refusals": ("sh tests/http-rejections.sh", 10),
    "htmx": ("sh tests/htmx-http.sh", 16),
    "browser": ("sh tests/htmx-browser.sh test", 5),
    "examples": ("sh examples/run.sh --all-offline", 71),
    "adapter": ("sh tests/reference-http.sh", 1),
    "servers": ("python3 -B tests/example_servers.py", 2),
    "graphql": ("sh examples/run.sh graphql", 1),
    "links": ("python3 -B tools/doc_checks.py --external", 8),
    "stress": ("blood test -k stress", 1),
    "asan": ("blood test --asan", 115),
    "ubsan": ("blood test --ubsan", 115),
    "references": ("sh tests/references.sh", 5),
    "http-bench": ("sh tests/http.sh bench", 18),
    "htmx-bench": ("sh tests/htmx-http.sh bench", 9),
    "performance": ("python3 -B tests/measure.py build/qualification/perf", 104),
    "api": ("python3 -B tests/readiness.py api", 1),
}
TIERS = {"pull_request": 256, "push": 1024, "schedule": 10000, "workflow_dispatch": 100000}
BLOOD_BUILDS = {("Linux", "x86_64"): "46d1449e", ("Darwin", "arm64"): "9858feae"}


def digest(file):
    return hashlib.sha256(Path(file).read_bytes()).hexdigest()


def toolchain_version():
    host = platform.system(), platform.machine()
    require(host in BLOOD_BUILDS, f"no pinned Blood build for {host}")
    expected = f"blood 0.0.20 (#{BLOOD_BUILDS[host]}, store vintage #c0ae8ad1)"
    version = command("blood", "-V")
    require(version == expected, f"expected {expected} on {host}, got {version}")
    return version


def identity():
    require(not command("git", "status", "--porcelain"), "dirty candidate")
    version = toolchain_version()
    return dict(tree=command("git", "rev-parse", "HEAD^{tree}"), revision=command("git", "rev-parse", "HEAD"),
                blood=version, inputs={path: digest(path) for path in
                ("tests/http/package.lock", "tests/graphql/package.lock", "tools/examples.json", "tools/stable-api.json",
                 "tools/adapter-api.json", "tools/documentation.json", "tools/procedures.json",
                 "tests/security.json", "tools/htmx-reference.json", "tools/references.sha256",
                 "tests/bench.py", "tests/http/bench.py", "tests/htmx/bench.py")})


M12 = "ea08aef31e3cf8e69d46f180d9118a13d20ee3bc"


def release_inputs(read=Path.read_bytes):
    for name in ("package.blood", "http/package.blood", "lib.blood",
                 "tests/http/package.lock", "tests/graphql/package.lock"):
        expected = subprocess.check_output(["git", "show", f"{M12}:{name}"])
        if name.endswith(".blood"):
            marker = b'"0.1.0"' if name == "lib.blood" else b'version: "0.1.0"'
            require(expected.count(marker) == 1, name)
            expected = expected.replace(marker, marker.replace(b"0.1.0", b"1.0.0"))
        require(read(Path(name)) == expected, f"unexpected version, grants, logic or lock in {name}")


def api():
    files = command("git", "ls-files").splitlines()
    require(not any(re.search(r"(^|/)(\.?openspec|\.blood|\.tools|build|\.agents|\.codex)/", f)
                    for f in files), "local artifacts in tree")
    release_inputs()
    for path in files:
        if path.endswith(("package.blood", "package.blood.example", "package.lock")):
            require(not re.search(r'\.\./|file://|/Volumes/|/Users/', Path(path).read_text()), path)
    with tempfile.TemporaryDirectory() as work:
        subprocess.run(["tar", "-xf", "-", "-C", work], check=True,
                       input=subprocess.check_output(["git", "archive", BASE]))
        original = subprocess.check_output(["blood", "map", "--sig", "html_dsl"], cwd=work, text=True)
    current = command("blood", "map", "--sig", "html_dsl")
    extra = current.split("limits.blood:\n", 1)[1].split("lists.blood:", 1)[0]
    require(current.replace("limits.blood:\n" + extra, "") == original.strip(), "legacy API changed")
    require(len(extra.splitlines()) == 14 and all(name in extra for name in
            ("LimitedBuilder", "LimitKind", "LimitedError", "RenderLimits", "fragment_limited",
             "document_limited", "document_with_limited")), "unexpected API delta")
    print(command("git", "diff", "--name-status", BASE))
    print(extra)
    print("API compatible", len(files), "files")


def example_ids(name, log, entries):
    groups = {"http": "http", "htmx-http": "htmx", "htmx-browser": "browser", "graphql": "graphql"}
    selected = {}
    for key, entry in entries.items():
        suite = "servers" if entry["mode"] == "serve" else groups.get(entry["group"], "examples")
        if suite == name:
            selected[key] = entry
    if name in ("examples", "graphql"):
        for marker in ("Expected", "Verified"):
            matches = re.findall(rf"^{marker} (.+)$", log, re.M)
            require(len(matches) == 1 and Counter(matches[0].split()) == Counter(selected.keys()),
                    f"{name}: {marker} IDs differ")
    elif name == "servers":
        require(Counter(re.findall(r"^Server verified (\S+)$", log, re.M)) == Counter(selected.keys()),
                "live example IDs differ")
    else:
        for key, entry in selected.items():
            for marker in entry["expect"]:
                require(log.splitlines().count(marker) == 1, f"{key}: missing or duplicate {marker}")
    return sorted(selected)


def observed(name, log, seeds):
    if name == "adapter":
        return log.splitlines().count("Adapter API verified")
    if name == "links":
        sys.path.insert(0, "tools")
        from docs import audit, inventory, MAP
        from doc_checks import local_urls
        expected = local_urls(audit(inventory(), json.loads(MAP.read_text())))
        urls = re.findall(r"^External link verified (\S+)$", log, re.M)
        require(Counter(urls) == Counter(expected) and log.count("External links passed") == 1,
                "missing or duplicate external URL")
        return len(urls)
    if name in ("servers", "graphql", "examples", "http", "htmx", "browser"):
        ids = example_ids(name, log, json.loads(Path("tools/examples.json").read_text()))
        if name in ("servers", "graphql", "examples"):
            return len(ids)
    if name == "install":
        require(log.count("Git homepage verified") == log.count("Git version verified") == 2, "Git homepage or version")

    if name in ("core", "http", "htmx", "install", "stress", "asan", "ubsan"):
        expected = SUITES[name][1]
        builds = 1 if name in ("stress", "asan", "ubsan") else 2
        n = expected // builds
        passed = re.findall(rf"^ok listed=0 picked={n} .*passed={n} failed=0 skipped=0 refused=0", log, re.M)
        for marker in {"core": ["Local workspace verified", "Documentation counts", f"Seeded runs passed: {seeds} per suite per mode"],
                       "install": ["twice with identical lock"], "http": ["HTTP loopback checks passed"],
                       "htmx": ["HTTP loopback checks passed", "Loopback teardown passed"]}.get(name, []):
            require(log.count(marker) == 1, f"{name} missing {marker}")
        require(not re.search("runtime error:|ERROR: AddressSanitizer|UndefinedBehaviorSanitizer:", log), name)
        return len(passed) * n
    if name == "browser":
        require("Chromium " in log, "browser identity")
        return sum(log.count(x) == 1 for x in ("DOM checks passed", "Integrity mismatch blocked",
                   "Task flow passed, JavaScript=True", "Task flow passed, JavaScript=False", "HTTP loopback checks passed"))
    if name == "refusals":
        return len(set(re.findall(r"^(\S+) rejected$", log, re.M)))
    if name == "references":
        return len(re.findall(r"^tools/.*: OK$", log, re.M))
    if name.endswith("-bench"):
        return len(set(re.findall(r"^client\.bench_(\S+)", log, re.M)))
    if name == "performance":
        return int(re.search(r"^Measurements passed (\d+)$", log, re.M)[1])
    return log.count("API compatible ")


def invalidate():
    for stage in ("local", "remote", "released"):
        (OUT / "release" / (stage + ".json")).unlink(missing_ok=True)
    (OUT / "summary.json").unlink(missing_ok=True)


def collect(names, event, reuse):
    OUT.mkdir(parents=True, exist_ok=True)
    invalidate()
    before = identity()
    for name in names:
        cmd, expected = SUITES[name]
        if name == "performance" and reuse:
            cmd += " --reuse-baseline"
        print(name, cmd, flush=True)
        path = OUT / (name + ".json")
        log = OUT / (name + ".log")
        row = dict(name=name, identity=before, expected=expected, observed=0, status="blocked", event=event)
        path.write_text(json.dumps(row))
        preparation = {}
        if name in ("adapter", "http", "refusals", "htmx", "servers", "browser", "http-bench", "htmx-bench"):
            preparation[".blood/http/pkgs"] = "sh tests/http.sh fetch"
        if name in ("servers", "browser"):
            preparation[".tools/htmx/htmx.min.js"] = "sh tests/htmx-browser.sh fetch"
            preparation[".tools/htmx/bin/python"] = "sh tests/htmx-browser.sh fetch"
        if name == "graphql":
            preparation[".blood/graphql/pkgs"] = "sh tests/graphql.sh fetch"
        for asset, step in preparation.items():
            if not Path(asset).exists():
                row["reason"] = f"{name} blocked, run {step}"
                path.write_text(json.dumps(row, indent=2) + "\n")
                log.write_text(row["reason"] + "\n")
                raise ValueError(row["reason"])
        try:
            with log.open("w") as stream:
                subprocess.run(cmd.split(), stdout=stream, stderr=subprocess.STDOUT, timeout=1800, check=True,
                               env=dict(os.environ, SEED_COUNT=str(TIERS[event]), BLOOD_NO_VERDICT_CACHE="1"))
            row["observed"] = observed(name, log.read_text(), TIERS[event])
            require(row["observed"] == expected, f"{name} counts {row}")
            require(identity() == before, "source changed during run")
            row["log"] = digest(log)
            if name == "core":
                row["coverage"] = digest("build/conformance.json")
                row["documentation"] = digest("build/documentation.json")
            if name == "performance":
                row["measurements"] = {f: digest(OUT / "perf" / f) for f in
                                       ("baseline.json", "current.json", "comparison.json")}
            row["status"] = "passed"
        except Exception:
            row["status"] = "failed"
            print(log.read_text()[-2000:], file=sys.stderr)
            raise
        finally:
            path.write_text(json.dumps(row, indent=2) + "\n")


def validate(rows, candidate, coverage, reviews, comparisons):
    require(Counter(row["name"] for row in rows) == Counter(SUITES.keys()), "missing or duplicate suite")
    for row in rows:
        key = row["name"]
        require(row["status"] == "passed" and row["event"] == "workflow_dispatch" and
                row["expected"] == row["observed"] == SUITES[key][1] and row["identity"] == candidate, key)
    require(coverage["passing"] == COVERAGE and coverage["inventory"] == INVENTORY and
            {k: len(v) for k, v in coverage["evidence"].items()} == COVERAGE and
            len(coverage["security"]) == 11 and len(set(coverage["requires_http_suite"])) == 19 and
            len(coverage["error_cases"]) == len(coverage["boundary_cases"]) == 9 and
            len(coverage["examples_by_suite"]) == 85 and coverage["package_tests_per_build"] == 115, "incomplete coverage")
    require(reviews["revision"] == candidate["revision"], "wrong review commit")
    require(reviews["tree"] == candidate["tree"] and reviews["critical"] == [] and
            reviews["limitations"], "missing review, stale tree or critical findings")
    for name, result in comparisons.items():
        level = result.get("review")
        if level in ("investigate", "acceptance"):
            note = reviews["dispositions"].get(name, {})
            require(note.get("reason", "").strip(), f"unexplained {name}")
            if level == "acceptance":
                require(note.get("accepted_by", "").strip(), f"requires acceptance {name}")


def documentation_summary(recorded, current, logs):
    require(recorded.keys() == current.keys(), "documentation inventories differ")
    for key in current:
        require(recorded[key] == current[key], f"{key}: documentation drift")
    entries = json.loads(Path("tools/examples.json").read_text())
    observed_ids = [key for name, log in logs.items() for key in example_ids(name, log, entries)]
    require(Counter(observed_ids) == Counter(current["examples"].keys()), "unverified example IDs")
    tiers = {}
    for tier in sorted(set(current["examples"].values())):
        expected = sorted(k for k, t in current["examples"].items() if t == tier)
        actual = sorted(k for k in observed_ids if entries[k]["tier"] == tier)
        require(expected == actual, f"{tier}: wrong selection")
        tiers[tier] = dict(expected=expected, observed=actual, status="passed")
    return dict(inventories=recorded, tiers=tiers, counts={k: len(v) for k, v in recorded.items()})


def check():
    target = OUT / "summary.json"
    invalidate()
    candidate = identity()
    rows = [json.loads(p.read_text()) for p in OUT.glob("*.json") if p.name != "review.json"]
    coverage = json.loads(Path("build/conformance.json").read_text())
    review = json.loads((OUT / "review.json").read_text())
    perf = OUT / "perf"
    base, current, comparisons = [json.loads((perf / file).read_text()) for file in
                                  ("baseline.json", "current.json", "comparison.json")]
    require(current["revision"] == candidate["revision"] and current["tree"] == candidate["tree"] and
            base["revision"] == BASE and base["tree"] == command("git", "rev-parse", BASE + "^{tree}") and
            current["environment"] == environment() and len(comparisons) == 104 and
            compare(base, current) == comparisons, "stale performance evidence")
    validate(rows, candidate, coverage, review, comparisons)
    for row in rows:
        name = row["name"]
        log = OUT / (name + ".log")
        require(digest(log) == row["log"] and observed(name, log.read_text(), 100000) == row["observed"], name)
        if name == "core":
            require(digest("build/documentation.json") == row["documentation"], "documentation changed")
            require(digest("build/conformance.json") == row["coverage"], "coverage changed")
        if name == "performance":
            for file in ("baseline.json", "current.json", "comparison.json"):
                require(digest(perf / file) == row["measurements"][file], file)
    sys.path.insert(0, "tools")
    from doc_checks import report
    documentation = documentation_summary(json.loads(Path("build/documentation.json").read_text()), report(),
        {name: (OUT / (name + ".log")).read_text() for name in
         ("examples", "http", "htmx", "browser", "graphql", "servers")})
    summary = dict(documentation=documentation, identity=candidate, suites=rows, review=review, coverage=coverage, performance=comparisons,
                   unavailable=["line coverage", "branch coverage", "allocation counts"])
    target.write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n")
    print("Qualified", candidate["tree"], len(rows), "suites")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["run", "api", "check"])
    parser.add_argument("suites", nargs="*")
    parser.add_argument("--event", default="workflow_dispatch", choices=TIERS)
    parser.add_argument("--reuse-baseline", action="store_true")
    args = parser.parse_args()
    if args.action == "api":
        api()
    elif args.action == "check":
        check()
    else:
        collect(args.suites or list(SUITES), args.event, args.reuse_baseline)
