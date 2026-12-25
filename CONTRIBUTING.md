# Contributing to html.blood

Start with the [development guide](docs/development.md). Run
`sh tests/verify.sh` from the repository root before submitting a change.

Keep the core usable with empty capability grants. For a public API change,
add a package test and exercise the behavior from a separate client. Keep
client examples under `examples/` with the `.blood.example` suffix so Blood
does not compile them as library source.

Describe the behavior you changed, how you verified it and any compatibility
impact. Update the [changelog](CHANGELOG.md) for user-visible changes.
Follow the [security policy](SECURITY.md) for sensitive reports.

For element changes, follow the [catalog workflow](docs/development.md#element-maintenance).
Include the catalog, regenerated Blood and reference outputs in the same
change. Author the expected HTML independently. Use Python 3.9+ for the
offline inventory check. Keep generators out of the client build.

For runtime changes, review the [limits](docs/limits.md), [fixture evidence](docs/conformance.md)
and [replay procedure](docs/fuzzing.md). Follow [candidate qualification](docs/readiness.md)
before release. Keep machine reports under the ignored build directory.

Follow the [release procedure](docs/releasing.md) for a public version.

Review [provenance](NOTICE) and [input digests](tools/README.md) before
updating reference data. Record any transformation, check each source's
terms and include required notices for material entering the distribution.
Escalate unresolved redistribution questions before publishing.
