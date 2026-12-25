# Compatibility

Both packages declare `1.0.0`. Check the [release record](releasing.md)
for how to verify the published revision separately from a local build.

| Area | Verified configuration | Evidence |
| --- | --- | --- |
| Core | Blood 0.0.20, build 9858feae, store c0ae8ad1, Clang 16+ prerequisite | [Toolchain](development.md#toolchain) |
| Host | Apple silicon macOS, POSIX sh and Python 3.9+ for the check tools | [Local measurements](performance.md) and [CI configuration](../.github/workflows/ci.yml) |
| HTTP | Native 0.1.0 from the v0.0.20 source, one workspace | [Pinned dependency graph](../tests/http/package.lock) |
| Browser | HTMX 2.0.11, Playwright 1.58.0 and Chromium 145.0.7632.6 in the M11 run | [Preparation](htmx.md) and [interaction assertions](../tests/htmx/browser.py) |
| GraphQL | Independent Git client with parser and server 0.1.0 | [Fixture lock](../tests/graphql/package.lock) |

Other environments need independent checks. [E01](architecture.md) used
a stand-in for the standalone HTML package. Actual coexistence with a
future native HTML store remains unverified. Blood 0.0.20 rejects stored
trailing callbacks and nested selection of the adapter from the root Git
layout. Use [forwarded children](composition.md) and the [single checkout](http.md).

## The 1.x contract

The [stable list](../tools/stable-api.json) records each qualified name,
reference family, signature and ordered public members at 1.0. All listed
entries are stable except the compiler-generated equality implementation
for private Content. There are no experimental exports. Examples, private
storage and compiler probes are outside this contract. Each family in the
[reference](reference/README.md) links to a guide and a tested client.
Use the [adapter check](documentation.md#api-reference) for fresh HTTP evidence.

| Impact on existing clients | Release |
| --- | --- |
| Correct a defect within the documented behavior | Patch |
| Add an independent helper with unchanged calls and results | Minor |
| Change a borrow to a move, require a grant, remove or rename an entry | Major |
| Add a variant that breaks an exhaustive match or change a required field | Major |
| Break documented escaping, serialization order, errors or completion | Major |

Compatibility covers [fragment reuse](composition.md), [limit accounting](limits.md)
and [HTTP responses](http-responses.md), including withholding failed output.
For example, changing the failure for a duplicate attribute can break a
match even when the successful HTML stays identical. Keep the existing
[error client](../examples/errors.blood.example) and [limit cases](../examples/limits.blood.example)
passing across compatible updates. Include a migration path for every break.
