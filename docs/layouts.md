# Composing a page

Run `sh tests/components-consumer.sh nested-layout` for the
[layout client](../examples/nested-layout.blood.example).
The outer call to `html_dsl.document` adds the doctype and root once.
The application's base function writes the head and body. It accepts a
Page record for metadata and an optional navigation and footer pair.
The sign-in page turns both off. A dashboard adds its own aside and main
inside that body.

Use title, meta and resource link calls for head values. A title containing
an ampersand and a description containing angle brackets are escaped in
their own contexts. An unsafe stylesheet fails completion for the whole page.

A panel owns only its inner content. Pass the same named function to
`h.main_block(.new(), account)` or `html_dsl.fragment(account)`.
The explicit empty options disambiguate a named function argument.
The fragment has no layout or document wrapper.

For localized output call `html_dsl.document_with` with
`html_dsl.Attrs.new().lang("en").dir(.Ltr)`. This call owns the same
single root. The layout client compares empty options with the original
document byte for byte and checks duplicate language rejection.
