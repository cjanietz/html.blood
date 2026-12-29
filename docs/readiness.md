# Qualifying a local candidate

Start in a clean public Git checkout with the M10 baseline in its history.
Use the [development toolchain](development.md#toolchain) for Linux x86-64
or macOS ARM64. Local qualification checks one revision without changing
any version, tag or remote. Hosted validation requires separate GitHub
Actions results for the same revision.
Run the [offline verifier](conformance.md) before preparing optional packages.

```sh
python3 -B tests/test_readiness.py
python3 -B tests/test_release.py
python3 -B tests/readiness.py run core install api references stress asan ubsan examples
sh tests/http.sh fetch
sh tests/htmx-browser.sh fetch
sh tests/graphql.sh fetch
python3 -B tests/readiness.py run http refusals htmx browser adapter servers graphql tailwind-app links http-bench htmx-bench
python3 -B tests/readiness.py run performance
```

Preparation and the external link audit use the network. Existing verified caches can be reused.
After preparation, `python3 -B tests/readiness.py run` runs all suites.
The checker records the revision, Git tree, compiler and store, HTTP, experiment and GraphQL locks,
reference manifest, benchmark drivers, exit status, counts and log digests.
Review the API file list for unintended additions and the browser log for
the Chromium version. Inspect failing logs before rerunning a named suite.

Measure the baseline and candidate on the same host. The benchmark driver
reads the CPU model from `/proc/cpuinfo` on Linux and from `sysctl` on macOS.
It rejects an empty CPU model or a mismatch in CPU, operating system,
toolchain, compiler or measurement settings. Collect a fresh baseline
when switching hosts. Reports record peak process RSS in MiB regardless
of the binary unit Blood displays.

| Suite | Evidence required |
| --- | --- |
| core | 115 package tests twice, 114 client pass lines, 164 rejection lines, [seed tiers](fuzzing.md) and [fixture coverage](conformance.md) |
| install | Version, three limit tests and the homepage twice using the same Git revision and lock, including an offline lock check |
| api | M10 core plus limited API, original 1.0 declarations, reviewed 2.0 result, synchronized versions and exact grants and locks |
| references | Five pinned input checksums and six catalog checks, refreshed separately per the [reference guide](../tools/README.md) |
| stress, asan, ubsan | One stress selection and 115 tests under each separate sanitizer |
| http, refusals, htmx | 11 and 8 tests per build, ten isolated refusals, loopback and teardown |
| browser | DOM probes, integrity control, both interaction modes and successful loopback completion |
| http-bench, htmx-bench | 18 and 9 checked release measurements |
| examples | All 74 offline IDs and their expected case labels |
| adapter | Fresh compiler inventory from the prepared HTTP workspace |
| servers | Both live selectors, HTTP status, content and closed listeners |
| graphql | Directory, changed data and rejected input under the independent lock |
| tailwind-app | Loopback checks for live CSS, fingerprinted CSS, conditional requests and HEAD |
| links | Nine independent destinations with bounded retries. First-party URLs have [separate gates](releasing.md) |
| performance | 74 original and 30 runtime measurements, three runs and seven samples each |

All five CI jobs target Ubuntu 24.04 x86-64 for every event. Check the
runner labels and the `Linux x86_64` setup output for each job.
Pull requests and main pushes run core, HTTP, refusals, HTMX, adapter,
browser, live servers, GraphQL and Tailwind. Main also installs the pinned checkout.
The Monday 03:17 UTC and manual workflows run all 20 suites. CI uploads
separate evidence artifacts including `build/documentation.json` for core. Timing review remains separate from the workflow.
On the canonical repository, a manual candidate branch run verifies the public
SHA install. Runs on `main` also verify the public branch install.
Only a manual candidate tier with 100,000 seeds per suite per build can
qualify. Suite runners use private temporary directories and reap servers.
Use a private session for each job. Under `BLOOD_CACHE_DIR/graphs`, each
integration has a separate platform and lock-specific directory with
`v1/pkgs` and workspace stores. Offline checks disable Git for lock replay.
Browser assets live under `.tools/htmx` and the session browser directory.
Missing prerequisites, stale locks and mismatched assets block their suites.
To discard evidence remove only the generated `build/qualification` directory
and both `build/conformance.json` and `build/documentation.json` in the disposable checkout.
Repeat the affected fetch command in a new session to recover. See the
[guide checks](documentation.md#diagnosing-a-failure) for standalone runs.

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
  "revision": "<full reviewed commit SHA>",
  "tree": "<reviewed Git tree>",
  "critical": [],
  "dispositions": {},
  "limitations": ["One Chromium version and host", "Source coverage and allocation counts unavailable"]
}
```

Run `python3 -B tests/readiness.py check`. Success writes
`build/qualification/summary.json` with all suite counts, coverage,
performance and review. The documentation section compares the saved inventories
with a fresh audit and records expected and observed example IDs by tier.
It counts declarations and members, reference entries, excluded owners, example
sources, runnable IDs, checked blocks, procedures, links, installation routes and
security labels separately. Local Git evidence covers this revision only. A failed check removes the old summary.
The report only describes this checkout and its reviewed inputs.
Publishing and tagging remain separate maintainer decisions.
