# Custom hosts

Use an autonomous host with a checked field set. Mismatched host fields and duplicate names reject completion. Registration belongs to the browser application.

[Guide](../custom-elements.md) · [Tested client](../../examples/extensions-fields.blood.example) · [Index](README.md)

## html_dsl.Builder.custom

Open a checked custom host.

`pub fn Builder.custom(mut h: Builder, name: str, opts: CustomOptions = CustomOptions {}, body: (mut Builder) -> ())`

## html_dsl.CustomField

Supply the fields below. Defaults are shown when available.

`pub struct CustomField`

- `name: str`
- `value: CustomValue`

## html_dsl.CustomFields

Supply the fields below. Defaults are shown when available.

`pub struct CustomFields`

- `host: str`
- `fields: Vec<CustomField>`

## html_dsl.CustomOptions

Supply the fields below. Defaults are shown when available.

`pub struct CustomOptions`

- `attrs: Attrs = Attrs {}`
- `groups: Vec<CustomFields> = []`

## html_dsl.CustomValue

Choose one of the alternatives below.

`pub enum CustomValue`

- `Literal(str)`
- `Flag(bool)`
- `Integer(i64)`
- `Tokens(Vec<str>)`
- `Choice { value: str, allowed: Vec<str> }`
- `Identifier(str)`
- `Resource(str)`
