# Function components

Run `sh tests/components-consumer.sh components` to compile the
[profile client](../examples/components.blood.example) with its
[card definitions](../examples/components/card.blood.example) in one
client namespace. The runner stages the example as a test file and
the companion as ordinary Blood source. The library exports the builder,
element calls and checked result. The application defines User, Card,
badge, avatar, card and greeting.

Take `mut h: html_dsl.Builder` first and borrow the model. A badge needs
just a string. A card has optional settings, so its caller can omit the
record entirely, or supply a subtitle and an active flag. Only the
strings placed in owned option records need explicit clones here.
The two cards share one model and settings record. The greeting uses
the same name as an image alternative and as text. Both uses escape
the ampersand once.

Pass `mut h` when calling a free function. Use the inferred `{ h => ... }`
binder for a container. Let the outermost caller check the rendering result.
See [composition](composition.md) for forwarding children.

## Sharing application context

The [dashboard client](../examples/view-context.blood.example) borrows
one View record for navigation and sidebar. The report link reads the
current route and reports flag in both places. The avatar in the simpler
example only needs a user. Pass the smallest record that makes the call
clear. Visibility decisions in a view do not authorize a request.

Run `sh tests/components-consumer.sh view-context`. Between two identical
member pages the test renders a failing page and a German guest page.
Each call starts a new document with its own inputs and no global state.
