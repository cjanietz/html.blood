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
| html | `html_dsl.document` adds the doctype and root. Use `document_with(attrs, body)` for root attributes. Use `fragment` to omit both. |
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

Use `ol_with` for signed start, reversed and numbering. The numbering
choices Decimal, LowerAlpha, UpperAlpha, LowerRoman and UpperRoman emit
1, a, A, i and I. Items accept a signed value in `li_with` and
`li_text_with`. Either record accepts shared attrs.

```blood
h.ol_with(.{ start: .Some(-2), reversed: true, numbering: .Some(.UpperRoman) }) { h =>
    h.li_text_with("End", .{ value: .Some(0) })
}
```

This yields `<ol start="-2" reversed type="I"><li value="0">End</li></ol>`.
See [link and image options](attributes.md#links-and-images) for navigation,
resource hints and dimensions.

## Controls

| HTML | Builder calls |
| --- | --- |
| form | `form { h => ... }` omits all defaults. A [form record](forms.md) can supply Get, Post or Dialog, an action and submission options. |
| label | `label("contact", "Email")` sets for to the input ID. Optional attributes come last. |
| input | `input("contact", .Email)` takes an ID, one of [22 input types](input-types.md) and an optional record. It takes no children. |
| button | `button("Join")` accepts an optional second record for states, type, [submission overrides](forms.md#submission-controls) or [interactions](forms.md#declarative-interactions). |

Form, input and button records accept `attrs` for common options. Supply an
input ID only once. Use a separate name for the submitted field. HTML
disabled is bare when true and omitted when false. Button expanded uses
`.Some(false)` for `aria-expanded="false"` and `.None` to omit the state.
Set `kind: .Some(.Button)` for an ordinary button, or use Submit or Reset.
Use `button_block(options) { b => ... }` for mixed content such as
[an inline SVG icon](../examples/svg-accessible.blood.example). It takes the
same options and validation as the text shortcut. Keep interactive children
out of the button and supply an accessible name when there is no visible text.

For a separate child vocabulary, see [inline SVG](svg.md). For application
hosts with ordinary HTML children, see [autonomous custom elements](custom-elements.md).
Omission leaves the browser default intact.
Run `sh tests/dsl-consumer.sh registration` to check both states of the
[registration form](../examples/registration.blood.example).

## Additional elements

See the [complete inventory](element-coverage.md) for all call forms,
required fields and excluded elements. Blood 0.0.20 accepts the literal
method names `var`, `data`, `time`, `select` and `output`, and the
track field `default`. The existing `main_block` spelling stays unchanged.

### Grouping

The [glossary](../examples/glossary.blood.example) combines a description
list and a captioned quotation. Use `dt`, `dd` and `figcaption` with
text or append `_block` for children. Use a final callback for address,
blockquote, dl, figure, hgroup, menu and search. Blockquote accepts a
Quotation record with optional attrs and cite.

### Text and edits

See [typography](../examples/typography.blood.example) for ruby, rp, rt,
wbr, mark and kbd. Use `bdo(.Rtl, "ABC")` or `.Ltr`, and
`data("machine value", "label")`. Their block variants take the direction
or machine value first, then optional Attrs and a callback.

Use `q("label", .{ cite: .Some("/sources") })` for quoted text.
The cite element names a work. The cite attribute references a URL.
The optional Edit record on ins and del has attrs, cite and datetime.
Time accepts attrs and datetime. Supply dates as `.Some("2024-02-29")`.
Only Gregorian dates in YYYY-MM-DD format, years 0001 through 9999,
are supported. An invalid date returns InvalidText. When omitting datetime
on time, supply valid machine-readable time text yourself.

See [tables](tables.md) for headers, abbreviations, scope, spans and section order.

### Disclosure and templates

The [disclosure client](../examples/disclosure.blood.example) uses a named
details group, summary_block and a template with a named slot. Pass
`.{ open: true }` to details or dialog to emit open. False omits it.
A supplied details group name must be nonempty. Use summary for plain text.
Template and slot accept ordinary checked children and borrowed fragments.
A document child fails with InvalidContext. Raw strings and shadow-root
options are unavailable. These helpers emit markup only.

See [media](media.md) for audio, video, source, track and canvas.

### Selection and measurements

Run `sh tests/elements-consumer.sh preferences` for the
[selection example](../examples/preferences.blood.example).
Fieldset, select, optgroup and option accept disabled. Select also has
optional name, multiple, required, size, form and autocomplete. Optgroup
requires a nonempty label. Option takes literal text and an optional Choice
with value, label, selected and disabled. An empty value emits `value=""`.
Omit value to derive it from the option text. Use legend
and output with text or their block variants with children. Datalist takes
a callback. Application binding and validation remain the caller's job.

Textarea takes a literal string followed by optional Attrs. The serialized
bytes retain initial line feeds, although an HTML parser discards the first
line feed immediately after the opening textarea tag. Supply another
initial line feed if the value in the browser must begin with one.

Use `progress()` for an indeterminate value or
`progress(.{ value: .Some(3), max: .Some(4) }, "75%")`. Progress takes
unsigned 64-bit integers. The maximum defaults to 1 and must be positive.
Meter requires a signed 64-bit value and accepts optional signed min and
max, which default to 0 and 1. This API requires min below max. Both
helpers accept optional escaped fallback text and include endpoints.
Invalid bounds or out-of-range values return InvalidContext. No fractional
measurements are available in this version.

Use the [form options](forms.md) for selections, named textareas and
associated outputs. Meter also accepts signed low, high and optimum within
the effective bounds. Low cannot exceed high.

## External scripts

Use a paired element without children. The source-only call is the single
exception to the earlier exclusion of script. The [client fixture](../tests/element-forms.blood.example)
checks this exact call.

```blood
h.external_script(.{ src: "/assets/htmx.js", deferred: true })
```

Optional fields are integrity, crossorigin (Anonymous or UseCredentials),
nonce, deferred and asynchronous, emitted in that order. The flags produce
bare defer and async when true. The browser gives async precedence when both
are present. See [asset trust](security.md#external-scripts).
