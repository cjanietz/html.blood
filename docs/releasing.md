# Releasing html.blood

## Reproducible baseline

Start with a clean full clone of main. Keep the M10 timing baseline
`b0f3af976e9d0eecc13873c19882055f101d2430` and M12 API baseline
`ea08aef31e3cf8e69d46f180d9118a13d20ee3bc` in its ancestry. Verify
each with `git merge-base --is-ancestor <commit> main`. M12 has tree
`335b4e0975858064bce5c9d44da593a8499a5a2c`. Its 19-suite report used
disposable commit `3bc48db5224871bce2396d131720c7e2c8f537d2` with that
tree. The older 14-suite M11 summary covers a different tree. Always
collect fresh evidence for the actual release commit.

M12 and the first release baseline used Apple M4 Max, macOS 27.2.1 arm64,
Apple Clang 21.0.0, Blood 0.0.20 build 9858feae with store c0ae8ad1,
HTMX 2.0.11, Playwright 1.58.0 and Chromium 145.0.7632.6. Both HTTP and
GraphQL locks and all twelve recorded input digests matched at handover.
Compare toolchains and hosts before interpreting [timings](performance.md).
The [reference](reference/README.md) covers 575 declarations and 1,207
members. The one private-owner exclusion leaves 1,781 supported entries.

## Distribution audit

Run `python3 -B tests/distribution.py audit HEAD` in a full clean clone.
Inspect the reviewed history, including deleted paths and commit messages.
Check author information and findings privately. The automated checks flag
common credential formats, binary data, local paths and unreviewed large
objects. Review unusual files manually. Resolve findings before any push.
A history change requires a new baseline review. Never publish private refs.
Use [local exclusions](development.md) in each contributor checkout.

Check the [license](../LICENSE) and [notices](../NOTICE) against the reviewed
references. Reproduce the generated inventories with `sh tests/references.sh`.
Use the recorded HTTP and GraphQL locks for externally fetched dependencies.
Keep browser assets and local planning files out of every distribution.

Confirm private vulnerability reporting is enabled for the intended owner
and repository. Check the [policy](../SECURITY.md) destination while signed
in without submitting a report. A disabled or inaccessible setting blocks
publication even when the public repository page loads.

## Release decisions

The [repository](https://github.com/cjanietz/html.blood) and private form
are checked at the remote stage. Verify the [stable release](https://github.com/cjanietz/html.blood/releases/tag/v2.1.0)
after publication. These three exact URLs are pending during the local
audit. All other external URLs must pass locally.

Follow [candidate qualification](readiness.md), including manual performance
review. Run `python3 -B tests/release.py local` from the candidate clone.
Each decision reruns the evidence checks, including the clean Git identity.
A suite retry clears downstream decisions. Retain the reports outside the
published tree. Check diagnostics before retrying. A new commit needs a new
full run even if only documentation changed.

For subsequent decisions, place maintainer observations under
`build/qualification/release/`. Use `remote-review.json` and
`released-review.json`. Copy the local identity, set repository to
`cjanietz/html.blood`, include reviewer, private_reporting (verified boolean)
and the exact destinations for that stage from [the URL list](../tools/doc_checks.py).
For each key in [CHECKS](../tests/release.py) retain a redacted nonempty
`<stage>-<key>.log` and record status `passed` and its sha256 in checks.
Use evidence from actual checks only. The validator checks integrity and
completeness. The named reviewer confirms what each observation establishes.

For remote, include main SHA and runs for push and workflow_dispatch.
Each run includes id, event, sha, branch, conclusion, seeds, jobs keyed by
matrix name with individual conclusions, artifacts (names) and remote_install
(boolean). Verify the hosted artifacts and review measurements on their own
hosts. For released, include main_at_tag, tag_name, tag (type and peeled
commit) and stable (boolean). Preserve review inputs when rerunning checks.

## Recovery

Before retrying, read back the destination, default branch, main SHA,
tag object type and peeled commit, and release state. A matching completed
step can be reused with its evidence. Stop on any conflict. If only the
annotated tag exists, resume at release creation. If both exist, resume
verification. Keep incomplete public results visible. Never force-push,
move a tag or delete a distributed release to repair a failure. Qualify
corrections as a new version with migration or mitigation instructions.
Use [private reporting](../SECURITY.md) for sensitive findings.

## Publication order

1. Review the [compatibility contract](compatibility.md), [license](../LICENSE)
   and [history](#distribution-audit). Keep all package versions, the API inventory and
   consumer tests in sync. Run all 20 suites in a full clean clone and obtain
   the local decision above. Keep the SHA and approved tree with the report.
2. With publication authority, verify ownership and destination state. Create
   an empty public repository if absent, add the description and topics,
   enable issues and Actions and verify private reporting. Push just
   `refs/heads/main:refs/heads/main` after checking origin. Confirm anonymous
   checkout, default branch, SHA, README and reporting link.
3. Rehearse [both public clients](installation.md#install-from-github) and the
   [HTTP workspace](http.md) without local overrides. Verify main CI and
   dispatch the full candidate workflow for that same SHA. Inspect artifacts
   from core, HTTP, browser, GraphQL and Tailwind, including public installs. Record
   branch protection decisions and run `python3 -B tests/release.py remote`.
4. With release approval, recheck the qualified SHA, origin, main and existing
   refs. Publish only the annotated v2.1.0 tag at the approved SHA. Verify
   the peeled commit from another clone. Create the stable GitHub Release
   using the template below. Keep the tag immutable.
5. Run `python3 -B tests/distribution.py archives HEAD source.zip source.tar.gz`
   against the downloaded archives from a clean tag clone. Check the release
   links, license, reporting route, pinned consumer, offline lock, adapter
   and HTMX again. Record results alongside the original local evidence and
   run `python3 -B tests/release.py released`. Retain the report or investigate
   any incomplete stage using [recovery](#recovery).

## Release notes template

Replace bracketed fields with reviewed evidence in the GitHub Release.

**html.blood 2.1.0** · v2.1.0 · commit [full SHA] · MIT

Render checked documents and fragments with components, typed forms,
accessible attributes, HTMX and inline SVG. Use Blood 0.0.26 with its matching
store and Clang 16+. Install the [core by commit](installation.md#install-from-github)
without grants. In the checkout run `sh tests/dsl-consumer.sh homepage`
to verify [the first document](../examples/homepage.blood.example) with
`Alice &amp; Bob` escaped once. Use [one workspace](http.md) for optional
HTTP and [progressive enhancement](htmx.md). The optional Tailwind packages
provide [typed styles](tailwind.md), [static CSS builds](tailwind-build.md),
and [HTTP stylesheet serving](tailwind-http.md) in the same workspace.

[Checked rendering](security.md) escapes data. It does not sanitize arbitrary
markup or authorize destinations. [Limits](limits.md) are opt-in. Review the
[2.x policy](compatibility.md) and [migration guidance](migration.md).
Verified on [host and browser] with [qualification summary and run URLs].
Line, branch and allocation counts are unavailable. Include limitations and
reviewed dispositions. Resolve all relative links against the release tag.
