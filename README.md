# html.blood

Render HTML in Blood with a single buffer, automatic escaping and checked
completion. The `html_dsl` package is at development version `0.1.0`.
It runs offline without external dependencies or capability grants.

For progressive enhancement, try the [HTMX guide and task application](docs/htmx.md).
The [coverage guide](docs/htmx-coverage.md) lists the supported HTMX 2.0.11
options. External scripts and the [HTTP adapter](docs/htmx-http.md) are opt-in.

## Try it locally

Use Blood 0.0.20 with its matching `std-store`, Clang 16 or newer and a
POSIX shell. Run these commands from the repository root.

```sh
blood -V
sh tests/dsl-consumer.sh homepage
```

The [homepage client](examples/homepage.blood.example) compiles in a fresh
workspace and checks the exact page below. A rendering error fails the
example before any page is read.

```blood
namespace client

test "dsl example homepage" {
    let result = html_dsl.document { h =>
        h.head { h => h.title("Home") }
        h.body { h =>
            h.main_block { h => h.h1("Alice & Bob") }
        }
    }
    let .Ok(page) = result else {
        assert false
        return
    }
    assert page.read() == "<!doctype html><html><head><title>Home</title></head><body><main><h1>Alice &amp; Bob</h1></main></body></html>"
}
```

See [Getting started](docs/getting-started.md), [elements](docs/elements.md),
[attributes](docs/attributes.md) and [components](docs/composition.md).
The [inventory](docs/element-coverage.md) covers 103 supported HTML names
through 159 call forms, including the automatic root. Four names are
deferred and six are restricted. Use `main_block`
for `<main>` because Blood reserves `main` for an application entry point.

Use `document` for the doctype and HTML root, or `fragment` for content
without a wrapper. Both return a checked result. You can also create a
`Builder` directly and call `finish()`. Read the [rendering guide](docs/rendering.md)
and [security policy for input](docs/security.md) before embedding results.

- [Render a profile](examples/profile.blood.example) and [conditional rows](examples/dashboard.blood.example)
- [Build navigation](examples/navigation.blood.example) and [format an article](examples/article.blood.example)
- [Create a registration form](examples/registration.blood.example)
- [Forward layout content](examples/layout.blood.example) and [render a partial response](examples/fragment.blood.example)
- [Render text and integers](examples/rendering.blood.example)
- [Reuse completed fragments](examples/fragments.blood.example)
- [Handle errors](examples/errors.blood.example)

## Inline SVG and Web Components

The [SVG guide](docs/svg.md) covers 53 static SVG names, typed paths, local
paint references, filters and accessible labels. Run
`sh tests/svg-consumer.sh icon-library` for a [reusable sprite](examples/svg-icon-library.blood.example)
or `sh tests/svg-consumer.sh chart` for a [filtered chart](examples/svg-chart.blood.example).
Use `button_block` to give an icon-only button an accessible name.

[Autonomous custom hosts](docs/custom-elements.md) accept HTML children and
checked component fields. Run `sh tests/extensions-consumer.sh slots` to see
[named slot assignment and fallback](examples/extensions-slots.blood.example).
The application owns browser registration and client behavior.

## Render a form

Start with [form submission and controls](docs/forms.md) or run the
[registration example](examples/registration-form.blood.example) with
`sh tests/forms-consumer.sh registration-form`. The library covers all
22 [input types](docs/input-types.md), [native constraints](docs/form-constraints.md),
[autofill](docs/autocomplete.md), [accessible errors](docs/form-accessibility.md)
and [safe redisplay](docs/form-security.md). The application handles requests.

Browse [all twelve examples](docs/forms.md#runnable-examples), including
[file uploads](examples/upload-form.blood.example), [validation errors](examples/validation-errors.blood.example)
and [multiple submit actions](examples/form-actions.blood.example).

## Build a page from components

Start with [function components](docs/components.md), then compose
[layouts](docs/layouts.md) or browse the [runnable catalog](docs/component-patterns.md).
Run `sh tests/components-consumer.sh application` for the
[multi-file dashboard](examples/application.blood.example), account page,
missing page and notifications fragment.

## More examples

- [Build a glossary](examples/glossary.blood.example) and [annotate text](examples/typography.blood.example)
- [Render a table](examples/table.blood.example) and [build a disclosure](examples/disclosure.blood.example)
- [Add captioned media](examples/media.blood.example) and [collect preferences](examples/preferences.blood.example)

Run `sh tests/elements-consumer.sh table` to check a single example or
`sh tests/elements-consumer.sh` for all six and the public call fixture.

## Serve a page with Blood HTTP

The optional [html_dsl_http adapter](docs/http.md) turns a completed page
or fragment into a native response. After matching a successful render,
use `html_dsl_http.ok(move page)` or choose a status with
`html_dsl_http.response(404, move page)`. The core needs no HTTP grants.

```sh
sh tests/http.sh fetch
sh tests/http.sh serve
```

Open the printed loopback URL and try `/dashboard` and `/notifications`.
See [running the server](docs/http-server.md), [response headers and HEAD](docs/http-responses.md),
[rendering errors](docs/http-errors.md) and [buffered delivery](docs/http-streaming.md).

## Rendering limits

Use [RenderLimits.web()](docs/limits.md) to bound a fragment, a document or
a series of component calls. Existing entry points remain unlimited.
The [example](examples/limits.blood.example) handles both exhausted limits
and validation failures before sending a response.

## Development

Run `sh tests/verify.sh` for offline verification. Contributors need Python
3.9+ for the inventory check. Clients only need the Blood toolchain. See [development](docs/development.md), [ownership and failures](docs/rendering-contract.md),
[architecture](docs/architecture.md) and [performance](docs/performance.md).

The [M1 API experiments](docs/api-design.md) use a
separate operation recorder. Its traces cannot be served as HTML.
Run `sh tests/experiments.sh E24` to reproduce the five experimental
clients or browse the [compiler results](docs/compiler-experiments.md).

[Contributing](CONTRIBUTING.md) · [Security reporting](SECURITY.md) · [Changelog](CHANGELOG.md)

## Attributes and accessibility

Use `document_with` to configure the root language and direction.
Run `sh tests/attributes-consumer.sh localized-document` for an
[Arabic document](examples/localized-document.blood.example).
See [typed roles](docs/roles.md), [ARIA options](docs/aria.md),
[accessibility examples](docs/accessibility.md) and
[attribute coverage](docs/attribute-coverage.md).

Load an application-selected asset with [external_script](docs/elements.md#external-scripts).
Read the [origin, integrity and CSP requirements](docs/security.md#external-scripts) first.
