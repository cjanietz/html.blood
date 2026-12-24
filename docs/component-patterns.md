# Component patterns

## Rendering collections

Run `sh tests/components-consumer.sh collections`. The
[example](../examples/collections.blood.example) compares native loops with
two [generic client functions](../examples/components/iteration.blood.example).
Both borrow the input slice and write straight to the current builder.

- `each_or_else(mut h, rows, empty, item)` calls empty once when the
  slice has length zero. The same signature accepts users and orders.
  Use an empty state valid for the surrounding element.
- `separated(mut h, rows, visible, between, item)` returns the number
  selected and supplies a one-based visible index to each item. Filter
  before emitting the separator. Use the count for the all-hidden case.
  A new call starts a new group. Both breadcrumbs and order codes work.

A plain loop is shorter for a fixed separator or for items with different
branches. These functions centralize decisions only when callers share the
same selection rules. Both paths preserve the builder's InvalidText result
for a zero byte. Clones in the fixture construct separate owned input
arrays. Iteration itself borrows their elements.

### Choosing a public helper

Keep both candidates local to the [collection example](../examples/collections.blood.example).
The [release comparisons](performance.md#m6-component-comparisons) show
similar row costs in both runs. The two typed row callers in this example
use the same loop and do not share an empty branch. An empty table and an
empty list need different placement for their fallback. The branch in
`each_or_else` only handles an initially empty slice.

The separated case was faster on the measured all-visible input, but
the clients need different behavior. Breadcrumbs count matches for a
paragraph fallback, groups number their items and order codes need only
a delimiter. Keeping the combined
predicate, separator, index and count convention in application code lets
each caller choose the simpler loop where appropriate. Neither candidate
requires a new library export.

## Handling a fallible child

Run `sh tests/components-consumer.sh component-errors` for the
[isolated panel](../examples/component-errors.blood.example). A caller
that owns a builder can forward a literal callback through a generic
`fails E` function and propagate denial before finish. On Blood 0.0.20,
`sh tests/components-rejections.sh` verifies that passing a named
function declaring `fails { Access }` to either `document` or `fragment`
produces `second_class_closure`. Both accept an infallible named function.

Catching denial on a shared builder leaves earlier writes in place. It
also preserves a validation failure, which suppresses later writes even
though sibling code can run. When replacing a child, give it its own
builder. Insert its fragment only after success, select replacement
content on denial and return validation failures to the caller. This
costs a second buffer and one insertion on success. It cannot undo
application side effects. The example verifies that the Secret prefix
never reaches the parent, including when a fallback itself fails.

## Runnable catalog

Each row names an application example. Run the command from the repository
root to check complete markup in an isolated client. The
[application test](../examples/application.blood.example) combines
[models](../examples/application/models.blood.example),
[views](../examples/application/views.blood.example),
[layouts](../examples/application/layouts.blood.example) and
[pages](../examples/application/pages.blood.example). The dashboard
also serves as a source of independently renderable notification markup.

| Example | Pattern | Command |
| --- | --- | --- |
| [Badge, avatar and card](../examples/components/card.blood.example) | Primitive label, image alternative and optional properties | `sh tests/components-consumer.sh components` |
| [Button](../examples/component-attrs.blood.example) | Forward labels and data to the target | `sh tests/components-consumer.sh component-attrs` |
| [Breadcrumbs and empty state](../examples/collections.blood.example) | Separate visible items and handle no matches | `sh tests/components-consumer.sh collections` |
| [Navigation and sidebar](../examples/view-context.blood.example) | Borrow route and feature flags | `sh tests/components-consumer.sh view-context` |
| [Modal](../examples/regions.blood.example) | Named header and actions, markup only | `sh tests/components-consumer.sh regions` |
| [Pagination and data table](../examples/application/views.blood.example) | Omit stale links with empty data | `sh tests/components-consumer.sh application` |
| [User profile and notification list](../examples/application/views.blood.example) | Share a card across pages and render a partial | `sh tests/components-consumer.sh application` |
| [Alert](../examples/application/views.blood.example) and [error page](../examples/application/pages.blood.example) | Reuse the public shell for missing pages | `sh tests/components-consumer.sh application` |

For live regions and stored fragments see [composition](composition.md).
For the document boundary see [layouts](layouts.md).
