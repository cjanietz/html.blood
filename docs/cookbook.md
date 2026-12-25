# Recipes

Run `sh examples/run.sh ID` at the checkout root with an ID below. The
[example catalog](../examples/README.md) lists the sources. The client
owns the loops, models, helper names and route choices.

## Offline

| Goal | ID | Check |
| --- | --- | --- |
| [Mark current navigation](aria.md) | recipes | Apply `aria_current(.Page)` to the active link only. |
| [Render an empty table](tables.md) | dashboard | Branch before opening the table. Empty orders omit pagination. |
| [Reuse a button](components.md) | component-attrs | Forward a label and data field to the local action button. |
| [Associate a form error](form-accessibility.md) | validation-errors | The field names both hint and error IDs. |
| [Paginate](applications/blog.md) | blog | Only the first listing has a Next link. |
| [Build a dialog](elements.md) | recipes | A closed dialog contains a question and button. Opening it needs browser behavior. |
| [Name an icon](svg.md) | svg-accessible | A decorative icon sits inside a labeled button. |
| [Share an application shell](layouts.md) | dashboard | Account and dashboard share navigation. Only one has a sidebar. |
| [Bound a response](limits.md) | recipes | A two-byte fragment allowance rejects a borrowed paragraph. A fresh web policy accepts it. |

## Prepared

- After [HTTP setup](http.md), run `sh examples/run.sh http`. The [fallback](http-errors.md) test rejects the original and the error view before writing a fixed 500 response.
- After [browser setup](htmx.md), run `sh examples/run.sh tasks`. The [search field](applications/tasks.md) filters the task region to one tea result. With JavaScript off submit it with Enter.
- After [GraphQL setup](applications/graphql.md), run `sh examples/run.sh graphql`. Changing a resolver changes the profile text while markup stays escaped.
