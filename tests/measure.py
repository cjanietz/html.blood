"""Measure checked workloads and compare independent runs on one host."""
import argparse
import json
from pathlib import Path
import platform
import re
from statistics import median
import subprocess
import tempfile

BASE = "b0f3af976e9d0eecc13873c19882055f101d2430"
GROUPS = {"default": 50, "components": 16, "forms": 8, "runtime": 30}
ROW = re.compile(r"^html_dsl\.bench_(\S+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+) (\S+)$", re.M)
RSS_TO_MIB = {"B": 1 / 1024**2, "KiB": 1 / 1024, "MiB": 1, "GiB": 1024}


def command(*args):
    return subprocess.check_output(args, text=True, stderr=subprocess.STDOUT).strip()


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def cpu_model():
    system = platform.system()
    if system == "Darwin":
        model = command("sysctl", "-n", "machdep.cpu.brand_string")
        require(model, "empty macOS CPU model")
        return model
    require(system == "Linux", f"unsupported benchmark host {system}")
    try:
        lines = Path("/proc/cpuinfo").read_text().splitlines()
    except OSError as error:
        raise ValueError("cannot read CPU model from /proc/cpuinfo") from error
    for line in lines:
        key, _, value = line.partition(":")
        if key.strip() == "model name" and value.strip():
            return value.strip()
    raise ValueError("missing CPU model in /proc/cpuinfo")


def environment():
    return dict(toolchain=command("blood", "-V"), os=platform.platform(),
                cpu=cpu_model(),
                compiler=command("clang", "--version").splitlines()[0],
                samples=7, warmup_ms=50, min_ms=50, optimization="-O3")


def parse(log, count):
    require(f" passed={count} failed=0 skipped=0 refused=0" in log and
            f"bench: {count} benchmarks (-O3)" in log, "incomplete measurement")
    rows = ROW.findall(log)
    require(len(rows) == len(set(r[0] for r in rows)) == count, "missing or duplicate benchmark")
    require(all(row[-1] in RSS_TO_MIB for row in rows), "unexpected peak RSS unit")
    return {name: dict(ns=float(ns), p95_ns=float(p95), process_peak_rss_mib=float(rss) * RSS_TO_MIB[unit])
            for name, ns, p95, rss, unit in rows}


def collect(root, rev, groups, out):
    report = dict(revision=rev, tree=command("git", "rev-parse", rev + "^{tree}"),
                  environment=environment(), allocations="unavailable", runs=[])
    for run in range(3):
        data = {}
        for group in groups:
            args = [] if group == "default" else ["--" + group]
            print(out.stem, run + 1, group, flush=True)
            log = out.with_name(f"{out.stem}-{group}-{run + 1}.log")
            with log.open("w") as stream:
                subprocess.run(["python3", "-B", "tests/bench.py", *args], cwd=root,
                               stdout=stream, stderr=subprocess.STDOUT, check=True, timeout=600)
            for name, row in parse(log.read_text(), GROUPS[group]).items():
                data[group + "/" + name] = row
        report["runs"].append(data)
    out.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    return report


def size_of(name):
    if name.endswith(("_failure", "_duplicate", "_budget")):
        return None
    if name.endswith("_valid"):
        return 11 + sum(len(f' data-k{i}="v"') for i in range(int(name.split("_")[1])))
    return int(name.rsplit("_", 1)[1])


def summarize(report, key):
    rows = [run[key] for run in report["runs"]]
    ns = [row["ns"] for row in rows]
    require(all(t > 0 for t in ns), "invalid median")
    size = size_of(key)
    return dict(bytes=size, median_ns=median(ns), min_ns=min(ns), max_ns=max(ns),
                mib_per_second=size * 1e9 / median(ns) / 1048576 if size else None,
                process_peak_rss_mib=max(r["process_peak_rss_mib"] for r in rows))


def compare(base, current):
    require(base["environment"] == current["environment"] and current["environment"]["samples"] >= 7,
            "incompatible environments")
    cpu = current["environment"].get("cpu")
    require(isinstance(cpu, str) and cpu.strip(), "missing CPU model")
    for report in (base, current):
        require(len(report["runs"]) >= 3 and all(run.keys() == report["runs"][0].keys()
                for run in report["runs"]), "missing runs or mismatched workload sizes")
    keys = current["runs"][0].keys()
    require(set(base["runs"][0]) == {k for k in keys if not k.startswith("runtime/")},
            "incompatible workloads")
    results = {}
    for key in sorted(keys):
        summary = summarize(current, key)
        results[key] = summary
        ref = key.replace("_web_", "_original_")
        if key.startswith("runtime/") and key == ref:
            continue
        reference = current if ref != key else base
        previous = summarize(reference, ref)
        delta = 100 * (summary["median_ns"] / previous["median_ns"] - 1)
        target = 10 if ref != key else 5
        # A sustained change must also appear outside the other run range.
        sustained = summary["min_ns"] > previous["max_ns"]
        review = ("acceptance" if sustained and delta > 20 else
                  "investigate" if sustained and delta > 10 else
                  "observe" if delta > target else "within target")
        summary.update(reference=previous, delta_percent=round(delta, 2), review=review)
    return results


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("directory", type=Path)
    parser.add_argument("--baseline-only", action="store_true")
    parser.add_argument("--reuse-baseline", action="store_true")
    args = parser.parse_args()
    d = args.directory.resolve()
    d.mkdir(exist_ok=True, parents=True)
    file = d / "baseline.json"
    if args.reuse_baseline:
        base = json.loads(file.read_text())
        require(base["revision"] == BASE and base["tree"] == command("git", "rev-parse", BASE+"^{tree}"),
                "wrong baseline")
        require(base["environment"] == environment(), "incompatible environments")
    else:
        with tempfile.TemporaryDirectory() as work:
            subprocess.run(["tar", "-xf", "-", "-C", work], check=True,
                           input=subprocess.check_output(["git", "archive", BASE]))
            base = collect(work, BASE, list(GROUPS)[:-1], file)
    if args.baseline_only:
        return
    require(not command("git", "status", "--porcelain"), "expected clean checkout")
    head = command("git", "rev-parse", "HEAD")
    current = collect(".", head, GROUPS, d / "current.json")
    results = compare(base, current)
    (d / "comparison.json").write_text(json.dumps(results, indent=2, sort_keys=True) + "\n")
    for key, row in results.items():
        if row.get("review") in ("acceptance", "investigate"):
            print(key, row["delta_percent"], row["review"])
    print("Measurements passed", len(results))


if __name__ == "__main__":
    main()
