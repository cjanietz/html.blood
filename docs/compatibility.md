# Compatibility

The development manifests declare `0.1.0` for both packages. M12 describes
release-candidate readiness. No stable release or public installation is
implied.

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
