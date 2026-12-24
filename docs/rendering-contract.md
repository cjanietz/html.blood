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

## Production rules

| Input | M2 policy |
| --- | --- |
| Plain text | Escape HTML-sensitive characters at the write site, including text that resembles markup. |
| Quoted attribute | Always quote the value and escape quotes, ampersands and angle brackets for that context. |
| Element and attribute names | Use declared names. Check dynamic names and duplicates before writing. Reject unsupported names and event handlers. |
| URL-bearing attribute | Apply a documented scheme and normalization policy before attribute escaping. Reject prohibited destinations even through extensions. |
| Completed markup | Insert only in an ordinary child-content context. Keep it out of attribute values and restricted text contexts. |
| Script, style and embedded HTML | Refuse ordinary content in executable or nested document contexts. No unchecked raw constructor is offered by the prototype. Any future trusted entry point requires explicit caller intent. |

The prototype's local-path check distinguishes fixture inputs only. The production
[URL tests](../tests/url_tests.blood) and [escaping tests](../tests/builder_tests.blood)
check actual bytes and errors independently of the prototype.

## Extension routing

E23 accepts exactly `data-id`, `aria-label`, `hx-target` and `hx-get`.
In production, `hx-get` uses the non-navigation URL policy. Only anchors
accept mailto and tel. Unknown
names including `onclick` fail. Keep the extension path subject to the
same name, context and value policies as built-in attributes. Adding
new names requires an explicit policy for their values.

## M2 ownership checks

A successful `Builder.finish()` returns `Html` inside a result. Read the
borrowed string with `read()`, inspect its byte length with `len()` or check
`is_empty()`. Use `take()` once to transfer ownership. Run
`sh tests/rendering-consumer.sh` to check these boundaries from a separate
package. The client must fail to construct private HTML or reuse either
consumed value. An active callback cannot finish the borrowed builder by replacing it with
a fresh one. Both completion attempts fail with `InvalidContext`.

## Production failure precedence

The [checked failure example](../examples/errors.blood.example) matches
a typed error after attempting to insert a document. The later invalid
text cannot replace that error. A new fragment starts empty. Validation
suppresses writes, including closing tags, while subsequent callback code
can still run. Keep side effects independent of rendering success.

A fallible application can own a builder and pass it to a component.
Propagate failure before finish to discard the render and retain the
application error. If the application handles the failure and continues,
finish still returns any earlier validation error. See the
[application error tests](../tests/error_tests.blood).
