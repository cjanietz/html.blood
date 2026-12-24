# Rendering contract for M2

M1 records operations in a byte buffer. The trace is test data and must
never be served as HTML. For example, E19 deliberately preserves the
literal angle brackets in `T(<b>)`. These tests check routing and
ownership only. The following rules guide the production implementation.

## Completion and ownership

An entry point owns one builder per call. Elements and ordinary components
borrow it and invoke children synchronously. Finish consumes the builder
and returns either a privately constructed completed value or a rendering
error. The prototype's trace shortcut is only an assertion helper.
A read borrows the completed string. Insertion borrows the child and
appends its contents to the parent buffer without reclassifying it as
text. Each insertion writes bytes. Extraction consumes the completed
value. E19 and E20 reject private construction and use after transfer.
E21 performs two insertions and then extracts the original without an
explicit fragment clone. No allocation counts have been measured.

## Errors

Use checked completion for validation. Keep the first error and suppress
further writes, including closing operations. Sibling code can still run,
so components must not rely on early cancellation of side effects.
Partial output remains private. Never silently omit a rejected URL or
return an empty successful document on failure.

E18 separately proves that a fallible callback can forward an application
error. Use a fallible outer boundary for such callbacks. Propagating the
application error exits before completion and discards that render.
If the application handles the error and continues, completion still
reports any retained validation error. A new render has independent
state. The ordinary prototype element closures are infallible.

## Production work still required

| Input | M2 policy |
| --- | --- |
| Plain text | Escape HTML-sensitive characters at the write site, including text that resembles markup. |
| Quoted attribute | Always quote the value and escape quotes, ampersands and angle brackets for that context. |
| Element and attribute names | Use declared names. Check dynamic names and duplicates before writing. Reject unsupported names and event handlers. |
| URL-bearing attribute | Apply a documented scheme and normalization policy before attribute escaping. Reject prohibited destinations even through extensions. |
| Completed markup | Insert only in an ordinary child-content context. Keep it out of attribute values and restricted text contexts. |
| Script, style and embedded HTML | Refuse ordinary content in executable or nested document contexts. No unchecked raw constructor is offered by the prototype. Any future trusted entry point requires explicit caller intent. |

The prototype's local-path check distinguishes fixture inputs only. M2
still needs tests for controls, encodings, mixed case, separators, Unicode,
URL policy, invalid names and context-appropriate escaping. The compiler
probes provide no sanitization guarantee.

## Extension routing

E23 accepts exactly `data-id`, `aria-label`, `hx-target` and `hx-get`.
The last uses the same restricted URL path as ordinary links. Unknown
names including `onclick` fail. Keep the extension path subject to the
same name, context and value policies as built-in attributes. Adding
new names requires an explicit policy for their values.
