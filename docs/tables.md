# Tables

Run `sh tests/elements-consumer.sh table` to check the [1,000-row example](../examples/table.blood.example).
The builder preserves your sections and rows in order. It never inserts
a tbody. Callers own table geometry, header associations and nesting.

Use `caption`, `th` and `td` for text or their `_block` methods for children.
HeaderCell accepts scope as `.Some(.Row)`, `.Some(.Col)`, `.Some(.RowGroup)`
or `.Some(.ColGroup)`. Both HeaderCell and Cell accept attrs and optional
colspan (1 to 1000) and rowspan (0 to 65534). Zero rowspan extends the cell
through the rest of the row group. Omission emits no attribute.

Use `colgroup { h => h.col(.{ span: .Some(2) }) }` to supply explicit
columns or `colgroup_span(2)` for a group without children. Column and
group spans range from 1 to 1000. Invalid numbers return InvalidContext
without clamping. See the [boundary cases](../tests/table_tests.blood).

Both text and callback forms accept `headers: .Some(["region", "year"])`
after the spans. The list must be nonempty and each ID must be nonempty
with no ASCII whitespace or nulls. The writer preserves order and escapes
the joined string once. Ensure the referenced headers exist in the table.
Only HeaderCell accepts `abbr: .Some("Q1")`, emitted after headers.
