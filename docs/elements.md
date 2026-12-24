# Element reference

In a document or fragment, call methods on the supplied builder. Containers
take optional attributes before the last callback. The inferred `h` can
be reused at each level. A text shortcut takes the string first. Use
`_block` for mixed content and omit the callback on void elements.

```blood
h.div(html_dsl.Attrs.new()) { h =>
    h.p("one")
    h.p_block { h => h.text("two"); h.br() }
}
```

This emits `<div><p>one</p><p>two<br></p></div>`. The
[public control](../tests/dsl-control.blood.example) checks the example. There
are no public raw writers or manual start and end tags.

## Pages and sections

| HTML | Builder calls |
| --- | --- |
| html | `html_dsl.document` adds the doctype and root. Use `fragment` to omit both. |
| head, body | `head`, `body` with optional attributes and a trailing callback |
| title | `title(text)` accepts literal text only |
| meta | `meta_charset("utf-8")` or `meta(.{ name: "description", content: "Demo" })` |
| link | `link_resource(.{ rel: "stylesheet", href: "/site.css" })` requires both fields and a resource URL |
| div, header, footer, nav, section, article, aside | Same name, optional attributes and a callback |
| main | `main_block` with the same container arguments. Blood reserves `main`. |
| h1 through h6 | `h1("Title")` through `h6("Title")` or `h1_block` through `h6_block` |

See [homepage](../examples/homepage.blood.example) and [profile](../examples/profile.blood.example).
Metadata and resource links are void. Charset accepts UTF-8 ignoring ASCII case.
See [attributes](attributes.md) for shared options and [security](security.md) for URL rules.

## Text, lists and media

| HTML | Builder calls |
| --- | --- |
| p, span, strong, em, small, code, pre, b, i | Each accepts text then optional attributes, or use its `_block` variant with attributes and children. |
| br, hr | `br()`, `hr()` accept optional attributes and no children. |
| ul, ol, li | Same name and container arguments. `li_text("One")` also accepts optional attributes after text. |
| a | `link(.{ href: "/news" }, "News")` or `link_block(.{ href: "/news" })` with children |
| img | `image(.{ src: "/logo.png", alt: "Logo" })` requires both fields and takes no children. Use empty alt for a decorative image. |

Run [navigation](../examples/navigation.blood.example) with
`sh tests/dsl-consumer.sh navigation` and [article](../examples/article.blood.example)
with `sh tests/dsl-consumer.sh article`. Whitespace in pre and code is
preserved in the serialized bytes. No helper inserts indentation.

## Controls

| HTML | Builder calls |
| --- | --- |
| form | `form { h => ... }` or supply a record first with optional `method: .Some(.Get)` or `.Some(.Post)` and `action: .Some("/join")`. |
| label | `label("contact", "Email")` sets for to the input ID. Optional attributes come last. |
| input | `input("contact", .Email)` takes an ID and `.Text`, `.Email`, `.Password`, `.Hidden` or `.Submit`. The last optional record takes name and value as optional strings and disabled as a boolean. No children. |
| button | `button("Join")` accepts an optional second record with disabled and expanded. |

Form, input and button records accept `attrs` for common options. Supply an
input ID only once. Use a separate name for the submitted field. HTML
disabled is bare when true and omitted when false. Button expanded uses
`.Some(false)` for `aria-expanded="false"` and `.None` to omit the state.
Run `sh tests/dsl-consumer.sh registration` to check both states of the
[registration form](../examples/registration.blood.example).
