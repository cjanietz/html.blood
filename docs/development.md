# Development

## Toolchain

Start in a clean checkout on Ubuntu 24.04 x86-64 or macOS ARM64 with
Clang 16+, Python 3.9+, Git, curl, tar and a POSIX shell. Blood discovers
sources recursively. Old .blood files in ignored build directories can
introduce duplicate declarations. Keep earlier evidence in its own checkout.

Run the following from the project root. The last command opens a child
shell for the checks below. Exit that shell to restore the previous
selection. No machine-wide installation or automatic update is needed.

~~~sh
session=$(mktemp -d)
session=$(cd "$session" && pwd -P)
python3 -B tests/toolchain.py install "$session"
sh tests/with-blood.sh "$session" sh
~~~

The [installer](../tests/toolchain.py) verifies the host-specific Blood
0.0.26 archive before extracting it into a new directory. The
[launcher](../tests/with-blood.sh) clears inherited Blood overrides, puts
the verified binary first on PATH and selects its absolute sibling
`std-store` with `BLOOD_TOOLCHAIN=local` and `BLOOD_TOOLCHAIN_AUTO=0`.
It disables verdict reuse. `blood -V` reports Blood 0.0.26 and store vintage
`33f2e756`, with compiler `9278c48e` on Linux x86-64 or `26b18274` on macOS ARM64.
The verifier checks both full identifiers from `blood version --json`, the
executable and complete distribution, then runs a native standard-library test.
The [Linux workflow](../.github/workflows/ci.yml) uses the Linux distribution.

Keep `BLOOD_CACHE_DIR` private and outside every checkout. It contains
workspace stores in `v1/ws` and separate graph caches under `graphs`
keyed by toolchain, platform, integration and lock digest. Each graph
has its own `v1/pkgs` and receipts. Keep one session across preparation
and replay. Discard only your disposable session after saving evidence.
For a bad digest, wrong host, redirected tool or incomplete store, stop
and repeat setup in a new directory. See [recovery](troubleshooting.md).

## Offline checks

From the repository root, run `sh tests/verify.sh`. With the toolchain
installed, this requires no network access, package fetch, Node.js or OpenSpec.
To isolate a failure, run the individual checks in order.

```sh
blood check
blood lint
blood test
blood test --release
sh tests/consumer.sh
sh tests/experiments.sh
sh tests/rendering-consumer.sh
sh tests/stories-consumer.sh
sh tests/dsl-consumer.sh
sh tests/dsl-rejections.sh
python3 -B tools/elements.py
sh tests/elements-consumer.sh
sh tests/elements-rejections.sh
python3 -B tools/roles.py
python3 -B tools/attributes.py
sh tests/attributes-consumer.sh
sh tests/attributes-rejections.sh
sh tests/components-consumer.sh
sh tests/components-rejections.sh
sh tests/forms-consumer.sh
sh tests/forms-rejections.sh
python3 -B tools/htmx.py
sh tests/htmx-consumer.sh
sh tests/htmx-rejections.sh
python3 -B tools/svg.py
python3 -B tools/extensions.py
sh tests/svg-consumer.sh
sh tests/svg-rejections.sh
sh tests/extensions-consumer.sh
sh tests/extensions-rejections.sh
sh tests/limits-consumer.sh
sh tests/limits-rejections.sh
python3 -B tests/seeds.py 256
```

Expect 115 package tests in each build, one version client test, results for
E01 through E24, five rendering client passes and six rendering rejections.
The DSL adds eight named client examples, a separate passing control
and 19 compiler rejections. The additional element suite runs six examples,
a fixture covering all 159 call forms and 36 rejection checks. Expected rejections count as successful
checks only when the matching compiler diagnostic is present.
A cached result can report `executed=0` with `passed=1`. The client script
copies the library into a temporary workspace beside a client with `caps: []`
and runs the [version example](../examples/basic.blood.example).

