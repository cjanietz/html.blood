# Attributes

Use `.class("card")` or `.id("profile")` for one option. Start a chain
with its type, such as `html_dsl.Attrs.class("row").class_if(selected, "active")`.
A leading dot alone loses type inference in a chain on Blood 0.0.20.

Start empty with `html_dsl.Attrs.new()`. Chain `with_id`, `add_class`,
`class_if`, `title`, `lang`, `hidden`, `role` and `aria_label`. Each step
consumes the configuration. Pass the finished options to multiple calls
by borrowing. Avoid repeating a document ID across elements.

The renderer writes ID first and a single class attribute next. Enabled
classes retain their order and repetitions. Remaining options keep call
order. Empty strings stay present. False hidden is omitted. Repeated
attribute names on one tag produce `DuplicateAttribute`, even with an
empty first ID or a second label using different case.

Only div accepts `extension(name, value)`. It recognizes `data-id`,
`aria-label`, `hx-get` and `hx-target` regardless of ASCII case. Names
serialize in lowercase. The request URL is checked before quoting.
The package emits attributes only. Your application supplies any runtime.

Run [dashboard](../examples/dashboard.blood.example) with
`sh tests/dsl-consumer.sh dashboard` and [fragment](../examples/fragment.blood.example)
with `sh tests/dsl-consumer.sh fragment`.

## Links and images

`Link` requires href. `Image` requires src and alt. Both records accept an
optional `attrs` field, for example `h.link(.{ href: "/news", attrs: .class("item") }, "News")`.
Common options come before the element fields. A resource link takes rel
and href. Only anchor destinations accept mailto and tel. Image and
resource URLs follow the [non-navigation policy](security.md). A missing
required field fails compilation. An unsafe URL fails the entire render.

For either anchor form, options follow href in this order.

- `target` takes Current, Blank, Parent or Top for _self, _blank, _parent or _top.
- `rel: .Some(["noopener", "noreferrer"])` joins tokens with a single space.
  Supply a nonempty collection of nonempty tokens without ASCII whitespace or nulls.
- `download: .Some(.Bare)` writes download. Use `.Some(.File("A&B"))` for
  `download="A&amp;B"`. An empty filename still emits quotes.
- `hreflang` takes a literal language tag. `referrerpolicy` takes one of
  the eight [ReferrerPolicy choices](../media.blood).

Resource options follow rel and href in the order media, type, crossorigin,
integrity and referrerpolicy. CrossOrigin takes Anonymous or UseCredentials.
The resource relation stays a string. Image options follow src and alt in
the order width, height, loading, decoding and fetchpriority. Dimensions
are unsigned and include zero. Choose Eager or Lazy for loading, Sync,
Async or Auto for decoding and High, Low or Auto for priority.

See [playback](media.md), [lists and buttons](elements.md), [cells](tables.md)
and [accessibility](accessibility.md). Each optional field defaults to omission.

## Global options

[Global example](../examples/global-attributes.blood.example) runs with
`sh tests/attributes-consumer.sh global-attributes`. The [coverage table](attribute-coverage.md)
maps each option to its exact-output [client case](../tests/attribute-forms.blood.example).

- Use `dir(.Auto)`, `.Ltr` or `.Rtl`. The mandatory bdo direction remains
  ltr or rtl. A second direction on bdo is a duplicate.
- `tabindex(-1)` preserves the sign. Use zero for ordinary keyboard order.
  `inert(true)` and `autofocus(true)` emit bare names. False omits them.
  `hidden_until_found()` supplies the searchable hidden state.
- `draggable`, `spellcheck` and `translate` preserve both booleans. Translate
  writes yes or no. `contenteditable` takes True, False or PlaintextOnly.
- Choose keyword variants for `inputmode`, `enterkeyhint`, `autocapitalize`
  and `popover`. See [the declarations](../globals.blood) for spellings.
- `slot` takes text. `accesskey(["a", "é"])` requires distinct single
  Unicode scalars and excludes ASCII whitespace and nulls.

## Application data

Use `html_dsl.Attrs.new().data("product-id", "42")` for data-product-id.
Supply the suffix only, starting with a lowercase ASCII letter, then lowercase
letters or digits with single, internal hyphen separators. The hx- prefix
is reserved. Duplicate names across data and extension calls fail. Run
`sh tests/attributes-consumer.sh data-attributes` for the [example](../examples/data-attributes.blood.example).
See [composition](composition.md) for conditional groups and optional text.
