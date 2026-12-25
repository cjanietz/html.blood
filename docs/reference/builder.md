# Writing to a builder

Borrow the active builder with mut. Writes append in order. A failure suppresses subsequent output. Finish a caller-owned builder exactly once.

[Guide](../rendering-contract.md) · [Tested client](../../examples/rendering.blood.example) · [Index](README.md)

## html_dsl.Builder

Opaque value. Use the public operations for this type.

`pub struct Builder`

## html_dsl.Builder.external_script

Emit a checked external script resource.

`pub fn Builder.external_script(mut h: Builder, script: ExternalScript)`

## html_dsl.Builder.finish

Consume the builder and return the completed fragment or its first error.

`pub fn Builder.finish(move h: Builder) -> Result<Html, RenderError>`

## html_dsl.Builder.i64

Write a signed decimal integer.

`pub fn Builder.i64(mut h: Builder, value: i64)`

## html_dsl.Builder.insert

Copy a completed fragment, retaining the original.

`pub fn Builder.insert(mut h: Builder, child: Html)`

## html_dsl.Builder.new

Start an empty fragment.

`pub fn Builder.new() -> Builder`

## html_dsl.Builder.text

Append literal text with escaping.

`pub fn Builder.text(mut h: Builder, value: str)`

## html_dsl.Builder.u64

Write an unsigned decimal integer.

`pub fn Builder.u64(mut h: Builder, value: u64)`

## html_dsl.Builder.with_capacity

Reserve initial space without setting a limit.

`pub fn Builder.with_capacity(capacity: u64) -> Builder`

## html_dsl.Eq_for_RenderError

Compare two values for equality.

`impl Eq for html_dsl.RenderError`
