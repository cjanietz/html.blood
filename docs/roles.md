# Typed roles

Use `html_dsl.Attrs.new().with_role(.Status)` for a status region. The
[role enum](../roles.blood) has 81 concrete choices. Variant spellings
capitalize the first letter of the serialized token, for example
`.Listbox`, `.Menuitemcheckbox` and `.Radiogroup`. Abstract roles and
the deprecated directory role are excluded. [Coverage](attribute-coverage.md)
lists each spelling with its client case.

Legacy `role("note")` remains available, including fallback lists. Either
spelling contributes the same name, so combining them fails. A new typed
role or ARIA helper activates local checks. Legacy-only calls keep their
previous output. When applicable, the first recognized fallback token or
unambiguous native role determines which properties are valid. Unknown
roles and context-dependent semantics can require application review.

Run `python3 tools/roles.py --write` after a reviewed vocabulary refresh.
The normal check compares the generated file without writing it.
