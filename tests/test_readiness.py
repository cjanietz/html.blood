"""Negative controls for release evidence without remote package acquisition."""
import copy
import json
import os
import subprocess
import tempfile
import toolchain
import packages
from pathlib import Path
import unittest
from unittest.mock import patch

from measure import compare, cpu_model, parse, verify_logs
from seeds import batches, shards, verify_batch, verify_series
from readiness import (COVERAGE, INVENTORY, SUITES, TIERS, documentation_summary,
                       example_ids, observed, prerequisites, validate)


class Toolchain(unittest.TestCase):
    def test_host_versions(self):
        compilers = {
            ("Linux", "x86_64"): "9278c48edc81db9220234b180c73261177c5ff21a9477821be065aedc5ef90c5",
            ("Darwin", "arm64"): "26b182748a5841e77e28639e3947219ba9b5a68178938a35604a5d1b1edd85dd",
        }
        for host, compiler in compilers.items():
            pin = toolchain.PINS[host]
            with self.subTest(host=host), patch("toolchain.platform") as platform, \
                    patch("toolchain.command") as cmd, patch("toolchain.verify_files") as files, \
                    patch("toolchain.shutil.which", return_value="/isolated/blood"), \
                    patch.dict(os.environ, self.environment(Path("/isolated")), clear=True):
                platform.system.return_value, platform.machine.return_value = host
                plain = f"blood 0.0.26 (#{compiler[:8]}, store vintage #33f2e756)"
                details = dict(ok=True, version="0.0.26", compiler=compiler,
                               store_vintage="33f2e756688864bcbc952064089fa84073a1b6ed2eb1b9409b9452d736046e06")
                for line, data in [(plain, details), (plain.replace("0.0.26", "0.0.25"), details),
                                   (plain, dict(details, compiler="unexpected")),
                                   (plain, dict(details, version="0.0.25")),
                                   (plain, dict(details, store_vintage=details["store_vintage"][:-1]))]:
                    cmd.side_effect = ["clang version 18.1", line, json.dumps(data)]
                    if line == plain and data == details:
                        self.assertEqual(toolchain.identity(), dict(**pin, plain=plain, details=details))
                        files.assert_called_with(Path("/isolated"), pin)
                    else:
                        with self.assertRaises(ValueError):
                            toolchain.identity()
                cmd.side_effect = ["clang version 15.0"]
                with self.assertRaisesRegex(ValueError, "Clang"):
                    toolchain.host_pin()
        with patch("toolchain.platform.machine", return_value="unknown"):
            with self.assertRaisesRegex(ValueError, "no pinned Blood"):
                toolchain.host_pin()

    @staticmethod
    def environment(root):
        return dict(BLOOD_STD_STORE=str(root / "std-store"), BLOOD_TOOLCHAIN="local",
                    BLOOD_TOOLCHAIN_AUTO="0", BLOOD_NO_VERDICT_CACHE="1",
                    BLOOD_CACHE_DIR=str(root.parent / "cache"))

    def test_before_extraction_and_reuse(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d).resolve()
            pin = toolchain.host_pin()
            (root / f"blood-{toolchain.VERSION}-{pin['target']}.tar.gz").write_bytes(b"corrupt")
            with patch("toolchain.host_pin", return_value=pin), patch("toolchain.subprocess.run") as extract:
                with self.assertRaisesRegex(ValueError, "archive digest"):
                    toolchain.install(root)
                extract.assert_not_called()
                self.assertFalse((root / "toolchain").exists())
            binary = root / "blood"
            binary.write_bytes(b"incorrect")
            binary.chmod(0o700)
            with self.assertRaisesRegex(ValueError, "binary"):
                toolchain.verify_files(root, pin)
            fixture = dict(pin, executable=toolchain.digest(binary))
            (root / "std-store").mkdir()
            store = root / "std-store/sysroot.k2"
            for data in (None, b"foreign"):
                if data:
                    store.write_bytes(data)
                with self.assertRaisesRegex(ValueError, "store"):
                    toolchain.verify_files(root, fixture)
            with self.assertRaisesRegex(ValueError, "incomplete"):
                toolchain.verify_files(root, dict(fixture, sysroot=toolchain.digest(store)))

    def test_no_dispatch_before_verification(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d).resolve()
            stub = root / "blood"
            marker = root / "called"
            stub.write_text(f'#!/bin/sh\necho called > "{marker}"\n')
            stub.chmod(0o700)
            env = dict(self.environment(root / "expected"), PATH=f"{root}:{os.environ['PATH']}")
            for override in ({}, {"BLOOD_TOOLCHAIN": "latest"}, {"BLOOD_TOOLCHAIN_AUTO": "1"},
                             {"BLOOD_OFFICIAL_REPO": "unreviewed"}, {"BLOOD_PKG_CACHE": str(root)}):
                with self.subTest(override=override), patch.dict(os.environ, {**env, **override}, clear=True):
                    for graph in packages.INPUTS:
                        with self.assertRaisesRegex(ValueError, "redirected|selection|overrides"):
                            packages.prepare(graph, fetch=True)
                    self.assertFalse(marker.exists())
            for graph in packages.INPUTS:
                result = subprocess.run(["python3", "-B", "tests/packages.py", graph, "fetch"],
                                        env=dict(PATH=env["PATH"], BLOOD_CACHE_DIR=str(root / "empty")),
                                        capture_output=True, text=True)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(packages.PREP[graph], result.stderr)
                self.assertFalse(marker.exists())

    def test_preparation_failures(self):
        with patch("packages.prepare", side_effect=ValueError("incomplete")):
            for name in ("adapter", "refusals", "http", "servers", "browser", "graphql"):
                with self.assertRaisesRegex(ValueError, ("graphql" if name == "graphql" else "http") + ".sh fetch"):
                    prerequisites(name)
            prerequisites("core")


