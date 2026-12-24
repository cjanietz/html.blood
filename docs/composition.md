# Components and layouts

Pass the current builder as `mut h` to an ordinary function and borrow the
model. Use a loop or conditional inside a callback. The [dashboard](../examples/dashboard.blood.example)
reads its rows again after rendering. The [list test](../tests/dsl_tests.blood)
uses a separate function for each visible row.

A layout can forward a trailing callback to another helper while the
call is active. The [layout example](../examples/layout.blood.example)
passes its body through a panel and into a section. The header, main,
section and footer all use one builder. Run `sh tests/dsl-consumer.sh layout`
to check the order and invocation count. Blood 0.0.20 rejects storing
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
