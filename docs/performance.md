# M2 rendering baseline

Run `python3 -B tests/bench.py` from the repository root with Python 3
and the Blood toolchain. The [driver](../tests/bench.py) copies the root
package into a temporary directory, generates benchmark functions and
checks the entire expected output for each workload before measuring.
Benchmarks are separate from routine verification.

## Local measurements

Apple M4 Max, macOS 27.2.1, Apple Clang 21.0.0, Blood 0.0.20
(`9858feae`, store `c0ae8ad1`). Two independent runs passed all
28 release checks and timed all 28 cases with `blood bench` at -O3.
Each run used seven samples, 50 ms warmup and 50 ms minimum measurement.
The harness chooses the iteration count automatically and reports time per
iteration. One iteration builds and finishes one output. Input construction
and fragment preparation happen before timing.

Default uses a new builder. Reserved requests the exact expected byte count.
The two timing columns per mode show median nanoseconds per iteration
in runs 1 and 2. Throughput uses run 2 and counts serialized output in
decimal MB/s. For expansion-heavy input this exceeds the input rate.

| Workload | Bytes | Default ns 1 / 2 | Reserved ns 1 / 2 | MB/s default / reserved |
| --- | ---: | ---: | ---: | ---: |
| empty | 0 | 13.77 / 13.91 | 14.40 / 14.84 | n/a |
| plain1k | 1,000 | 454.6 / 489.2 | 517.5 / 476.7 | 2044.2 / 2097.8 |
| plain10k | 10,000 | 4191.1 / 5080.4 | 5976.6 / 4335.7 | 1968.3 / 2306.4 |
| plain100k | 100,000 | 49653 / 44354 | 43102 / 44142 | 2254.6 / 2265.4 |
| plain1m | 1,000,000 | 427853 / 436561 | 493703 / 436279 | 2290.6 / 2292.1 |
| escape | 24,000 | 19906 / 19037 | 17829 / 17905 | 1260.7 / 1340.4 |
| unicode | 9,000 | 4287.7 / 4256.7 | 4255.7 / 4541.3 | 2114.3 / 1981.8 |
| numbers | 5,000 | 20487 / 20034 | 19184 / 19050 | 249.6 / 262.5 |
| depth10 | 110 | 638.7 / 657.8 | 618.9 / 632.5 | 167.2 / 173.9 |
| depth100 | 1,100 | 6078.2 / 6243.4 | 6003.6 / 6048.7 | 176.2 / 181.9 |
| reuse | 7,000 | 10252 / 10509 | 9678.4 / 9722.0 | 666.1 / 720.0 |
| attrs10 | 170 | 726.5 / 734.5 | 643.0 / 664.7 | 231.4 / 255.8 |
| attrs100 | 1,700 | 6440.4 / 6599.5 | 6351.3 / 6502.8 | 257.6 / 261.4 |
| attrs1000 | 17,000 | 63829 / 64622 | 62884 / 63603 | 263.1 / 267.3 |

Plain input repeats ten ASCII letters. Escape uses 1,000 repetitions of
the five escaped characters. Unicode repeats `é漢🙂` 1,000 times.
Numbers writes -42 and 17 consecutively 1,000 times. Depth wraps empty
text in 10 or 100 nested divs using generated named functions because
Blood 0.0.20 rejected recursive callback linking. Reuse inserts the same
escaped fragment 1,000 times. Each attribute case writes one size
attribute per input element, with 10, 100 or 1,000 elements.

Peak process RSS includes the harness. Allocation counts and per-render
memory were not measured. The variation between runs is a reason to
repeat these measurements on the target machine before choosing capacity
hints. These numbers set no CI threshold.

## M4 element comparisons

On 24 December 2026, `python3 -B tests/bench.py` passed 40 release
preflight checks and timed all 40 cases on the toolchain and machine
listed above. The twelve additional checks compare the complete output
of each implementation against the same expected bytes before timing.
Both paths use default capacity. The primitive path calls the internal
checked renderer directly. The public path includes construction of the
options used in the example.