class BenchmarkHost(unittest.TestCase):
    def test_peak_rss_units(self):
        log = """ok listed=0 picked=4 executed=4 passed=4 failed=0 skipped=0 refused=0
html_dsl.bench_small      10  11  512 B
html_dsl.bench_medium     20  21  512.0 KiB
html_dsl.bench_large      30  31  934.8 MiB
html_dsl.bench_largest    40  41  1.14 GiB
bench: 4 benchmarks (-O3)
"""
        rows = parse(log, 4)
        self.assertEqual({name: row["process_peak_rss_mib"] for name, row in rows.items()},
                         {"small": 1 / 2048, "medium": 0.5, "large": 934.8, "largest": 1.14 * 1024})
        for bad in (log.replace("GiB", "GB"), log.replace("1.14 GiB", "-"),
                    log.replace("bench_largest", "bench_large")):
            with self.assertRaises(ValueError):
                parse(bad, 4)

    @patch("measure.platform.system", return_value="Linux")
    def test_linux_cpu_model(self, _system):
        with patch.object(Path, "read_text", autospec=True) as read, patch("measure.command") as cmd:
            read.return_value = ("model : 1\nmodel name : \t\n model name\t: Example: CPU  \n"
                                 "model name : Another CPU\n")
            self.assertEqual(cpu_model(), "Example: CPU")
            read.assert_called_once_with(Path("/proc/cpuinfo"))
            read.return_value = "model : 1\nmodel name : \t\n"
            with self.assertRaisesRegex(ValueError, "missing CPU model"):
                cpu_model()
            read.side_effect = PermissionError()
            with self.assertRaisesRegex(ValueError, "cannot read CPU model"):
                cpu_model()
            cmd.assert_not_called()

    @patch("measure.platform.system", return_value="Darwin")
    def test_mac_cpu_model(self, _system):
        with patch.object(Path, "read_text") as read, patch("measure.command", return_value="Apple M4") as cmd:
            self.assertEqual(cpu_model(), "Apple M4")
            cmd.assert_called_once_with("sysctl", "-n", "machdep.cpu.brand_string")
            cmd.return_value = ""
            with self.assertRaisesRegex(ValueError, "empty macOS CPU model"):
                cpu_model()
            read.assert_not_called()


