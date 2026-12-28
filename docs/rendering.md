# Render HTML with Blood

Run `sh tests/rendering-consumer.sh` to compile the [rendering example](../examples/rendering.blood.example)
in a clean client with empty grants. Blood 0.0.26 needs no extra packages.

```blood
let result = html_dsl.fragment { h =>
    h.text("Alice & Bob <3 ")
    h.u64(42)
}
assert result is .Ok(html) && html.read() == "Alice &amp; Bob &lt;3 42"
```

Both `fragment` and `document` call the body once and return
`Result<Html, RenderError>`. A document adds `<!doctype html><html>` and
`</html>` with no surrounding whitespace. A fragment adds nothing.
The document boundary leaves page structure to the caller.

Use `Builder.new()` or `Builder.with_capacity(n)` to manage a fragment
yourself. Capacity is a starting byte reservation. It does not limit the
output. Append literal strings with `text`, decimal numbers with `i64` and
`u64`, then consume the builder with `finish()`. Text escapes both quotes,
ampersands and angle brackets. Even `&amp;` is literal input, so it becomes
`&amp;amp;`. A null character produces `InvalidText`.

## Attribute order

The [typed options](attributes.md) go through a single validator. ID comes first,
then a single class value assembled from enabled contributions in order,
including repeats. Remaining attributes follow the supplied order. Repeating
a serialized name, even with different capitalization or an empty first
value, fails the render. An explicit empty string stays present. Omit unused
options and false HTML booleans. ARIA booleans serialize as quoted
`"true"` or `"false"`.

Only the div wrapper's `data-id`, `aria-label`, `hx-target` and `hx-get`
extensions are declared. Lookup ignores ASCII case and emits lowercase.
The request attribute must pass URL validation. No generic attribute
or HTMX runtime is exported.

## Structural boundary

Use the [element reference](elements.md) to choose between text shortcuts,
block methods, void elements and literal content. The complete
attribute list is validated before the opening tag. An ordinary callback
runs synchronously, and an early return still closes its element. Void
elements have no child callback and title, textarea and option take literal text.
Unsupported names and incompatible content prevent successful completion.
The library does not check the full HTML content model. Callers must
choose appropriate nesting, accessible labels and authorized destinations.
See [components and layouts](composition.md) for callback forwarding.

## Reusing fragments

The [fragment example](../examples/fragments.blood.example) borrows one
completed value twice with `h.insert(child)`. Each insertion copies the
already escaped bytes into the destination. The caller still owns the
original and can use `child.take()` to extract its string. Passing that
string to `text` escapes it again. A document passed to `insert` causes
`InvalidContext`. Attribute and title values require strings, so they
cannot take completed markup directly.

## When a helper fails

Completion returns the first validation error without exposing partial
output. If a duplicate ID comes before an unsafe link, the result is
`DuplicateAttribute`. Later writes, including closing tags, have no effect.
Sibling callbacks can still execute. Do not rely on validation to stop
application work or undo side effects. A fresh render starts independently.

## Validation order

Each field is checked in supplied order before rendering the opening tag.
Name grammar, placement, presence, URL or literal checks and duplicate
detection precede checks that depend on the complete element. Omission
does not claim a name. The first failure suppresses writes, including end
tags, while ordinary callbacks continue. [Global cases](../tests/global_tests.blood)
cover InvalidText and DuplicateAttribute. [Attribute cases](../tests/attribute_tests.blood)
cover InvalidAttributeName and UnsupportedAttribute. See [URL tests](../tests/url_tests.blood)
for UnsafeUrl and [element cases](../tests/element_tests.blood) for InvalidContext,
InvalidElementName and UnsupportedElement. The private byte conversion test
in [builder](../builder.blood) covers InvalidEncoding.

[External scripts](elements.md#external-scripts) require an explicit call.
The renderer writes a validated opening tag and an immediate closing tag.
It never fetches a source, inserts a runtime automatically or accepts inline code.