| Workload | Bytes | Public median ns | Primitive median ns |
| --- | ---: | ---: | ---: |
| 1,000 rows with one cell each | 20,000 | 137341 | 133350 |
| 10,000 marks containing an ampersand | 180,000 | 740646 | 731016 |
| 100 nested divs | 1,100 | 6620.8 | 6226.7 |
| Select with 1,000 options | 18,017 | 83604 | 73427 |
| 1,000 headers with class, scope and both spans | 56,000 | 296893 | 252048 |
| 1,000 ruby annotations with Unicode and escaping | 40,000 | 149078 | 150077 |

These are single-run medians from seven samples per case. Attribute-heavy
cells showed the largest absolute difference in this run. The harness
does not isolate allocation counts or memory per element. Repeat the
measurements before drawing conclusions about small differences.

## M5 data attributes

Run `python3 tests/bench.py --attributes`. On the same local Blood 0.0.20
toolchain, seven release samples (50 ms warmup, 50 ms minimum) used one div
with prebuilt data-k0 through data-kN options. The duplicate case appends
another data-k0 and fails before emission. Preflight checks complete strings
or DuplicateAttribute before timing. These measurements are advisory.

| Distinct keys | Valid median ns | Late duplicate median ns |
| ---: | ---: | ---: |
| 5 | 449.2 | 126.3 |
| 10 | 1006.3 | 355.2 |
| 25 | 2694.7 | 1253.2 |
| 50 | 7500.9 | 4217.7 |
| 100 | 21364 | 16221 |

Peak process RSS was 2.0–2.1 MiB. Per-render allocation counts were unavailable.
The prior-name scan grows quadratically. Revisit indexing if real pages
frequently place dozens of fields on one tag.

## M6 component comparisons

Run `python3 -B tests/bench.py --components` for all pairs, or append
a name such as `separated` for just that pair. The driver compiles the
[client iteration functions](../examples/components/iteration.blood.example)
into its temporary benchmark package. All 16 independent release output
checks passed before each run. A changed badge of the same serialized
length failed its comparison in a disposable copy.

Apple M4 Max, macOS 27.2.1, Apple Clang 21.0.0, Blood 0.0.20
(`9858feae`, store `c0ae8ad1`). Each column shows median nanoseconds
per finished output from seven samples at -O3, 50 ms warmup and 50 ms
minimum measurement. Runs 1 and 2 used separate temporary packages.

| Pair | Output bytes | Direct 1 | Direct 2 | Component 1 | Component 2 |
| --- | ---: | ---: | ---: | ---: | ---: |
| badge | 22 | 94.16 | 95.16 | 94.49 | 94.78 |
| nested | 60 | 219.9 | 219.1 | 219.3 | 219.1 |
| cards | 41,000 | 138,319 | 138,844 | 138,270 | 139,774 |
| rows | 190,000 | 1,380,354 | 1,385,787 | 1,400,146 | 1,376,151 |
| separated | 19,999 | 221,706 | 212,154 | 197,618 | 195,647 |
| layout | 90 | 375.4 | 379.1 | 378.2 | 377.2 |
| reuse | 22,000 | 77,358 | 76,669 | 11,659 | 11,588 |
| forward | 57 | 264.8 | 257.1 | 265.2 | 266.0 |

Badge and nested render one escaped label, alone and inside two
containers. Cards renders 1,000 articles. Rows uses a direct loop or
`each_or_else` for 10,000 single-cell rows. Separated uses an indexed
loop or a predicate accepting all 10,000 values. Layout compares inline
header, main and footer with a forwarded card. Forward constructs the
ID and class directly or combines two borrowed options per render.

Input vectors, source options and a single reusable badge are prepared
before timing. The badge component row measures the standalone render
cost of preparing that fragment. Reuse compares 1,000 fresh badge writes
with 1,000 insertions of its completed bytes. The latter took about
one sixth of the time on this input. The rows comparison changed order
between runs. These are local baselines without a timing gate. Peak
process memory does not measure per-render allocations, which remain
unmeasured.

## M7 form workloads

Run `python3 -B tests/bench.py --forms`. On 24 December 2026 an Apple M4
Max running macOS 27.2.1, Apple Clang 21.0.0 and Blood 0.0.20 (9858feae,
store c0ae8ad1) passed eight release preflights. The runner compared full
bytes or the expected UnsupportedAttribute failure before timing. Each
median covers seven samples at -O3 with 50 ms warmup and 50 ms minimum
measurement. One iteration builds and finishes one result. Field IDs and
the registration email are prepared before timing. No timing threshold
applies to CI. Allocation counts were unavailable.

