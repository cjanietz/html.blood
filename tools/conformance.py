"""Join the checked catalogs to executed public clients. Run after the core suite."""
from concurrent.futures import ThreadPoolExecutor
import hashlib
import os
import subprocess
import json
from pathlib import Path
import re
import sys
import tempfile

import attributes
import elements
import htmx
import svg

ROOT = Path(__file__).resolve().parents[1]


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def verify(log):
    passed = set(log.splitlines())
    evidence = {}

    def record(group, key, label):
        require(label + " passed" in passed, f"Missing client {label} for {key}")
        rows = evidence.setdefault(group, {})
        require(key not in rows, f"Duplicate {group}/{key}")
        rows[key] = label

    tags = elements.inventory()
    elements.coverage(tags)
    for row in tags:
        for call in row.get("calls", []):
            record("html", call, "elements forms")

    rows = attributes.inventory()
    attributes.evidence(rows)
    form = (ROOT / "tests/form-attributes.blood.example").read_text()
    form_keys = {k for names in re.findall(r'^\s*verify\("([^"]+)"', form, re.M) for k in names.split()}
    for row in rows:
        if row["status"] == "supported":
            key = row["evidence"]
            group = row["context"] if row["context"] in ("role", "aria") else "attribute"
            record(group, key, "forms vocabulary" if key in form_keys else "attributes forms")

    svg.check_clients()
    names, regular, properties, _ = svg.inventory()
    for tag in svg.FIELDS:
        record("svg", tag, "svg forms")
    record("svg", "nested svg", "svg forms")
    fixture = (ROOT / "tests/svg-contexts.blood.example").read_text()
    actual = set()
    for literal in re.findall(r'assert case\d+ is \.Ok\(v\) && v.read\(\).contains\((".*")\)', fixture):
        start = json.loads(literal)
        tag = start.split()[0][1:]
        actual.update((name, tag) for name in re.findall(r' ([\w-]+)="', start))
    for (name, tag), policy in regular.items():
        if ": " not in policy:
            require((name, tag) in actual, f"Missing SVG expectation {tag}/{name}")
            record("svg-attribute", tag + "/" + name, "svg contexts")
    for case in ("host", "fields", "slots", "library"):
        record("custom", case, "extensions " + case)

    htmx.guide()
    hx = json.loads((ROOT / "tools/htmx.json").read_text())
    headers = []
    for group, name, status, _, _, _, source in hx:
        if status in ("supported", "restricted"):
            if source.endswith("/http.blood.example"):
                headers.append(group + "/" + name)
            else:
                record("htmx", group + "/" + name, "htmx vocabulary")

    sources = list(ROOT.glob("*.blood")) + list((ROOT / "tests").glob("*.blood"))
    tests = {}
    for path in sources:
        if not path.is_file():
            continue
        for name, body in re.findall(r'^test "([^"]+)"(.*?)^}', path.read_text(), re.M | re.S):
            require(name not in tests, f"duplicate test {name}")
            tests[name] = body
    count = len(tests)
    pattern = rf"^ok listed=0 picked={count} executed={count} passed={count} failed=0 skipped=0 refused=0$"
    require(len(re.findall(pattern, log, re.M)) == 2, f"Expected both builds of {count} package tests")
    corpus = json.loads((ROOT / "tests/security.json").read_text())
    require(set(corpus) == set("text attributes destinations scripts restricted forms htmx svg custom ownership isolation".split()),
            "Missing security category")
    for key, cases in corpus.items():
        require(len(set(cases)) == len(cases) >= 2, f"Incomplete security group {key}")
        for case, minimum in cases.items():
            assertions = re.findall(r"\b(?:assert |invalid_filter \{|svg_error\()", tests.get(case, ""))
            require(len(assertions) >= minimum > 0, f"Missing assertion for {key}/{case}")
    for proof in ("forge rejected (privacy_violation)", "spent rejected (use_after_move)",
                  "limit ownership passed", "limit preset passed"):
        require(proof in passed, f"Missing control {proof}")

    errors = re.findall(r"^    (\w+)$", (ROOT / "builder.blood").read_text().split("pub enum RenderError {")[1].split("}")[0], re.M)
    error_cases = {kind: sorted(name for name, body in tests.items() if f".Err(.{kind})" in body)
                   for kind in errors}
    require(len(errors) == 9 and all(error_cases.values()), f"Unexercised errors {error_cases.keys()}")
    limits = set(re.findall(r"boundary\(\.(\w+),", tests["limit boundary matrix"]))
    require(len(limits) == 9, "Incomplete resource boundaries")
    examples = {}
    companions = {"components/card": "components", "components/iteration": "collections"}
    for path in (ROOT / "examples").rglob("*.blood.example"):
        key = str(path.relative_to(ROOT / "examples")).removesuffix(".blood.example")
        if key == "graphql":
            suite = "graphql"
        elif key.startswith("http/"):
            suite = "http"
        elif key.startswith("htmx-application/") or key == "htmx-events":
            suite = "htmx"
        elif key in ("basic", "rendering", "fragments", "errors"):
            n = 1 if key == "basic" else 5
            require(re.search(rf"^ok listed=0 picked={n} .*passed={n} failed=0 skipped=0 refused=0", log, re.M),
                    f"Missing client {key}")
            suite = "core"
        else:
            labels = re.findall(r'^test "([^"]+)"', path.read_text(), re.M)
            if key in companions or key.startswith("application/"):
                labels = ["component example " + companions.get(key, "application")]
            require(labels and all(label + " passed" in passed for label in labels), f"Missing example {key}")
            suite = "core"
        examples[key] = suite
    require(len(examples) == 85, "Review example inventory")
    controls = {"client_passes": len(re.findall(r"^.* passed$", log, re.M)),
                "rejections": len(re.findall(r"^.* rejected", log, re.M))}
    require(controls == {"client_passes": 114, "rejections": 164}, f"Incorrect client counts {controls}")
    report = {
        "controls": controls, "examples_by_suite": examples,
        "error_cases": error_cases, "boundary_cases": sorted(limits),
        "inventory": {"html": len(tags), "attributes_aria_roles": len(rows), "htmx": len(hx),
                      "svg": len(names), "svg_regular": len(regular), "svg_presentation": len(properties)},
        "passing": {group: len(keys) for group, keys in evidence.items()},
        "evidence": evidence, "package_tests_per_build": count, "security": corpus,
        "requires_http_suite": headers, "source_coverage": "unavailable",
        "inputs": {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                   for p in (ROOT / "tools").glob("*") if p.suffix in (".json", ".txt", ".tsv")},
    }
    return report