The [documentation checks](documentation.md) also compare the catalog,
reference, commands, links and excerpts after the client runs.
Pull requests and pushes to `main` run the shared verification script
and independent [integration checks](readiness.md).
The weekly workflow also runs these commands.

```sh
blood test --asan
blood test --ubsan
```

## Local OpenSpec exclusions

Git keeps the planning workspace and generated integrations private to this
checkout through `.git/info/exclude`. A fresh clone does not inherit these
rules. If you use OpenSpec, run this from the repository root before staging
files. Repeating it preserves existing rules and skips duplicates.

```sh
exclude=$(git rev-parse --git-path info/exclude)
mkdir -p "$(dirname "$exclude")"
touch "$exclude"
while IFS= read -r rule; do
    grep -Fqx "$rule" "$exclude" || printf '%s\n' "$rule" >> "$exclude"
done <<'RULES'
/openspec/
/.openspec/
/.agents/skills/openspec-*/
/.codex/skills/openspec-*/
/.claude/skills/openspec-*/
/.claude/commands/opsx/
/.github/prompts/opsx-*
RULES
```

Run `git check-ignore -v openspec/config.yaml` to confirm that the local
exclude file supplies the rule. Check `git status --short` before committing.
Exclusions do not remove files already in the index.

## M1 compiler experiments

Run `sh tests/experiments.sh` for the offline suite or pass one experiment
ID. For example, `sh tests/experiments.sh E01` runs the namespace control
and the matching expected rejection. Each invocation prints the compiler
and store versions. A missing case, unexpected diagnostic or zero matches
fails verification. See the [experiment register](compiler-experiments.md).

Only the optional `sh tests/experiments.sh http-granted` command fetches
the five locked Blood dependencies into the private experiment cache. It tests
the native HTML buffer and HTTP response with explicit grants and needs no running server. The
offline E02 check starts with empty caches. It uses the frozen lock to
check the missing schedule grant, then removes the direct HTTP grants
and checks the loader refusal. Neither probe may change the lock.

## Rendering regression seeds

Replay one generated case in each build or exercise a larger range.
The same seed selects Unicode chunks, quoted delimiters, invalid extension
names and URL prefixes. Each run compares split writes and a single write
with independently assembled expected bytes.

```sh
blood test -k 'seeded rendering' --seed 1701
blood test --release -k 'seeded rendering' --seed 1701
blood test -k 'seeded rendering' --seeds 0:512
```

Run `blood map --sig html_dsl` to inspect the public entries marked
`pub`. For optional performance work, see the [benchmark instructions](performance.md).
The benchmark and inventory tools use Python 3.9+.

## DSL clients

Run `sh tests/dsl-consumer.sh` to compile the profile, dashboard, registration,
fragment, layout, homepage, navigation and article clients one at a time.
Each client checks the complete HTML. Use `sh tests/dsl-consumer.sh homepage`
for a single named example or
`sh tests/dsl-rejections.sh` for the working controls and compiler
rejections. Both scripts copy the root package into a temporary workspace
and declare empty grants for the client.

## Element maintenance

Python 3.9+ with its standard library is needed for contributor checks.
Clients compile the committed Blood sources directly. The address, mark,
mark_block and wbr pilot matched the four handwritten signatures and
literal output in an isolated client. Generate repetitive Attrs-only
wrappers to avoid repeating those same bodies across families. Keep
specialized records, destination policies and expected bytes handwritten.

Edit [the catalog](../tools/elements.json), add a literal case in
[the external fixture](../tests/element-forms.blood.example), update the
private content declaration and add any specialized fields and tests.
See [reference maintenance](../tools/README.md) for standard updates.
Run from the root with a clean copy of the inputs.

```sh
python3 tools/elements.py --write
python3 tools/elements.py
sh tests/elements-consumer.sh forms
sh tests/elements-rejections.sh
```

The first command regenerates the simple wrappers and coverage guide.
The second compares their bytes without changing either file. Use the
client command with a single example name or omit it to run all cases.

## Attribute checks

