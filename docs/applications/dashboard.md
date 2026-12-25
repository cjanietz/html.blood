# Dashboard and account pages

Run `sh examples/run.sh dashboard` from the root. Start in the
[client assertions](../../examples/application.blood.example), then follow
the [models](../../examples/application/models.blood.example),
[layouts](../../examples/application/layouts.blood.example),
[views](../../examples/application/views.blood.example) and
[pages](../../examples/application/pages.blood.example).

The dashboard adds a sidebar inside the shared site shell. Account and
missing pages omit it. The order column has a scoped header. An empty
dataset drops pagination even if it carries an old next URL.
The notification section is rendered again as an independent fragment
and checked against the same expected markup.

The limited view uses the same components with the web preset. Its bytes
match the regular page. The companion SVG summary labels the bar as
“Two orders” for readers who cannot see the graphic. Keep the underlying
table available. See [the HTTP routes](../http-server.md).
