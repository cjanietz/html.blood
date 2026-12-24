# Development

## Toolchain

Use Blood 0.0.20 with its matching `std-store` directory beside the compiler,
Clang 16 or newer and a POSIX shell. Put the compiler directory on `PATH`.
The [CI workflow](../.github/workflows/ci.yml) shows how to download and
verify the macOS Apple Silicon archive. Run `blood -V` and `clang --version`
to check your installation.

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
```

Expect 86 package tests in each build, one version client test, results for
E01 through E24, five rendering client passes and six rendering rejections.
The DSL adds eight named client examples, a separate passing control
and 19 compiler rejections. The additional element suite runs six examples,
a fixture covering all 158 call forms and 36 rejection checks. Expected rejections count as successful
checks only when the matching compiler diagnostic is present.
A cached result can report `executed=0` with `passed=1`. The client script
copies the library into a temporary workspace beside a client with `caps: []`
and runs the [version example](../examples/basic.blood.example).

Pull requests and pushes to `main` run the shared verification script.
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
the four locked Blood dependencies into a temporary workspace. It tests
the HTTP buffer with explicit grants and needs no running server. The
offline E02 check exercises the refusals using the lock alone.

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
use the prepared cache and a disposable workspace. Expect nine selected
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

CI splits the core, HTTP and browser jobs on pull requests and main pushes.
Reproduce HTTP checks with the three commands above followed by
`sh tests/htmx-http.sh`. This compiles eight selected checks in both builds,
including the event example. The native application serves a local fixture
in this job. The loopback supervisor also exercises assertion failure,
request timeout and termination. Startup waits five seconds and termination
escalates to a kill after two seconds.

The browser job runs these commands in a separate checkout.

```sh
sh tests/http.sh fetch
sh tests/htmx-browser.sh fetch
sh tests/htmx-browser.sh test
```

Preparation uses Python 3, venv, pip, curl and network access. The runner
checks the runtime digest before serving it. Chromium uses fresh contexts,
blocks off-origin requests and exercises the [task flow](htmx.md) and
compiled examples on loopback. Test-only routes handle example submissions
and inspect a known multipart fixture. Controlled delays and HTTP failures
are injected by the browser tests. The standalone server excludes these
routes. Browser launch, actions and navigation use timeouts. CI limits the
browser test step to five minutes. Scheduled jobs also record timings.
