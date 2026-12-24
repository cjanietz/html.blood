# Opt-in rendering limits

Existing builders, fragments and documents stay unlimited. Capacity reserves
space. It does not impose a quota. To bound a response, select a policy at
the start of the render. No extra capabilities are required.

```blood
let web = html_dsl.RenderLimits.web()
let result = html_dsl.fragment_limited(web) { h => h.p("A&B") }
assert result is .Ok(v) && v.read() == "<p>A&amp;B</p>"
```

Use `document_limited(web, body)` for a page or
`document_with_limited(web, attrs, body)` for root attributes. For separate
steps create `html_dsl.LimitedBuilder.new(web)`, call `owner.render(component)`
as often as needed and consume `owner.finish()` once. Existing components
borrow the same Builder type. See the [compiling client](../examples/limits.blood.example)
for the owner, a custom host containing SVG and a four-byte override.
Run `sh tests/limits-consumer.sh` and `sh tests/limits-rejections.sh`.

## Web preset

Omitted fields use the values below. Each bound is inclusive and zero allows
zero. MiB and KiB use powers of 1024.

| Field | Default | Charged amount |
| --- | ---: | --- |
| max_output_bytes | 8 MiB | UTF-8 bytes after escaping, including wrappers and closes |
| max_depth | 128 | Element plus open ancestors, including void leaves |
| max_elements | 100000 | All openings including the automatic html root |
| max_attributes | 128 | Present names per element across all groups |
| max_attribute_bytes | 64 KiB | One escaped value without surrounding quotes |
| max_text_bytes | 1 MiB | One literal content input before escaping |
| max_fragment_bytes | 4 MiB | Each inserted completed fragment |
| max_path_commands | 10000 | Canonical SVG commands across the render |
| max_filter_primitives | 128 | Direct filter primitives across the render |

A fragment adds no wrapper or level. Enabled classes count as one attribute
with spaces charged between tokens. Absent flags count zero and present
flags have zero value bytes. Implicit path repetitions and close commands
count. Channels, light sources and merge nodes count as elements only.
Every insertion charges the child bytes once and all its cumulative work
again. It also checks relative depth and per-item peaks, even through
nested unlimited fragments. A document cannot be inserted.

## Failure and ordering

Limited calls return a checked result with LimitedError. Match
`.Render(reason)` for an existing RenderError or `.Limit(kind)` for
OutputBytes, Depth, Elements, Attributes, AttributeBytes, TextBytes,
FragmentBytes, PathCommands or FilterPrimitives. No partial HTML escapes.
The first detected failure suppresses all later writes. Sibling callbacks
can still run. Propagating an application error discards the render.
Handling it locally preserves the retained failure.

| Competing checks | Order |
| --- | --- |
| Literal text | Input size, then the first null or output overflow in byte order |
| Open tag | Earlier option errors where already detected, name count, validation, depth, elements, serialization |
| Quoted content | Value length before output allowance at each escaped unit |
| Insertion | Document identity, fragment length, attribute count and bytes, text peak, elements, commands, primitives, depth, output |

Use a fresh render for an error view and a fixed fallback if that also
fails. Decide before sending HTTP headers. Limits bound renderer operations.
They cannot stop caller loops, constrain existing inputs, all temporary
allocations or arbitrary callback recursion, or predict browser painting
cost. Keep request, input-list, graphics and service budgets separately.

## Choosing a route policy

The preset accommodates the benchmark's 1,000 table rows, 10,000 list
items, 100 levels and mixed HTMX and SVG page. The stress fixture fits two
4 MiB fragments exactly, rejects one more output byte and separately rejects
a fragment one byte over 4 MiB. Keep these starting values for general pages.
Lower individual fields on smaller routes, especially for repeated or
expensive graphics. A preset is not a service-level memory guarantee.