| Workload | Output bytes | Median ns per render |
| --- | ---: | ---: |
| Login | 286 | 1,477.7 |
| Registration | 321 | 1,745.0 |
| 50 required fields | 2,040 | 12,453 |
| 500 required fields | 20,890 | 122,257 |
| Select with 1,000 options | 18,017 | 94,689 |
| Select with 10,000 options | 180,017 | 935,974 |
| Text input with ten attributes | 152 | 1,066.2 |
| 500 buttons then a rejected file value | No result | 52,702 |

## M8 native HTTP handoff

After [HTTP preparation](http.md), run `sh tests/http.sh bench`.
The [benchmark generator](../tests/http/bench.py) verifies the completed
bytes and compares native and adapter response bodies and HTTP/1.1 wire
output for eight workloads before timing 16 functions. The native control
passes the same checked markup directly to the trusted native constructor.
The adapter uses its public API. Neither path includes socket I/O.

Two runs on Apple M4 Max, macOS 27.2.1, Apple Clang 21.0.0, Blood 0.0.20
(9858feae, store c0ae8ad1) used -O3, seven samples, 50 ms warmup and a
50 ms minimum measurement. Times are median nanoseconds per iteration.
Bytes count one HTML representation, excluding HTTP headers.

| Workload | Bytes | Native 1 | Adapter 1 | Native 2 | Adapter 2 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Convert to native HTML | 14 | 5.40 | 5.30 | 5.08 | 5.07 |
| Construct response | 14 | 6.58 | 6.47 | 6.53 | 6.51 |
| Serialize response | 14 | 31.48 | 31.05 | 32.30 | 31.22 |
| Render fragment and respond | 14 | 94.79 | 95.67 | 94.33 | 93.25 |
| Dashboard | 532 | 2601.8 | 2512.7 | 2500.0 | 2510.3 |
| Escape 1,024 groups | 13312 | 16186 | 16979 | 16435 | 16560 |
| Large document | 139305 | 633680 | 626513 | 633578 | 622378 |
| Batch of 100 fragments | 14 each | 9711.9 | 9396.3 | 9424.2 | 9378.4 |

The first three rows clone a prepared value per iteration for equal
ownership costs. Serialization includes writing to a fresh byte buffer
and reading it back as a string. Other rows include fresh rendering,
including sample model construction for the dashboard. The batch reports
time for all 100 responses. The small differences vary across runs.
Compiler optimizations and concurrent machine load affect these numbers.
They establish neither an allocation count nor an HTTP throughput limit.

## HTMX 2.0.11 workloads

