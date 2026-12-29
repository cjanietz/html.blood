# Building a Tailwind stylesheet from Blood sources

Add `tw_build` to the workspace alongside `tw` and grant `.Fs` on the
application's `tw_build` dependency edge. The build entry point supplies
`std.sys.Fs` through the application's host capabilities.

**Illustration**

```blood
let result = tw_build.build(
    .{ roots: ["src"], preflight: true },
    .{ directory: "dist", module: .Some(.{ path: "src/asset.blood", namespace_name: "app" }) },
)
```

`roots` accepts directories and individual `.blood` files. Directories are
scanned recursively. Build roots should contain the templates, component
recipes, and call sites that can add styles. The scanner follows literal
constructor chains, local bindings, recipe branches, and trailing modifier
blocks. The files are read as source text.

By default, the build writes `dist/app.<sha256>.css` with an asset URL under
`/assets`. `Output.stem` and `Output.url_prefix` configure those names. When
`Output.module` is set, the build writes a `stylesheet_asset()` function to
the given file in its existing parent directory. Pass that result to
`tw.stylesheet(mut h, stylesheet_asset())` in the document head. Serve the
file at the generated URL. `tw_build.compile(config)` returns the same
compiled CSS in memory for build integrations that handle assets themselves.

## Runtime choices and scoped overrides

Give the scanner literal arguments to typed utility methods. For a runtime
spacing choice, put each call in its corresponding `match` branch, such as
`.Compact => tw.s().p(.S2)` and `.Roomy => tw.s().p(.S6)`. To select among
reusable styles at runtime, supply the finite candidates explicitly.

**Illustration**

```blood
let choices = tw.safelist([tw.s().px(.S2), tw.s().px(.S6)])
```

If a component merges a caller's style inside a modifier block, the scanner
traces literal style arguments and forwarding calls. A runtime selection in
that position can be written as
`responsive(tw.safelist([tw.s().px(.S2), tw.s().px(.S6)])[index])`. The two
literal styles then get the component's modifier prefix. An unscoped
`base.merge(extra)` keeps the incoming rules' existing prefixes.

An unresolved utility argument or scoped merge returns a `BuildError.Scan`
with its file, line, column, method, argument, and remediation hint. Resolve
the argument to a literal or choose from a finite safelist where the scanner
reported the error.

## Verified build example

The [build entry point](../tests/tailwind/emit.blood.example) scans the
[fixture project](../tests/tailwind/project) and writes CSS and an asset
module. In the qualified Blood 0.0.26 environment, run
`sh tests/tailwind-build.sh`. The script builds twice, compares both outputs,
and compiles an application that uses the generated module.
