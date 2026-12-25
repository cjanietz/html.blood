# Completed HTML

A completed value can be borrowed repeatedly. Taking its bytes consumes it. Only a fragment can be inserted as a child.

[Guide](../composition.md) · [Tested client](../../examples/fragments.blood.example) · [Index](README.md)

## html_dsl.Html

Opaque value. Use the public operations for this type.

`pub struct Html`

## html_dsl.Html.is_empty

Check for zero serialized bytes.

`pub fn Html.is_empty(v: Html) -> bool`

## html_dsl.Html.len

Count serialized UTF-8 bytes.

`pub fn Html.len(v: Html) -> u64`

## html_dsl.Html.read

Borrow the serialized string.

`pub fn Html.read(v: Html) -> view str`

## html_dsl.Html.take

Transfer ownership of the serialized string.

`pub fn Html.take(move v: Html) -> str`