Measured on Apple M4 Max, macOS 27.2.1, Blood 0.0.20 (#9858feae,
store #c0ae8ad1). Run `sh tests/http.sh fetch` once, then run
`sh tests/htmx-http.sh bench` twice. The [workload generator](../tests/htmx/bench.py)
checks nine complete outputs in release mode before invoking `blood bench`
at -O3 with seven samples, 50 ms warmup and 50 ms minimum measurement.
Both columns show median nanoseconds per iteration.

| Workload | Bytes | Run 1 | Run 2 |
|---|---:|---:|---:|
| Reload button | 39 | 229.9 | 234.3 |
| Debounced search | 134 | 855.5 | 856.2 |
| 100 interactive rows | 10,580 | 56,435 | 55,662 |
| 1,000 interactive rows | 107,780 | 552,807 | 566,932 |
| JSON settings | 96 | 354.4 | 346.9 |
| Primary and two out-of-band siblings | 100 | 535.7 | 537.6 |
| Three event headers | 141 | 947.6 | 945.0 |
| Full document | 140 | 637.4 | 632.9 |
| Same section alone | 66 | 374.3 | 371.7 |

Byte counts cover rendered UTF-8 markup, except the event row which counts
the three serialized header lines including CRLF. That timing includes
building a small HTML response and attaching the events. The last two
workloads render the same control and section, adding a doctype, title and
document structure for the full page. They isolate rendering costs and
omit transport, compression, DOM work, JavaScript and application data
access. Machine load and compiler optimization affect results. Scheduled CI
records timings without an elapsed-time threshold.

## M11 comparison baseline

The [M10 snapshot](development.md#m11-compatibility-baseline) ran the default,
component, form, HTTP and HTMX groups with respectively 50, 16, 8, 8 and
9 successful release preflights. The HTTP pairs produced 16 timed cases.
One seven-sample run gave these medians in ns/iteration on the recorded host.

| Workload | Median |
| --- | ---: |
| 1,000 public rows | 145874 |
| Component badge | 95.87 |
| Dense form control | 1105.6 |
| Adapter conversion | 5.35 |
| HTMX button | 230.0 |

Use repeated paired runs for regression decisions. These samples establish
the original workloads and their scale.

## Runtime workloads

Run `python3 -B tests/bench.py --runtime` for paired fragment calls with
identical bodies and independent byte checks, plus early and late element
exhaustion. The default group covers reservation and data attributes with
a duplicate in the last position. Compare 5, 10, 25, 50 and 100 keys to
distinguish validation cost from output growth. The runtime pairs include
merged and omitted classes, integer output, escaping, deep callbacks, HTML
collections, repeated fragments, form controls and mixed custom and SVG
output. A failure workload has no successful output throughput.

`sh tests/http.sh bench` adds two native rendering preflights and timings
to the eight response preflights and sixteen response timings. Both
renderers escape 1,000 paragraphs into exactly 14,000 bytes. Only this
pair measures independent native `html.Buffer` rendering on 0.0.25. The response comparisons
start with the same DSL content. Invalid dynamic attributes, checked
errors, budgets, typed SVG and custom fields have no equivalent contract
in the native buffer. They are excluded from native comparisons.

## Reviewing performance

On a clean checkout run `python3 -B tests/measure.py build/qualification/perf`.
The [reference reader](../tests/reference_core.py) selects only the audited
dependency-free M10 core and verifies the component example. Both sides
use the current harness, the same offline Blood 0.0.25 pair and matching
generated workload hashes. No older toolchain, lock or script runs.
The driver uses the same host and
records three independent runs per group at -O3 with seven samples, 50 ms
warmup and a 50 ms minimum. Each row gives the median of run medians and
their minimum and maximum. Throughput uses successful UTF-8 output bytes.
Peak process RSS includes the runtime. Per-operation allocations are
unavailable. The raw logs retain p95. Different hardware, compiler,
settings or workload sizes invalidate comparisons.

Compare the default, component and form groups with M10. Compare each web
case with its paired original callback. The initial targets are at most
5% slowdown for original callers and 10% overhead for opted-in callers.
Flag larger medians for observation. Treat a slowdown as sustained when
even the fastest candidate run exceeds the slowest reference run. Above
10% sustained, investigate and record the reason. Above 20% sustained,
correct it or obtain explicit maintainer acceptance. Recheck overlapping,
noisy runs before drawing conclusions. Timing alone never fails routine CI.

Local probes showed that scanning every limited input twice increased
the cost of 1 MB of plain text from roughly 0.45 ms to 1.52 ms. Checking
whether the worst-case six bytes per byte already fit restored the single
scan for this case. Near a limit, check each escape width before growing
the output. Fast paths also cover fitting decimal integers, empty output
and text-only insertion. Private fragment summaries still travel with
the completed value. Compare the reuse workload and process RSS before
changing that representation. The web values were retained after testing
the representative workloads and [independent boundaries](limits.md#choosing-a-route-policy).

During 1.0.0 qualification, the scalar scan varied considerably even when
both callbacks took the same single-pass path. The writer now checks
16 bytes at a time for a null or one of the five HTML escape characters.
It switches to the existing byte loop at the first matching block or
partial tail. Size checks near a limit still run before writing.

On the M4 Max above, three paired runs of the plain 10 KB, plain 1 MB,
Unicode and dense escape cases used the same inputs and seven-sample
settings as the full driver. Compared with the scalar writer in
`d16aed2`, median reserved 10 KB time fell from 6.17 to 0.92 µs and
web-limited 1 MB time fell from 638 to 96 µs. Unlimited 1 MB fragments
took 96 µs after the change. Dense escape medians rose by 0.5% to 6.7%
across the four modes. These focused measurements isolate the writer
change. The release comparison still uses the full workload sets and
the thresholds above.
