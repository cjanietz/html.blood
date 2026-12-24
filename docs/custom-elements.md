# Autonomous custom elements

Use a trusted, fixed name and the ordinary HTML callback. For example,
the [dialog client](../examples/extensions-slots.blood.example) assigns
a title and keeps a paragraph in the default slot.

```blood
h.custom("app-dialog") { d =>
    d.span("A&B", html_dsl.Attrs.new().slot("title"))
    d.p("Body")
}
```

This emits `<app-dialog><span slot="title">A&amp;B</span><p>Body</p></app-dialog>`.
The library writes an explicit end tag even when the host is empty.
Register the component, upgrade it and attach any shadow root in the host
application. Template and slot helpers serialize ordinary markup before upgrade.

## Validation order

Recognized HTML and SVG names and the eight reserved names in the
[HTML custom element rules](https://html.spec.whatwg.org/multipage/custom-elements.html#valid-custom-element-name)
return UnsupportedElement first. Other names must fully match
`[a-z][a-z0-9]*(-[a-z0-9]+)+` or return InvalidElementName. Customized built-ins
using is are unavailable.

Next come common options. Supply `attrs` with ID, classes, title, language,
direction, slot assignment, hidden, checked data, an accessible label or
applicable typed roles and ARIA fields. Use `with_role` for roles. The normal
ordering, duplicate rules and escaping apply. Div-only extensions and typed
HTMX options are unavailable here. HTML children may include nested hosts,
templates, slots, complete fragments and inline SVG. A document cannot be
inserted and SVG children have no custom host method.

## Component fields

Define a reusable CustomFields group per host in application code. The
[checked field client](../examples/extensions-fields.blood.example) fixes
the host, names, value kinds and allowed display modes in a wrapper.
CustomOptions borrows those groups during rendering. They follow the common
attributes in group and field order. A group for another host fails with
UnsupportedAttribute. Names must fully match `[a-z][a-z0-9]*(-[a-z0-9]+)*`,
even on absent flags. Malformed names give InvalidAttributeName. HTML-owned,
event, namespace, ARIA, data and framework names are reserved. A second
present field with the same name gives DuplicateAttribute.

| Kind | Output and checks |
| --- | --- |
| Literal | Escaped string, including an explicit empty value |
| Flag | Bare name when true, omitted without reserving the name when false |
| Integer | Signed decimal |
| Tokens | Nonempty list of nonempty tokens without HTML whitespace, joined by spaces |
| Choice | Exact member of a caller-declared closed list |
| Identifier | Bare ID using the same ASCII grammar as [SVG](svg.md) |
| Resource | Checked non-navigation [URL](security.md), then escaped |

Choose hosts, schemas and allowed choices in trusted application code.
Escaping keeps literal values inside the attribute. It does not control what
client code does with those values. Avoid passing expressions, HTML or script
to later interpreters. Alpine.js, Datastar and Turbo do not have typed
directives in this API. Review any existing data attributes consumed by a
framework on the page. The library never executes or registers JavaScript.

## Run the clients

Each command uses a new workspace with empty grants and checks exact bytes.

| Command | Client |
| --- | --- |
| `sh tests/extensions-consumer.sh host` | [Empty and configured hosts](../examples/extensions-host.blood.example) |
| `sh tests/extensions-consumer.sh slots` | [Slot assignment and fallback](../examples/extensions-slots.blood.example) |
| `sh tests/extensions-consumer.sh fields` | [Seven value kinds](../examples/extensions-fields.blood.example) |
| `sh tests/extensions-consumer.sh library` | [Reusable cards with SVG](../examples/extensions-library.blood.example) |
