# ARIA values

Each non-deprecated [WAI-ARIA 1.2](https://www.w3.org/TR/wai-aria-1.2/)
property or state has a matching snake-case helper. For example, call
`html_dsl.Attrs.new().aria_controls(["menu"]).aria_expanded(false)`.
[aria-description](https://www.w3.org/TR/wai-aria-1.3/#aria-description)
is the one 1.3 addition. See [coverage](attribute-coverage.md) for
individual domains and [the client](../tests/attribute-forms.blood.example)
for every keyword. The old label and button expansion calls stay available.
Use a single spelling per tag to avoid DuplicateAttribute.

- Literal names, descriptions, shortcuts, placeholders, role descriptions
  and value text are escaped. Choose meaningful names and shortcuts in the app.
- Use one ID for details, activedescendant and errormessage. Supply a
  nonempty list for controls, describedby, flowto, labelledby and owns.
  Each entry is one ID without ASCII whitespace or nulls. Targets can be
  rendered elsewhere. The renderer preserves list order.
- Omit a call for absent state. False writes a quoted false. Expanded,
  hidden and selected have separate methods ending in `_undefined()`.
  Checked and pressed accept True, False, Mixed and Undefined where
  appropriate. Relevant takes a list such as `[.Additions, .Text]`.
- Level, position, indices and column span start at one. A zero row span
  means the remainder of its group. Counts accept zero and -1 for unknown.
  A set size is positive or -1. Range values are finite f64 numbers.
  Inconsistent explicit bounds or a value outside them return InvalidContext.

Try `sh tests/attributes-consumer.sh accessible-form` for two descriptions
on one field and `sh tests/attributes-consumer.sh disclosure-button` for
a collapsed state. The application handles focus and toggles visibility.
