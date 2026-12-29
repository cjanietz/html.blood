# Generating a stylesheet in Blood

A `tw.StyleSheet` collects styles in memory using empty capability grants.
Create it at build time or application startup and add every style the
application can render. `add_all` accepts a collection of styles, so a recipe
can register each of its possible variants. Collecting a style keeps all its
resolved rules available to the page.

**Illustration**

```blood
let theme = tw.Theme.default().color("brand", "oklch(0.62 0.21 259)")
    .spacing("gutter", "1.25rem").radius("panel", "0.75rem")
let panel = tw.s().bg_token("brand").p_token("gutter").rounded_token("panel")
let sheet = tw.StyleSheet.new().theme(move theme).add(panel).minify(true)
let .Ok(css) = sheet.render_css() else { return }
```

`Theme.default()` provides the Tailwind v4.1.18 variables. Use `color`,
`spacing`, `font`, `radius`, and `shadow` to register or override theme
tokens. A token must start with an ASCII lowercase letter and may contain
lowercase letters, digits, and single internal hyphens. Each value must match
its family's CSS grammar. An invalid definition or a reference to an
undefined token causes the stylesheet to return a `CssError`.

The stylesheet declares `@layer theme, base, components, utilities` in cascade
order. It emits referenced theme variables in `theme`, the Preflight reset
in `base`, and utility rules in `utilities`. Mobile-first breakpoints and
shorthand precedence come from the generated rule order. Use
`.preflight(false)` when the application supplies its own reset and
`.dark_mode(.Media)` for the system color-scheme preference. The default is
class-based dark mode with a `.dark` class on the page or an ancestor.

`css.text()` exposes the delivered stylesheet. `css.hash()` is its lowercase
SHA-256 content fingerprint, and `css.integrity()` is the matching SRI value
for `tw.StylesheetAsset`.

Run the [theme example](../examples/tailwind-theme.blood.example) with
`sh tests/tailwind-consumer.sh theme` in the qualified Blood 0.0.26 environment.
