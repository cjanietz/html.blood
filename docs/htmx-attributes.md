# HTMX selectors and navigation

Use hx_target with This, Id, Class, Css, Closest, Find, Next or Previous.
An ID or class starts with an ASCII letter or underscore, then letters,
digits, underscores or hyphens. The target need not be in the fragment.
Use hx_select with a CSS string, and hx_include with an ordered list of
selectors. A structured list member cannot supply a comma. Keep CSS and
traversal expressions application-controlled. Quoting protects the HTML,
while the browser determines whether the CSS is valid and what it matches.

See the [page link](../examples/htmx-pagination.blood.example) with its
native destination and [load more](../examples/htmx-load-more.blood.example).

## Navigation

Boost links or forms with hx_boost. False explicitly overrides inheritance.
Supply Enabled, Disabled or Url to hx_push_url or hx_replace_url. Choose
one, and reserve true and false for flags. Every history destination needs
an ordinary full-page GET and a full response on history restoration.
Use hx_history(false) to keep sensitive views out of snapshots. Select
a history region with hx_history_elt and include it on every page.

Use hx_disable and hx_preserve only when active. Preservation requires a
nonempty local ID, including an input's own ID. Keep the corresponding ID
in the response. The renderer cannot check another document. Use All or
Names with hx_inherit or hx_disinherit for inheritable instructions.
Run `sh tests/htmx-consumer.sh navigation`.
