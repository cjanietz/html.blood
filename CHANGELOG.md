# Changelog

## Unreleased

## 2.1.0

- Add [typed Tailwind utilities](docs/tailwind.md) in `tw`, with modifier
  scopes, conflict-aware component overrides, and pure Blood CSS generation.
- Add [static builds](docs/tailwind-build.md) in `tw_build`, with source
  discovery, diagnostics for unresolved styles, and fingerprinted CSS and
  integrity metadata.
- Add [stylesheet serving](docs/tailwind-http.md) in `tw_http`, with live
  development CSS and immutable production assets.
- Keep the renderer and HTTP adapter APIs compatible with 2.0.1. All five
  packages use version 2.1.0 and target the Blood 0.0.26 toolchain.

## 2.0.1

- Both packages target Blood 0.0.26 with its bundled store. The HTTP
  qualification uses the matching native dependency graph.
- Reduce rendering work for large HTML attribute lists, custom elements,
  forms, access keys, SVG paths and SVG validation. Skip work on input
  and table cells after a render has failed.
- Speed up HTML escaping at tight byte limits and on text with sparse
  escapes. Reduce HTMX header validation and serialization work.
- Reuse the fixed large page in the example HTTP server and reuse the
  prepared schema and query in the GraphQL directory example.

## 2.0.0

- Both packages target Blood 0.0.25 with its bundled store. The core retains
  its grant-free API, checked completion and escaping behavior.
- **Breaking for typed HTTP clients.** The result of
  `html_dsl_http.into_safe_html` changes from `http.SafeHtml` to `html.Html`.
  Add native `html` with empty grants to clients that name it. The adapter
  still takes one completed value. The `ok` and `response` helpers still
  return `http.Response`. See [migration steps](docs/migration.md).
- HTTP and its experiment use the v0.0.25 graph. The optional directory
  example uses GraphQL and GraphQL Server 0.1.1 with one parser.
  [Setup](docs/development.md#toolchain) verifies the compiler, store
  and private cache before qualification.

## 1.0.0

First stable target for `html_dsl` and `html_dsl_http`. See the
[compatibility contract](docs/compatibility.md) and [installation guide](docs/installation.md).
The sections below describe development milestones leading to this version.
Earlier candidate numbers and 0.1.0 manifest values are historical, not release tags.

### Guides and examples

- Added [four tutorials](docs/README.md), a [public API reference](docs/reference/README.md)
  and a [runnable catalog](examples/README.md) with a blog, contact form
  and an isolated GraphQL directory.
- Added offline guide checks and [candidate evidence](docs/readiness.md)
  for prepared examples, live server cleanup and external links.

### Opt-in rendering limits

- Added [RenderLimits.web()](docs/limits.md), LimitedBuilder, limited
  fragment and document functions, LimitKind and LimitedError. Existing
  rendering APIs stay unlimited and keep the original RenderError cases.
- Added [conformance reporting](docs/conformance.md), deterministic
  [seed replay](docs/fuzzing.md) and [candidate qualification](docs/readiness.md).
  The core retains empty grants and package version 0.1.0.

### Inline SVG and custom elements

- Added [53 static SVG elements](docs/svg-coverage.md), typed geometry and
  paths, local resources, filter primitives and graphic accessibility options.
- Added a button callback for icon content and [autonomous hosts](docs/custom-elements.md)
  with checked, host-specific fields and HTML slot composition.
- Extended offline catalog and client checks and the separate HTTP adapter
  tests. Existing public signatures and package requirements are unchanged.

### HTMX support

- Added [typed HTMX attributes](docs/htmx.md), source-only external
  scripts and [optional native HTTP controls](docs/htmx-http.md).
- Added a progressive task example, offline client checks and a separately
  prepared browser suite. The core retains empty grants and version 0.1.0.

### Native HTTP for the 0.6.0 candidate

- Added the optional [html_dsl_http package](docs/http.md) for completed
  HTML, native responses and caller-selected statuses. The core retains
  empty grants and development version 0.1.0.
- Added a [loopback example](docs/http-server.md) serving the dashboard,
  a shared fragment, form feedback and safe error responses.

### Forms for the 0.5.0 candidate

- Render all 22 input types, submission overrides, autofill, file hints,
  typed constraints, selection controls, commands and calculated outputs.
- Check control-specific ARIA states and preserve escaped field errors.
- Existing calls retain their default markup. Exhaustive matches over
  InputKind and FormMethod need [new arms](docs/input-types.md).

### Components and layouts for the 0.4.0 candidate

- Added nine [component examples](docs/component-patterns.md) covering
  shared layouts, typed properties, reusable fragments, borrowed context
  and fallible children. The dashboard shares views across pages and a partial.
- Added offline client and compiler checks and eight pairs of
  [release benchmarks](docs/performance.md#m6-component-comparisons).
  The public API and development version remain unchanged.

### Element expansion for the 0.2.0 candidate

- Added 62 HTML names, bringing the [inventory](docs/element-coverage.md)
  to 102 supported names and 150 call forms.
- Added typed table spans and scope, semantic annotations, disclosures,
  templates, media, selection controls and bounded integer measurements.
- Added checked citation, media and poster destinations, six examples
  and independent checks for markup, compiler diagnostics and catalog drift.
- The development manifest and version query remain at 0.1.0.

### Initial DSL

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
