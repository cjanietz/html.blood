# Render a page

From the checkout, use the [Blood 0.0.25 shell](development.md#toolchain) with its matching standard store,
Clang 16 or newer and a POSIX shell. Run `sh tests/dsl-consumer.sh homepage`.
This compiles the following [client](../examples/homepage.blood.example)
with only a local dependency on `html_dsl` and no grants.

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

The test checks these bytes and prints `dsl example homepage passed`.

```html
<!doctype html><html><head><title>Home</title></head><body><main><h1>Alice &amp; Bob</h1></main></body></html>
```

In an application, handle the error or propagate the result before sending
the page. Both `document` and `fragment` return `Result<Html, RenderError>`.
Only `document` supplies the doctype and root. You supply head and body.
Blood reserves `main` for programs, so call `main_block` to emit a main element.

Run `sh tests/dsl-consumer.sh profile` for a [page with user data](../examples/profile.blood.example).
See [elements](elements.md), [attributes](attributes.md) and [input safety](security.md).

## Set the page language

Use `html_dsl.document_with(html_dsl.Attrs.new().lang("de")) { h => h.body { _ => } }`
for a German page. Root options accept id, class, lang, dir and checked data
keys. Empty options produce the same bytes as document. The
[Arabic page](../examples/localized-document.blood.example) sets right-to-left
direction. Run `sh tests/attributes-consumer.sh localized-document`.
