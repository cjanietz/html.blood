"""Negative controls for release evidence. No Blood or prepared cache needed."""
import copy
from pathlib import Path
import unittest
from unittest.mock import patch

from measure import compare, cpu_model, parse
from seeds import batches, shards
from readiness import (COVERAGE, INVENTORY, SUITES, TIERS, documentation_summary,
                       example_ids, toolchain_version, validate)


class Toolchain(unittest.TestCase):
    def test_build_and_store_match_host(self):
        linux = "blood 0.0.20 (#46d1449e, store vintage #c0ae8ad1)"
        mac = "blood 0.0.20 (#9858feae, store vintage #c0ae8ad1)"
        for system, machine, expected, other in [
            ("Linux", "x86_64", linux, mac), ("Darwin", "arm64", mac, linux)
        ]:
            with self.subTest(system=system), patch("readiness.platform") as host, patch("readiness.command") as cmd:
                host.system.return_value = system
                host.machine.return_value = machine
                cmd.return_value = expected
                self.assertEqual(toolchain_version(), expected)
                cmd.assert_called_once_with("blood", "-V")
                for version in (other, expected.replace("c0ae8ad1", "deadbeef"),
                                expected.replace("0.0.20", "0.0.21")):
                    cmd.return_value = version
                    with self.assertRaises(ValueError):
                        toolchain_version()

    def test_unpinned_host(self):
        with patch("readiness.platform") as host:
            host.system.return_value = "Linux"
            host.machine.return_value = "aarch64"
            with self.assertRaisesRegex(ValueError, "no pinned Blood build"):
                toolchain_version()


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
                             evidence={key: list(range(n)) for key, n in COVERAGE.items()},
                             security=list(range(11)), requires_http_suite=list(range(19)),
                             package_tests_per_build=115, error_cases=list(range(9)),
                             boundary_cases=list(range(9)), examples_by_suite=list(range(85)))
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
