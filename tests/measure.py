"""Measure checked workloads and compare independent runs on one host."""
import argparse
import hashlib
import os
import json
from pathlib import Path
import platform
import re
from statistics import median
import subprocess

from reference_core import BASE, SELECTION, TREE
from receipts import benchmarks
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
    import toolchain
    pair = toolchain.identity()
    return dict(toolchain=pair["plain"], distribution=pair, os=platform.platform(),
                harness=hashlib.sha256(Path("tests/bench.py").read_bytes()).hexdigest(),
                cpu=cpu_model(),
                compiler=command("clang", "--version").splitlines()[0],
                samples=7, warmup_ms=50, min_ms=50, optimization="-O3")


def parse(log, count):
    benchmarks(log, count, count)
    rows = ROW.findall(log)
    require(len(rows) == len(set(r[0] for r in rows)) == count, "missing or duplicate benchmark")
    require(all(row[-1] in RSS_TO_MIB for row in rows), "unexpected peak RSS unit")
    return {name: dict(ns=float(ns), p95_ns=float(p95), process_peak_rss_mib=float(rss) * RSS_TO_MIB[unit])
            for name, ns, p95, rss, unit in rows}


def collect(rev, groups, out):
    report = dict(revision=rev, tree=command("git", "rev-parse", rev + "^{tree}"),
                  environment=environment(), allocations="unavailable", runs=[], workloads={})
    if rev == BASE:
        report["reference"] = dict(selection=SELECTION, tree=TREE, offline=True)
    for run in range(3):
        data = {}
        for group in groups:
            args = [] if group == "default" else ["--" + group]
            print(out.stem, run + 1, group, flush=True)
            log = out.with_name(f"{out.stem}-{group}-{run + 1}.log")
            with log.open("w") as stream:
                if rev == BASE:
                    args.insert(0, "--m10")
                subprocess.run(["python3", "-B", "tests/bench.py", *args],
                               env=dict(os.environ, BLOOD_OFFLINE="1"),
                               stdout=stream, stderr=subprocess.STDOUT, check=True, timeout=600)
            output = log.read_text()
            hashes = re.findall(r"^Workload SHA256 ([a-f0-9]{64})$", output, re.M)
            require(len(hashes) == 1 and report["workloads"].setdefault(group, hashes[0]) == hashes[0],
                    f"workload definitions changed for {group}")
            for name, row in parse(output, GROUPS[group]).items():
                data[group + "/" + name] = row
        report["runs"].append(data)
    out.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    return report


def verify_logs(report, directory, label):
    """Reconstruct every timing row from all three runs, including reused references."""
    groups = list(GROUPS)[:-1] if label == "baseline" else list(GROUPS)
    require(len(report["runs"]) == 3 and set(report["workloads"]) == set(groups), "incomplete timing groups")
    for run, recorded in enumerate(report["runs"], 1):
        data = {}
        for group in groups:
            text = (directory / f"{label}-{group}-{run}.log").read_text()
            hashes = re.findall(r"^Workload SHA256 ([a-f0-9]{64})$", text, re.M)
            require(hashes == [report["workloads"][group]], f"changed {label} {group} workload")
            data.update({group + "/" + key: row for key, row in parse(text, GROUPS[group]).items()})
        require(data == recorded, f"changed {label} timing rows for run {run}")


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
    require(base["environment"] == current["environment"] and current["environment"]["samples"] == 7,
            "incompatible environments")
    cpu = current["environment"].get("cpu")
    require(isinstance(cpu, str) and cpu.strip(), "missing CPU model")
    for report in (base, current):
        require(len(report["runs"]) == 3 and all(run.keys() == report["runs"][0].keys()
                for run in report["runs"]), "missing runs or mismatched workload sizes")
    keys = current["runs"][0].keys()
    require(set(base["runs"][0]) == {k for k in keys if not k.startswith("runtime/")},
            "incompatible workloads")
    if base.get("revision") == BASE:
        require(base.get("reference") == dict(selection=SELECTION, tree=TREE, offline=True)
                and set(base["workloads"]) == set(GROUPS) - {"runtime"}
                and set(current["workloads"]) == set(GROUPS)
                and all(current["workloads"][k] == v for k, v in base["workloads"].items()),
                "unverified or different reference workloads")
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
    import toolchain
    toolchain.identity()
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
        base = collect(BASE, list(GROUPS)[:-1], file)
    verify_logs(base, d, "baseline")
    if args.baseline_only:
        return
    require(not command("git", "status", "--porcelain"), "expected clean checkout")
    head = command("git", "rev-parse", "HEAD")
    current = collect(head, GROUPS, d / "current.json")
    verify_logs(current, d, "current")
    results = compare(base, current)
    (d / "comparison.json").write_text(json.dumps(results, indent=2, sort_keys=True) + "\n")
    for key, row in results.items():
        if row.get("review") in ("acceptance", "investigate"):
            print(key, row["delta_percent"], row["review"])
    print("Measurements passed", len(results))


if __name__ == "__main__":
    main()
