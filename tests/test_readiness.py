"""Negative controls for release evidence. No Blood or prepared cache needed."""
import copy
import unittest

from measure import compare
from seeds import batches, shards
from readiness import COVERAGE, INVENTORY, SUITES, TIERS, validate, example_ids, documentation_summary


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
            return dict(environment=dict(samples=7), runs=[
                {name: dict(ns=n, process_peak_rss_mib=2)} for n in (ns - 1, ns, ns + 1)])
        base = report(100)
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
