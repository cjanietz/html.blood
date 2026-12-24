# Choosing a swap

Use hx_swap with InnerHtml to change children, OuterHtml to replace the
target, TextContent to display plain response text, BeforeBegin or AfterEnd
for siblings, AfterBegin or BeforeEnd for children, Delete to remove the
target, or None to skip the main update. Omit the option for runtime defaults.
Try `sh tests/htmx-consumer.sh pagination` and `sh tests/htmx-consumer.sh load-more`.

For modifiers use hx_swap_with instead. Its record takes mode, unsigned
swap_ms and settle_ms, transition, scroll, show, focus_scroll and ignore_title.
Optional booleans preserve false. A position takes Top or Bottom and an
optional selector with no spaces, commas or colons. See the [complete call](../tests/htmx-attributes.blood.example).

## Secondary regions

Run `sh tests/htmx-consumer.sh oob` for the [table and counter example](../examples/htmx-oob.blood.example).
Use hx_swap_oob on an identified element, or hx_swap_oob_with for a strategy
and optional explicit selector. Non-outer swaps insert the wrapper's children.
For hx_select_oob pass ordered IDs with optional modes. Keep notifications
and counters as siblings of the main result. The pinned runtime extracts
nested out-of-band updates by default, which can remove children you intended
to keep. A template protects standalone table rows from HTML parser repair.