def run(command):
    with tempfile.TemporaryDirectory() as cache:
        env = dict(os.environ, BLOOD_OFFLINE="1")
        if command[0] == "sh":
            env["BLOOD_CACHE_DIR"] = cache
        result = subprocess.run(command, cwd=ROOT, stdout=subprocess.PIPE, env=env,
                                stderr=subprocess.STDOUT, text=True, timeout=600)
    if result.returncode:
        raise SystemExit(f"Failed {command}\n{result.stdout}")
    return result.stdout


def main():
    sys.path.insert(0, str(ROOT / "tests"))
    import toolchain
    toolchain.identity()
    for tool in ("elements", "roles", "attributes", "htmx", "svg", "extensions"):
        print(run([sys.executable, "-B", f"tools/{tool}.py"]), end="", flush=True)
    results = [run(["blood", "test"]), run(["blood", "test", "--release"])]
    # Only disposable clients run concurrently. They never share a Blood store.
    clients = ["consumer", "experiments", "rendering-consumer", "stories-consumer"]
    for group in ("dsl", "elements", "attributes", "components", "forms", "htmx", "svg", "extensions", "limits"):
        clients.extend([group + "-consumer", group + "-rejections"])
    for log in results:
        print(log, end="", flush=True)
    with ThreadPoolExecutor(max_workers=int(os.environ.get("HTML_TEST_WORKERS", "4"))) as pool:
        for log in pool.map(run, [["sh", "tests/" + name + ".sh"] for name in clients]):
            print(log, end="", flush=True)
            results.append(log)
    report = verify("".join(results))
    print(run([sys.executable, "-B", "tests/seeds.py", os.getenv("SEED_COUNT", "256")]), end="")
    print(json.dumps(report["passing"], sort_keys=True))
    (ROOT / "build/conformance.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