class Evidence(unittest.TestCase):
    def setUp(self):
        self.identity = {"revision": "head", "tree": "a", "blood": "compiler", "inputs": {"lock": "1"}}
        self.rows = [dict(name=name, identity=self.identity, observed=n, expected=n,
                          event="workflow_dispatch", status="passed") for name, (_, n) in SUITES.items()]
        self.coverage = dict(passing=COVERAGE.copy(), inventory=INVENTORY,
                             controls=dict(client_passes=114, rejections=164),
                             evidence={key: list(range(n)) for key, n in COVERAGE.items()},
                             security=list(range(11)), requires_http_suite=list(range(19)),
                             package_tests_per_build=115, error_cases=list(range(9)),
                             boundary_cases=list(range(9)), examples_by_suite=list(range(90)))
        self.review = dict(revision="head", tree="a", critical=[], limitations=["no line coverage"], dispositions={})
        self.comparisons = {}

    def check(self, rows):
        validate(rows, self.identity, self.coverage, self.review, self.comparisons)

    def test_suites(self):
        self.check(self.rows)
        for rows in (self.rows[:-1], self.rows + [self.rows[1]]):
            with self.assertRaises(ValueError):
                self.check(rows)
        for changes in [dict(status=s) for s in ("blocked", "skipped", "failed")] + [
            dict(observed=0), dict(event="schedule"), dict(identity={"tree": "old"}),
            dict(identity=dict(self.identity, inputs={})), dict(identity=dict(self.identity, blood="other"))]:
            with self.assertRaises(ValueError):
                self.check([dict(self.rows[0], **changes)] + self.rows[1:])

    def test_coverage_and_findings(self):
        self.review["revision"] = "disposable"
        with self.assertRaisesRegex(ValueError, "commit"):
            self.check(self.rows)
        self.review["revision"] = "head"
        self.review["critical"].append("incorrect output")
        with self.assertRaises(ValueError):
            self.check(self.rows)
        self.review["critical"].clear()
        self.coverage["passing"]["html"] -= 1
        with self.assertRaises(ValueError):
            self.check(self.rows)

    def test_timings(self):
        name = "default/rows_default_100"
        def report(ns):
            return dict(environment=dict(samples=7, cpu="Example CPU"), runs=[
                {name: dict(ns=n, process_peak_rss_mib=2)} for n in (ns - 1, ns, ns + 1)])
        base = report(100)
        for missing in ({}, {"cpu": ""}, {"cpu": "  "}, {"cpu": None}):
            incomplete = dict(base, environment=dict(samples=7, **missing))
            with self.assertRaisesRegex(ValueError, "missing CPU model"):
                compare(incomplete, incomplete)
        with self.assertRaisesRegex(ValueError, "incompatible environments"):
            compare(dict(base, environment=dict(base["environment"], os="Darwin")),
                    dict(base, environment=dict(base["environment"], os="Linux")))
        bad = copy.deepcopy(base)
        bad["environment"]["cpu"] = "other"
        wrong_size = report(100)
        wrong_size["runs"][0]["other"] = {}
        for other in (bad, wrong_size, dict(base, runs=base["runs"][:2])):
            with self.assertRaises(ValueError):
                compare(base, other)
        for n, label in [(101, "within target"), (108, "observe"), (115, "investigate"), (130, "acceptance")]:
            self.comparisons = compare(base, report(n))
            row = self.comparisons[name]
            self.assertEqual(row["review"], label)
            self.assertEqual((row["median_ns"], row["max_ns"] - row["min_ns"]), (n, 2))
            self.assertAlmostEqual(row["mib_per_second"], 100e9 / n / 1048576)
        with self.assertRaises(ValueError):
            self.check(self.rows)
        self.review["dispositions"][name] = {"reason": "measured"}
        with self.assertRaises(ValueError):
            self.check(self.rows)
        self.review["dispositions"][name]["accepted_by"] = "fixture"
        self.check(self.rows)

    def test_receipts_require_actual_execution(self):
        for suite, n in [("stress", 1), ("asan", 115), ("ubsan", 115)]:
            row = f"ok listed=0 picked={n} executed={n} passed={n} failed=0 skipped=0 refused=0"
            self.assertEqual(observed(suite, row, 100000), n)
            for bad in (row.replace(f"executed={n}", f"executed=0 cached={n}"),
                        row.replace("skipped=0", "skipped=1"), row.replace("refused=0", "refused=1"),
                        row.replace("failed=0", "failed=1"), row.replace(f"picked={n}", "picked=0"),
                        row + "\n" + row, row + "\ntests/consumer.sh: line 18: root: unbound variable",
                        row + "\ntests/consumer.sh: 18: root: parameter not set", ""):
                with self.assertRaises(ValueError):
                    observed(suite, bad, 100000)
        for log in ("Measurements passed 104\nMeasurements passed 103\n",
                    "Measurements passed 104\nMeasurements passed 104\n", "Measurements passed 103\n"):
            with self.assertRaises(ValueError):
                observed("performance", log, 100000)

    def test_preflight(self):
        receipt = "ok listed=0 picked=1 executed=1 passed=1 failed=0 skipped=0 refused=0\n"
        row = "html_dsl.bench_a 1 2 3 MiB\nbench: 1 benchmarks (-O3)\n"
        self.assertIn("a", parse(receipt + row, 1))
        for bad in [receipt.replace("executed=1", "executed=0 cached=1") + row,
                    receipt + receipt + row, row, receipt + row + "bench: 2 benchmarks (-O3)\n"]:
            with self.assertRaises(ValueError):
                parse(bad, 1)

    @patch("readiness.command", return_value="a\nb")
    def test_api_receipt(self, _command):
        receipt = "API compatible 2 files\n"
        self.assertEqual(observed("api", receipt, 100000), 1)
        for bad in [receipt + receipt, "", receipt.replace("2", "1")]:
            with self.assertRaises(ValueError):
                observed("api", bad, 100000)

    @patch.dict("measure.GROUPS", {"default": 1, "runtime": 1}, clear=True)
    def test_raw_measurements(self):
        digest = "a" * 64
        log = (f"Workload SHA256 {digest}\n"
               "ok listed=0 picked=1 executed=1 passed=1 failed=0 skipped=0 refused=0\n"
               "html_dsl.bench_a 1 2 3 MiB\nbench: 1 benchmarks (-O3)\n")
        report = {"workloads": {"default": digest}, "runs": [{"default/a": parse(log, 1)["a"]}] * 3}
        with tempfile.TemporaryDirectory() as work:
            root = Path(work)
            for run in range(1, 4):
                path = root / f"baseline-default-{run}.log"
                path.write_text(log)
            verify_logs(report, root, "baseline")
            for bad in [log.replace(digest, "b" * 64), log.replace("1 2 3", "2 2 3"),
                        log.replace("executed=1", "executed=0 cached=1"), log + log]:
                path.write_text(bad)
                with self.assertRaises(ValueError):
                    verify_logs(report, root, "baseline")
            path.unlink()
            with self.assertRaises(FileNotFoundError):
                verify_logs(report, root, "baseline")

    def test_seed_evidence(self):
        output = ("query-v2 test scope=declarations\n"
                  "html_dsl.batch budget trees (depth 0, Direct) native\n  pass cases=1\n"
                  "html_dsl.batch rendering (depth 0, Direct) native\n  pass cases=1\n"
                  "ok listed=0 picked=2 executed=2 passed=2 failed=0 skipped=0 refused=0\n")
        verify_batch(output, "batch ", 1, "--dev")
        for bad in [output.replace("executed=2", "executed=0 cached=2"),
                    output.replace("rendering", "budget trees"), output + output,
                    output.replace("pass cases=1", "pass cases=0")]:
            with self.assertRaises(ValueError):
                verify_batch(bad, "batch ", 1, "--dev")
        series = ("Seeds 0:100\nblood test -k batch  --dev --seeds 0:1\n" + output +
                  "blood test -k batch  --release --seeds 0:1\n" + output.replace("native", "release") +
                  "Seeded runs passed: 100 per suite per mode\n")
        self.assertEqual(verify_series(series, 100), 2)
        for bad in [series + series, series.replace("--release", "--dev"), series.replace("0:1", "1:1"),
                    series.replace("Seeded runs passed: 100", "Seeded runs passed: 1")]:
            with self.assertRaises(ValueError):
                verify_series(bad, 100)

    def test_seed_ranges(self):
        for start, count, size in [(23, 100000, 10000), (0, 256, 7), (8, 1024, 321), (2**64 - 110, 110, 110)]:
            actual = []
            for first, length in shards(start, count, size):
                for label, offset, n in batches(first, length):
                    width = 100 if label == "batch " else 1
                    actual.extend(range(offset * width, (offset + n) * width))
            self.assertEqual(actual, list(range(start, start + count)))

    def test_documentation_ids(self):
        items = {"a": dict(group="dsl", mode="check"), "b": dict(group="dsl", mode="check")}
        for result in ("a", "a a", "a c", "b b a", "a b\nVerified a b"):
            with self.assertRaises(ValueError):
                example_ids("examples", "Expected a b\nVerified " + result, items)
        self.assertEqual(example_ids("examples", "Expected a b\nVerified a b", items), ["a", "b"])
        for drift in (["a"], ["a", "a"], ["a", "c"], []):
            with self.assertRaisesRegex(ValueError, "symbols"):
                documentation_summary({"symbols": drift}, {"symbols": ["a", "b"]}, {})

    def test_events(self):
        self.assertEqual(list(TIERS.values()), [256, 1024, 10000, 100000])


if __name__ == "__main__":
    unittest.main()
