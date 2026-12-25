# Resource limits

Select the policy before rendering. An inclusive maximum accepts equality. Limited completion distinguishes a validation failure from an exhausted dimension.

[Guide](../limits.md) · [Tested client](../../examples/limits.blood.example) · [Index](README.md)

## html_dsl.Eq_for_LimitKind

Compare two values for equality.

`impl Eq for html_dsl.LimitKind`

## html_dsl.Eq_for_LimitedError

Compare two values for equality.

`impl Eq for html_dsl.LimitedError`

## html_dsl.Eq_for_RenderLimits

Compare two values for equality.

`impl Eq for html_dsl.RenderLimits`

## html_dsl.LimitKind

Choose one of the alternatives below.

`pub enum LimitKind`

- `OutputBytes`
- `Depth`
- `Elements`
- `Attributes`
- `AttributeBytes`
- `TextBytes`
- `FragmentBytes`
- `PathCommands`
- `FilterPrimitives`

## html_dsl.LimitedBuilder

Opaque value. Use the public operations for this type.

`pub struct LimitedBuilder`

## html_dsl.LimitedBuilder.finish

Consume the owner and check the final result.

`pub fn LimitedBuilder.finish(move owner: LimitedBuilder) -> Result<Html, LimitedError>`

## html_dsl.LimitedBuilder.new

Select budgets and optional initial capacity.

`pub fn LimitedBuilder.new(limits: RenderLimits, capacity: u64 = 0) -> LimitedBuilder`

## html_dsl.LimitedBuilder.render

Lend the active builder to another component.

`pub fn LimitedBuilder.render(mut owner: LimitedBuilder, body: (mut Builder) -> ())`

## html_dsl.LimitedError

Choose one of the alternatives below.

`pub enum LimitedError`

- `Render(RenderError)`
- `Limit(LimitKind)`

## html_dsl.RenderLimits

Supply the fields below. Defaults are shown when available.

`pub struct RenderLimits`

- `max_output_bytes: u64 = 8388608`
- `max_depth: u64 = 128`
- `max_elements: u64 = 100000`
- `max_attributes: u64 = 128`
- `max_attribute_bytes: u64 = 65536`
- `max_text_bytes: u64 = 1048576`
- `max_fragment_bytes: u64 = 4194304`
- `max_path_commands: u64 = 10000`
- `max_filter_primitives: u64 = 128`

## html_dsl.RenderLimits.web

Create an independent web policy.

`pub fn RenderLimits.web() -> RenderLimits`

## html_dsl.document_limited

Render a complete page under the given limits.

`pub fn document_limited(limits: RenderLimits, body: (mut Builder) -> ()) -> Result<Html, LimitedError>`

## html_dsl.document_with_limited

Check a document including the attributes of its automatic root.

`pub fn document_with_limited(limits: RenderLimits, attrs: Attrs, body: (mut Builder) -> ()) -> Result<Html, LimitedError>`

## html_dsl.fragment_limited

Apply the policy to content without document wrappers.

`pub fn fragment_limited(limits: RenderLimits, body: (mut Builder) -> ()) -> Result<Html, LimitedError>`
