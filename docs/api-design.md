# M1 experimental API

These calls target the [operation recorder](../tests/experiments/prototype.blood.example).
See [the production API](elements.md) for the shipped methods. Each experiment is backed by
a separate consumer in the [experiment register](compiler-experiments.md).

## Elements and closures

Illustration of the experimental recorder only.

```blood
h.div(.class("card")) { h =>
    h.h2("hello")
    h.p("a")
    h.p_block { h =>
        h.text("x")
        h.br()
        h.text("y")
    }
}
```

E04–E07 show that a receiver borrows the builder mutably. The untyped
binder inherits that borrow, so reuse `h` at each level. A standalone
helper takes `mut h` explicitly. Conditional early return leaves the
surrounding wrapper free to close the child. Keep the final closure on
the same line as the call.

E08–E09 select one name per signature. Containers take optional attributes
before the callback. Text shortcuts take text first and optional attributes
last. Use a `_block` suffix for mixed content on a text shortcut. Typed
content and paragraph records work but add ceremony. Overloads collide.
Void elements omit child arguments and text-only elements take a string.
Omit unused options or pass `html_dsl.Attrs.new()` explicitly.

## Attributes

Use `.class("card")` for one attribute. A chained receiver needs its
owner, as in `html_dsl.Attrs.class("card").class_if(true, "hot")`.
Blood loses the expected type inside a leading-dot chain (E11).
The prototype copies borrowed strings into owned options. Each fluent
step consumes those options. A finished set can be borrowed by several
elements. The recorder emits ID first, then classes in insertion order,
including repeats. It rejects a repeated nonempty ID on one element.
E13 demonstrates the extra conversion needed for a collection.

The public spellings in this experiment are `class`, `label` and `input`.
The label parameter requires `r#for`. Both plain `type` and `class` work
in their tested positions. The trace uses literal HTML attribute names.
Use inferred records for element-specific requirements, for example
`h.image(.{ src: "/photo", alt: "" })`. Missing alt or href fails during
compilation. URL values still need runtime checks. Omit a false disabled
flag and preserve explicit ARIA false. The prototype uses an enum for
input kind. See E10–E14 for the precise call sites.

## Components

Use an ordinary function with a mutable builder and borrowed properties.
E15 also accepts a generic list helper with a named function argument.
E16 forwards a callback through two helpers and calls it exactly once
on the same builder between header and footer. E17 passes a named header
and a trailing body directly. Supply `{ _ => }` for an empty slot.
The compiler rejected storing a closure in a local variable. Forward
callbacks while the call is active or reuse completed fragments.

## Entry points and extensions

The [entry point check](../tests/experiments/entry.blood.example)
uses `html_dsl.document` for a page and `html_dsl.fragment` for a
partial response. Both return a checked result. E23 exercises a small
allowlist on a wrapper element. This tests where extension checks belong.
It supplies no HTMX runtime or generic raw-attribute API.

## Five independent clients

Run `sh tests/experiments.sh E24` to compile these against the same
prototype. Each compares the full operation trace.

- [Profile](../tests/experiments/profile.blood.example) uses the preferred card syntax.
- [Dashboard](../tests/experiments/dashboard.blood.example) loops over borrowed rows and selects a class.
- [Registration](../tests/experiments/registration.blood.example) checks both form states.
- [Fragment](../tests/experiments/fragment.blood.example) supplies dynamic HTMX-style attributes without a document wrapper.
- [Layout](../tests/experiments/layout.blood.example) forwards a body and reuses a badge twice.

Run `sh tests/dsl-consumer.sh` for the production examples. The production
API uses `main_block` for `<main>`, typed `RenderError` results and checked
[extension options](attributes.md) on a div. See the [rendering contract](rendering-contract.md).
