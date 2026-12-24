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