Run `sh tests/attributes-consumer.sh forms` for the public option fixture,
or replace forms with an example such as global-attributes. Omit the
argument to run them all. Run `sh tests/attributes-rejections.sh` to check
the passing control and client diagnostics. Run `python3 -B tools/attributes.py`
to compare [coverage](attribute-coverage.md) with the pinned catalogs and
assertions. After editing a catalog use `python3 tools/attributes.py --write`
to refresh the guide and form matrix test and repeat the check. See [reference refresh](../tools/README.md).

## Component checks

Run `sh tests/components-consumer.sh` for all nine isolated cases, or
`sh tests/components-consumer.sh application` for just the dashboard
and related views. See the [catalog](component-patterns.md) for individual
commands. The runner stages each selected test and its declared companion
files in a fresh client. It requires exactly one selected, passing test per
case. Run `sh tests/components-rejections.sh` for two controls and six
diagnostic checks. Both scripts are part of `sh tests/verify.sh`.

Run `python3 -B tests/bench.py --components` separately to reproduce the
[component measurements](performance.md#m6-component-comparisons).

## Form checks

Run `sh tests/forms-consumer.sh vocabulary` for the public form options,
or substitute an example name. Run `sh tests/forms-rejections.sh` to
check unsupported calls in an independent client.
The full runner covers twelve examples and a separate vocabulary client.
The rejection runner checks eleven diagnostics. Reproduce the [form benchmarks](performance.md#m7-form-workloads) with `python3 -B tests/bench.py --forms`.

## Optional HTTP checks

The [HTTP setup](http.md) runs separately from the offline core suite.

```sh
sh tests/http.sh fetch
sh tests/http.sh test
sh tests/http-rejections.sh
```

Fetch requires access to the pinned Blood packages. The other commands
use the prepared cache and a disposable workspace. Expect eleven selected
adapter tests in each of debug and release, then a loopback check and ten
compiler or permission rejections. An empty test filter, missing case,
unrelated compiler error or changed lock fails verification. If the cache
is absent, run fetch. If the lock differs, inspect the fixture manifests
and compiler version before updating it. Use [the server guide](http-server.md)
to inspect a route independently. No tests require a public listener.

## HTMX core

Run `python3 -B tools/htmx.py`, `sh tests/htmx-consumer.sh` and
`sh tests/htmx-rejections.sh` for offline coverage, isolated empty-grant
clients and diagnostic checks. Pass `vocabulary` to the consumer runner
for just the public option fixture. A coverage row stays deferred until
its client has independent expected output. Use `python3 -B tools/htmx.py --write`
to refresh the guide after reviewing the inventory. No HTTP cache or runtime
asset is needed by these steps.

## HTMX integration

CI runs the core, HTTP, browser and GraphQL jobs independently.
Reproduce HTTP checks with the three commands above followed by
`sh tests/htmx-http.sh`. This compiles eight selected checks in both builds,
including the event example. The native application serves a local fixture
in this job. The loopback supervisor also exercises assertion failure,
request timeout and termination. Startup waits five seconds and termination
escalates to a kill after two seconds.

To reproduce the browser checks locally, run these commands.

```sh
sh tests/http.sh fetch
sh tests/htmx-browser.sh fetch
sh tests/htmx-browser.sh test
```

Preparation uses Python 3, venv, pip, curl and network access. After both
fetches, only the CI browser job runs
`.tools/htmx/bin/python -m playwright install-deps chromium` to install
Chromium's Ubuntu dependencies. Local fetches leave system packages alone.

The runner checks the runtime digest before serving it. Chromium uses fresh contexts,
blocks off-origin requests and exercises the [task flow](htmx.md) and
compiled examples on loopback. Test-only routes handle example submissions
and inspect a known multipart fixture. Controlled delays and HTTP failures
are injected by the browser tests. The standalone server excludes these
routes. Browser launch, actions and navigation use timeouts. CI limits the
browser test step to five minutes. Scheduled jobs also record timings.

## M10 compatibility baseline

At `cee74659d7acda0885b37f45f64e0095d2b7c5fe`, Blood 0.0.20 reported
395 public declarations. Reproduce the original listing with
`blood map --sig html_dsl` at that revision. Its SHA-256 was
`325a0259e58e4af0d313c8a4f033f0738c7f892ac1aa44a9f6a3e26032925496`.
The HTML inventory had 103 supported names, 158 calls, four deferred
and six restricted names. The HTMX inventory, clients and rejection cases
passed. The full offline verifier passed with 94 package tests in each
build and no lint findings.

## M10 verification

The [SVG clients](svg.md) cover eight isolated cases including the forms
fixture and scope control. The [extension clients](custom-elements.md)
cover four cases. Each rejection suite first compiles a passing control.
Run the six catalog and client commands at the end of the offline list
to isolate these checks. The [refresh procedure](../tools/README.md#inline-svg-reference)
is separate from offline verification.

The adapter workspace uses `sh tests/http.sh fetch` once for preparation.
Then `sh tests/http.sh` checks the mixed custom host and inline SVG against
the original fragment, status 201, UTF-8 HTML content type and wire bytes.
All ten adapter cases passed in debug and release, plus loopback checks.

Blood 0.0.20 reported 547 public declarations. All 395 baseline signatures
were present byte for byte. The HTML reference remains at 113 names with
159 supported call forms including button_block. The SVG catalog separately
checks 54 element methods and the run helper. AddressSanitizer and
UndefinedBehaviorSanitizer each passed all 104 package tests. These checks
do not establish browser behavior. See [parser evidence](svg.md#parser-evidence)
for the feDropShadow casing difference.

The full offline suite passed in a disposable copy with all 337 candidate
files unchanged. It included earlier HTML, form, component and HTMX clients
plus 24 SVG and eight extension diagnostic cases. Separate disposable checks
caught a missing fixture, changed output, an unresolved filter input, a wrong
diagnostic expectation and stale generated code. The optional HTTP rejection
suite passed all ten cases. No dependency or grant was added to the core.

## M11 compatibility baseline

M10 commit b0f3af976e9d0eecc13873c19882055f101d2430 has clean tree
01bc97c12801aa3f2c12a04dbdd4a3d4e3a77ebd. The baseline uses Blood
0.0.20 (9858feae, store c0ae8ad1), Apple Clang 21.0.0 and macOS 27.2.1
on Apple M4 Max. The public signature listing includes Builder.svg and
Builder.custom. Both have independent consumer and rejection suites in
the offline verifier. Export that revision to reproduce the original
catalogs and generated sources before comparing a later checkout.

The prepared M10 integration run passed ten HTTP adapter checks and eight
HTMX checks per build, the permission and rejection controls, loopback and
teardown, asset integrity, and both browser interaction modes. The fixture
locks matched the exported tree.

The exported offline verifier passed 104 package tests in each build,
106 lines ending in "passed" and 161 rejection log lines across its runners.
No pre-existing failure was observed. SHA-256 of the baseline
`blood map --sig html_dsl` output was
`1bfea8d793f600870580f3d69f8fc8abb5f5fd8184734b49f807fbcf2a255ba6`.
The original catalogs and generated code are in that tree. The baseline
manifest from `shasum -a 256 tools/*.{json,tsv} *.blood` had SHA-256
`0041f74848365fb83add4dc9532cbe4f50379cc2b4835979092c2dbef5bb6d09`.

## Runtime stress and generated inputs

Follow [seed replay](fuzzing.md) for deterministic ranges. Run
`blood test --asan` and `blood test --ubsan` separately. Append `-k stress`
for one stress test alternating 1 MiB success and a one-byte-short failure.
Use independent owners for concurrent requests. These interleaved checks
exercise isolation without asserting thread safety for shared builders.
The benchmark suite uses finite generated calls for 100 levels of nesting
because recursive callback linking is unavailable on the target compiler.

The [qualification guide](readiness.md) lists the CI tiers, commands,
case counts, prerequisites, cleanup, reports and review process.
