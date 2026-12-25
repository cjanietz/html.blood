# Documents and fragments

A document adds a doctype and root. A fragment adds neither. The callback runs synchronously. Match the result before reading or transferring the completed value.

[Guide](../rendering.md) · [Tested client](../../examples/homepage.blood.example) · [Index](README.md)

## html_dsl.document

Write a full document.

`pub fn document(body: (mut Builder) -> ()) -> Result<Html, RenderError>`

## html_dsl.document_with

Set attributes on the automatic root.

`pub fn document_with(attrs: Attrs, body: (mut Builder) -> ()) -> Result<Html, RenderError>`

## html_dsl.fragment

Write content without a wrapper.

`pub fn fragment(body: (mut Builder) -> ()) -> Result<Html, RenderError>`

## html_dsl.version

Read the development package version.

`pub fn version() -> str`
