# Rendering errors

An error replaces the entire result. Check the first rejection and start a fresh render to recover. No partial HTML is available.

[Guide](../rendering-contract.md) · [Tested client](../../examples/errors.blood.example) · [Index](README.md)

## html_dsl.RenderError

Choose one of the alternatives below.

`pub enum RenderError`

- `InvalidElementName`
- `UnsupportedElement`
- `InvalidAttributeName`
- `UnsupportedAttribute`
- `DuplicateAttribute`
- `UnsafeUrl`
- `InvalidContext`
- `InvalidText`
- `InvalidEncoding`
