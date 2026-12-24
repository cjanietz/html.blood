# Changelog

## Unreleased

- Added public helpers for 40 HTML elements including the document root.
  Use `main_block` to render `<main>` on Blood 0.0.20.
- Added typed attributes, basic forms, checked resource links and eight
  [external client examples](docs/development.md#dsl-clients).

- Added checked document and fragment rendering, literal text escaping,
  decimal integers and borrowed fragment reuse.
- Added internal structural, attribute and URL checks for tag helpers.
- Added external ownership and failure tests, seeded regression cases and
  [release benchmarks](docs/performance.md).

- Added the dependency-free `html_dsl` package and its public `version()` query.
- Added a standalone client example and local checks for debug and release builds.
- Added a GitHub Actions workflow with weekly sanitizer checks.
