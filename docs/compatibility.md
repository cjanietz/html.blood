# Compatibility

The renderer, HTTP adapter, and Tailwind companions declare `2.1.0`. Check the [release record](releasing.md)
for how to verify the published revision separately from a local build.

| Area | Configuration | Evidence |
| --- | --- | --- |
| Core | Blood 0.0.26, store 33f2e756, Clang 16+ prerequisite | [Toolchain](development.md#toolchain) |
| Local host | Apple silicon macOS, POSIX sh and Python 3.9+ for the check tools | [Local measurements](performance.md) |
| HTTP | Native 0.1.0 from the v0.0.26 source, one workspace | [Pinned dependency graph](../tests/http/package.lock) |
| Browser | HTMX 2.0.11, Playwright 1.58.0 and Chromium 145.0.7632.6 | [Preparation](htmx.md) and [interaction assertions](../tests/htmx/browser.py) |
| GraphQL | Independent Git client with parser and server 0.1.1 | [Fixture lock](../tests/graphql/package.lock) |

The [CI configuration](../.github/workflows/ci.yml) targets Ubuntu 24.04
x86-64. [Toolchain verification](../tests/toolchain.py) checks the host
archive, binary, bundled store, all distribution contents, compiler hash and
full store vintage. Earlier macOS measurements and Linux runs describe
their original hosts, toolchains and revisions.

The [E01 simulation](architecture.md) remains a namespace control. The
prepared HTTP workspace also verifies the real native `html` package
alongside `html_dsl`. Use [forwarded children](composition.md) and
[one checkout](http.md) for the two renderer packages.

## The 2.x contract

The five packages move together. The only approved change to the original 1.0 APIs is the
result of `html_dsl_http.into_safe_html`. See the [typed client migration](migration.md).
All other supported signatures, ownership, grants, members and observable
behavior retain the guarantees below. The same patch, minor and major
rules apply to new releases. Compare the [current adapter](../tools/adapter-api-v2.json)
and live core against the [original declarations](../tools/stable-api.json).
A fresh adapter comparison is required for qualification.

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
