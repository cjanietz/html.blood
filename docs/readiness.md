# Qualifying a local candidate

Start in a clean public Git checkout with the M10 baseline in its history.
Use the [development toolchain](development.md#toolchain) on Apple silicon.
This checks one revision locally. It changes no version, tag or remote.
Run the [offline verifier](conformance.md) before preparing optional packages.

```sh
python3 -B tests/test_readiness.py
python3 -B tests/readiness.py run core install api references stress asan ubsan
sh tests/http.sh fetch
sh tests/htmx-browser.sh fetch
python3 -B tests/readiness.py run http refusals htmx browser http-bench htmx-bench
python3 -B tests/readiness.py run performance
```

Preparation is the only network step. Existing verified caches can be reused.
After preparation, `python3 -B tests/readiness.py run` runs all suites.
The checker records the revision, Git tree, compiler and store, HTTP lock,
reference manifest, benchmark drivers, exit status, counts and log digests.
Review the API file list for unintended additions and the browser log for
the Chromium version. Inspect failing logs before rerunning a named suite.

| Suite | Evidence required |
| --- | --- |
| core | 115 package tests twice, 111 client pass lines, 164 rejection lines, [seed tiers](fuzzing.md) and [fixture coverage](conformance.md) |
| install | Three tests twice using the same Git revision and lock, including an offline lock check |
| api | Earlier public signatures, version, grants and lock unchanged, limited API additions only |
| references | Five pinned input checksums and six catalog checks, refreshed separately per the [reference guide](../tools/README.md) |
| stress, asan, ubsan | One stress selection and 115 tests under each separate sanitizer |
| http, refusals, htmx | 11 and 8 tests per build, ten isolated refusals, loopback and teardown |
| browser | DOM probes, integrity control, both interaction modes and successful loopback completion |
| http-bench, htmx-bench | 18 and 9 checked release measurements |
| performance | 74 original and 30 runtime measurements, three runs and seven samples each |

Pull requests and main pushes run core, HTTP, refusals, HTMX and browser.
Weekly and manual runs add the other nine suites. CI uploads separate
evidence artifacts. Timing review remains separate from the workflow.
Only a manual candidate tier with 100,000 seeds per suite per build can
qualify. Suite runners use private temporary directories and reap servers.
The HTTP and browser caches remain under `.blood/http` and `.tools/htmx`.
Missing prerequisites, stale locks and mismatched assets block their suites.
To discard evidence remove only the generated `build/qualification` directory
and `build/conformance.json` in the disposable checkout.

## Review and decision

Inspect the logs, [comparison rules](performance.md#reviewing-performance)
and `build/qualification/perf/comparison.json`. Record the result in
`build/qualification/review.json`. Use the tree from `git rev-parse HEAD^{tree}`.
List unresolved critical issues in the critical array. Record each required
disposition by workload key, with a reason and the approving maintainer's
name in `accepted_by` when explicit acceptance is required. For example,
a review with no findings or required dispositions has this shape.

```json
{
  "tree": "<reviewed Git tree>",
  "critical": [],
  "dispositions": {},
  "limitations": ["One Chromium version and host", "Source coverage and allocation counts unavailable"]
}
```

Run `python3 -B tests/readiness.py check`. Success writes
`build/qualification/summary.json` with all suite counts, coverage,
performance and review. A failed check removes the old summary.
The report only describes this checkout and its reviewed inputs.
Publishing and tagging remain separate maintainer decisions.
