# Maintaining the guides

The reference baseline is the integrated M11 tree
`b604806121c9c8d9fa44c28218140bbbafbc8ce9`. Its qualification report used a
disposable commit with that same tree. Recheck the public files for each
candidate. Do not reuse the previous tree's pass results.

Use Blood 0.0.26 with the build for your host and store `33f2e756`.
The root `html_dsl` 2.0.0 has no dependencies or grants.
Inspect it with `blood map --sig html_dsl`.
Inspect `html_dsl_http` 2.0.0 in the [prepared workspace](http.md).
It grants nothing to the core and grants Clock, Fs, Net, Process, Random
and Scheduler to native HTTP. Change package versions together during [release preparation](releasing.md).
Keep fixture locks independent of the package version.

The [conformance report](conformance.md) records keys under
`evidence` for html (159), attribute (202), role (81), aria (47),
htmx (32), svg (54), svg-attribute (390) and custom (4). These counts
measure different things. Compare the actual keys and test labels with
[the catalogs](../tools/README.md) and [security cases](../tests/security.json).
Check all nine [limit categories](limits.md), nine original errors and
eleven trust boundaries, then follow [candidate review](readiness.md).
Local qualification includes HTTP, browser and measurement evidence.
It cannot establish that hosted CI passed.

Run `python3 -B tests/test_docs.py` for offline link and catalog controls.
Compare local Markdown with `python3 -B tools/docs.py`. Retain previous
anchors or supply a forwarding page. Register runnable IDs and supporting
sources in [the manifest](../tools/examples.json), then refresh the example
index with `python3 -B tools/examples.py --generate`. Check the result with
`sh examples/run.sh list`.

## API reference

From the checkout run `python3 -B tools/api_reference.py` for the live
core comparison. The compiler lists declarations with `blood map --sig`.
The checker reads structured type bodies with `blood show --json` to retain
fields and alternatives. Inspect ambiguous access with the corresponding
[client](../examples/README.md) and compiler rejection suite. Private
storage is omitted. The [2.0 snapshot](../tools/adapter-api-v2.json) supports
offline lookup. Preserve both the [stable declarations](../tools/stable-api.json)
and [1.0 adapter](../tools/adapter-api.json). Only the reviewed native HTML
result differs in the new inventory.
It never qualifies the adapter without `sh tests/reference-http.sh` after
HTTP preparation.

To refresh intentionally, run `sh tests/reference-http.sh --generate`,
then `python3 -B tools/api_reference.py --generate`. Review the declarations
and authored family notes, regenerate the documentation map with
`python3 -B tools/docs.py --refresh`, then repeat all three checks without
the generation flags. A missing or unreadable declaration blocks comparison.

## Diagnosing a failure

Run `sh tests/verify.sh` for offline verification, including the independent
[workspace procedure](../tests/local-client.sh). After the conformance
report exists, use `python3 -B tools/doc_checks.py` to isolate the documentation
checks. See `build/documentation.json` for the matched source and block IDs.
The [negative tests](../tests/doc_negative.py) exercise missing evidence,
stale signatures, changed excerpts, ambiguous matches and absent caches.
Run them with `python3 -B tests/doc_negative.py`.

Compare the [reviewed steps](../tools/procedures.json) with the checkout
commands in the guides. Keys include the starting line of each fence.
When a procedure changes, rehearse it in a disposable client and update its
reviewed steps and test together. The checker reads shell blocks as text.
The [snippet map](../tools/doc_checks.py) matches whole clients or unique
excerpts, and checks the expected homepage bytes against its assertion.
An illustration must be labeled immediately above its fence.

Run `python3 -B tools/doc_checks.py --external` separately with network
access. Each HTTPS request has a 15 second time limit and at most two retries
within an overall 60 second process limit. This checks reachability. Local
anchor checks run offline. See [candidate review](readiness.md) for all
prepared runs, schedule, logs and final evidence.
