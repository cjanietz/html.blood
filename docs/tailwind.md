# Styling HTML with Tailwind utilities

Add the root `html_dsl` package and the `tailwind/` companion, named `tw`, to
your Blood workspace. The application declares both dependency edges with
empty capability grants.

**Illustration**

```blood
Package {
    name: "app"
    caps: []
    deps: [Dep { name: "html_dsl", caps: [] }, Dep { name: "tw", caps: [] }]
}
```

A style is a chain of typed calls starting at `tw.s()`. Use `attrs()` for a new
attribute list or `apply(existing)` to add classes to existing attributes.

**Illustration**

```blood
let panel = tw.s().flex().gap(.S4).p(.S4)
    .md { move t => t.p(.S6).hover { move t => t.bg(.Sky, ._100) } }
    .when(open) { move t => t.ring(._2) }
h.article(panel.apply(html_dsl.Attrs.id("summary"))) { h =>
    h.h2("Summary", tw.s().font(.Semibold).attrs())
}
```

The `move` parameter lets a modifier block return its style by value. Nesting
scopes composes prefixes in declaration order. Use `on(.GroupHover)`,
`on(.AriaExpanded)` or `on(.ContainerMd)` for the other typed modifiers.

Component recipes are Blood functions with an enum for each variant and a
`match` for the styles. Merge the variant and then the caller's override with
`base.merge(variant).merge(extra)`. An override of `px(.S4)` with `px(.S6)`
replaces the first padding class in the same scope. An unprefixed background
override keeps the recipe's hover and dark backgrounds.

Use a purpose-specific escape hatch for values outside the typed catalog.
`w_arb("42px")`, `bg_hex("#1da1f2")`, and `grid_cols_arb("1fr 2fr")` have
dedicated value grammars. `bg_token("brand")` references the corresponding
theme color. A rejected input makes `style.validate()` return the first
`CssError` and causes rendering with `style.attrs()` to fail.

See the [card example](../examples/tailwind-card.blood.example) and
[button recipe](../examples/tailwind-button-recipe.blood.example).
Run both with `sh tests/tailwind-consumer.sh` in the qualified Blood 0.0.26
environment. The [coverage matrix](tailwind-coverage.md) lists the utility and
modifier families.

Read about [CSS generation](tailwind-css.md), [static builds](tailwind-build.md),
and [HTTP serving](tailwind-http.md).
