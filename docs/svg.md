# Inline SVG

Start with `h.svg { s => ... }` or pass options and a reusable function
as `h.svg(.{}, icon)`. The callback takes `mut s: html_dsl.SvgBuilder`.
Nested `s.svg` and `s.g` use the same callback type. Use `use_element`,
`switch_group` and `link` for use, switch and a.

## Blood 0.0.20 scope experiment

An isolated client with empty grants compiled default options, a named
component and nested trailing callbacks. A private struct field alone allows
reads, so a private variant also seals the transferred Builder. Destructuring
that variant fails with privacy_violation, writing the guard with sealed_field_write,
calling finish with trait_impl and calling div with dot_call. A unique guard
per callback detected a same-depth swap even between different roots. Both
renders failed with InvalidContext. Replacing an active HTML writer also
failed, including when attempting to finish the displaced value.

Reproduce the public controls with `sh tests/svg-consumer.sh` and
`sh tests/svg-rejections.sh`. See [coverage](svg-coverage.md) for wire order.
## Writing a graphic

Use a typed options record for each method. For example, the following
fragment draws a circle with a one-pixel outline.

```blood
let icon = html_dsl.fragment { h =>
    h.svg(.{ view_box: .Some([0.0, 0.0, 24.0, 24.0]), access: .Decorative }) { s =>
        s.circle(.{ cx: .Some(.Number(12.0)), cy: .Some(.Number(12.0)),
                    r: .Number(10.0), attrs: [.Fill(.None), .Stroke(.CurrentColor),
                    .StrokeWidth(.Px(1.0))] })
    }
}
```

All elements have explicit end tags. Omit an optional value with `.None`
to preserve inheritance and browser defaults. Set `.Some(0.0)` for explicit
zero. IDs precede combined classes, then other shared attributes in caller
order, accessibility fields and element fields in catalog order. Text runs
are allowed in text, tspan and textPath. Title, desc and metadata accept
escaped literal text only. Keep the writer inside its synchronous callback.

Lengths accept finite unitless numbers, percentages, px, em, rem, cm, mm,
inches, pt and pc. View box dimensions must be positive. Sizes and radii
can be zero. Polylines need two pairs and polygons need three. Translate
and scale take one or two numbers, rotate takes degrees with an optional
center pair, and matrices require six numbers. Transform order is significant.
See [path grammar](svg-paths.md) and [filter rules](svg-filters.md).

## Resources and accessibility

Use bare IDs matching `[A-Za-z_][A-Za-z0-9_-]*`. The library constructs
`#id` and `url(#id)`. A page's base URL can affect resolution. The caller
must coordinate unique prefixes, existing targets, compatible types and
acyclic links, including when inserting completed fragments more than once.
Reuse a component with a new prefix for every instance that declares IDs.

Decorative roots set aria-hidden and disable focus. They cannot contain
links. Use an informative label or labelled-by list for a meaningful image.
Described images also require a nonempty list of description IDs. Associate
those IDs with actual text and provide a textual alternative for a chart.
Name the button itself when its only child is a decorative icon.

Run `sh tests/svg-consumer.sh NAME` with any name below. Each client checks
the entire serialized fragment.

| NAME | Example |
| --- | --- |
| icon | [Decorative path and stroke options](../examples/svg-icon.blood.example) |
| icon-library | [Two prefixed symbols with gradients](../examples/svg-icon-library.blood.example) |
| progress | [Percentage geometry](../examples/svg-progress.blood.example) |
| resources | [Pattern, clipping, mask and marker](../examples/svg-resources.blood.example) |
| accessible | [Named button and informative diagram](../examples/svg-accessible.blood.example) |
| chart | [Described filtered chart with HTML alternative](../examples/svg-chart.blood.example) |
| forms | [All checked SVG calls](../tests/svg-forms.blood.example) |

## Parser evidence

The [pinned HTML parsing rules](../tools/README.md#inline-svg-reference) adjust
foreign names and attributes. An optional `node tools/svg-namespaces.mjs`
check with parse5 8.0.1 on the Node resolution path parsed the exact client
expectations. All 53 names were in the SVG namespace, including nested svg,
title, desc, textPath, gradients and filter primitives. The following p was
in HTML. Both parse5 8.0.1 and html5lib 1.1 returned lowercase fedropshadow
where the pinned adjustment table specifies feDropShadow. The writer emits
the specified mixed case. The optional check reports that discrepancy.
These checks establish serialization and parser behavior only. Test rendering,
accessibility and filtering in each target browser.
