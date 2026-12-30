# html.blood

[![BloodPkg](https://bloodpkg.org/badge/cjanietz/html.blood.svg)](https://bloodpkg.org/pkg/cjanietz/html.blood/)

Render HTML in Blood with a single buffer, automatic escaping and checked
completion. This source targets `html_dsl` and `html_dsl_http` version `2.0.1`.
The core runs offline without external dependencies or capability grants.

[Read the guides](docs/README.md) · [Examples](examples/README.md) · [Start here](docs/getting-started.md)

[Installation](docs/installation.md) · [Tutorials](docs/tutorials/first-page.md) · [API reference](docs/reference/README.md) · [Compatibility](docs/compatibility.md)

## Try it locally

Open a [verified Blood 0.0.26 shell](docs/development.md#toolchain) with its
matching store and Clang 16 or newer. Run these commands from the repository root.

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

The result contains `<main><h1>Alice &amp; Bob</h1></main>`. Only a successful
render gives you HTML. Use `fragment` to omit the document wrapper.

## Build a page from components

[Share a layout](docs/layouts.md) or [run the dashboard](docs/component-patterns.md).

## Render a form

[Choose controls](docs/forms.md) and [show validation errors](docs/form-accessibility.md).

## Serve a page with Blood HTTP

The [optional adapter](docs/http.md) serves completed pages. Try the
[task application](docs/htmx.md) for native forms and HTMX swaps.

## More examples

[Render a profile](examples/profile.blood.example) or [display a table](docs/tables.md).

## Attributes and accessibility

[Set the page language](docs/getting-started.md#set-the-page-language) and [name controls](docs/accessibility.md).

## Inline SVG and Web Components

[Draw an icon](docs/svg.md) or [provide named slots](docs/custom-elements.md).

## Rendering limits

[Opt into per-render budgets](docs/limits.md) and review [input safety](docs/security.md).

## Development

[Contributing](CONTRIBUTING.md) · [Checks](docs/development.md) · [Security reports](SECURITY.md) · [Changelog](CHANGELOG.md)

## License

[MIT](LICENSE) · [Reference and distribution notices](NOTICE)
