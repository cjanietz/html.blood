# Components and layouts

Pass the current builder as `mut h` to an ordinary function and borrow the
model. Use a loop or conditional inside a callback. The [dashboard](../examples/dashboard.blood.example)
reads its rows again after rendering. The [list test](../tests/dsl_tests.blood)
uses a separate function for each visible row.

A layout can forward a trailing callback to another helper while the
call is active. The [layout example](../examples/layout.blood.example)
passes its body through a panel and into a section. The header, main,
section and footer all use one builder. Run `sh tests/dsl-consumer.sh layout`
to check the order and invocation count. Blood 0.0.25 rejects storing
these closures in a local variable.

For content you intend to use repeatedly, finish a fragment and borrow
it with `h.insert(badge)`. Each insertion copies the rendered bytes once
and preserves their escaping. Read the original with `read()` or consume
it with `take()`. Use `text` for untrusted strings. A document inserted
as child content yields `InvalidContext`. Only a successful completion
returns HTML. A rendering error suppresses writes while other application
code may still execute. See the [failure contract](rendering-contract.md).

Run `sh tests/rendering-consumer.sh` to verify that callers cannot inspect
unfinished output, forge completed markup or reuse a consumed builder or
transferred value.

## Combine defaults and local options

Use `html_dsl.Attrs.combine(defaults, options)` to borrow both sets.
`defaults.merge(options)` consumes the left side. Both append in order.
Only classes combine. A repeated title, ID or other present name fails
with DuplicateAttribute. `classes(["card", "large"])` adds a collection,
`classes_if(active, ["hot", "wide"])` gates a group, and `optional_title`
and `optional_lang` omit None while retaining explicit empty strings.
Run the [card client](../tests/attribute-forms.blood.example) with
`sh tests/attributes-consumer.sh forms` to see both sources reused.

## Several live regions

The [children client](../examples/children.blood.example) forwards a
body through a shell, panel and section. An early return ends just that
body. The shell still closes its wrappers and emits the footer. The shell
records order around each call because three arguments cannot all borrow
the same mutable log at once.

The [regions client](../examples/regions.blood.example) passes a named
heading and footer before a trailing body. For optional content, branch
before opening the container. Omission emits nothing, the default emits a
heading, and an empty callback leaves an empty header. These function
arguments produce no HTML `<slot>`. Use the separate slot element helper
when the browser needs that literal markup. The dialog demonstrates
markup only.

Run `sh tests/components-consumer.sh children` and
`sh tests/components-consumer.sh regions` to check the cases separately.

## Reuse across renders

The [children example](../examples/children.blood.example) keeps the badge
in the caller across two renders, inserts it into header and footer and
then takes its string. Each insertion copies the bytes once. An empty
fragment contributes no bytes. Store only completed fragments and choose
their lifetime in the application. Scope personalized markup to the user
and locale it belongs to. Pass a live callback when reuse is unnecessary.

## Choose the target element

Run `sh tests/components-consumer.sh component-attrs` for the
[card and button client](../examples/component-attrs.blood.example).
The card combines borrowed options on the article. The button wrapper
places the accessible label and data key only on the button, cloning
borrowed options into the owned record. A duplicate input ID, an
extension forwarded to the wrong element and a blocked destination
produce the same errors as direct element calls.
