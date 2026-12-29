# Run an example

From the checkout run `sh examples/run.sh list`, then `sh examples/run.sh homepage`.
Use `sh examples/run.sh --all-offline` for every offline check. Stop a live server with Ctrl-C.
Checks verify the listed outcomes and exit. Other files in the same row support the main example.

## Offline

Blood 0.0.26, Clang 16+, Python 3.9+ and POSIX sh

| ID | Guide | Source files | Expected result |
| --- | --- | --- | --- |
| `accessible-form` | [attributes](../docs/attributes.md) | [accessible-form](accessible-form.blood.example) | attributes accessible-form |
| `accessible-navigation` | [attributes](../docs/attributes.md) | [accessible-navigation](accessible-navigation.blood.example) | attributes accessible-navigation |
| `address-form` | [forms](../docs/forms.md) | [address-form](address-form.blood.example) | forms address-form |
| `article` | [dsl](../docs/getting-started.md) | [article](article.blood.example) | dsl example article |
| `basic` | [basic](../docs/getting-started.md) | [basic](basic.blood.example) | consumer version |
| `blog` | [stories](../docs/applications/blog.md) | [blog](blog.blood.example) | story blog |
| `checkout-form` | [forms](../docs/forms.md) | [checkout-form](checkout-form.blood.example) | forms checkout-form |
| `children` | [components](../docs/component-patterns.md) | [children](children.blood.example) | component example children |
| `collections` | [components](../docs/component-patterns.md) | [collections](collections.blood.example), [components/iteration](components/iteration.blood.example) | component example collections |
| `component-attrs` | [components](../docs/component-patterns.md) | [component-attrs](component-attrs.blood.example) | component example component-attrs |
| `component-errors` | [components](../docs/component-patterns.md) | [component-errors](component-errors.blood.example) | component example component-errors |
| `components` | [components](../docs/component-patterns.md) | [components](components.blood.example), [components/card](components/card.blood.example) | component example components |
| `dashboard` | [components](../docs/applications/dashboard.md) | [application](application.blood.example), [application/models](application/models.blood.example), [application/views](application/views.blood.example), [application/layouts](application/layouts.blood.example), [application/pages](application/pages.blood.example) | component example application |
| `dashboard-rows` | [dsl](../docs/getting-started.md) | [dashboard](dashboard.blood.example) | dsl example dashboard |
| `data-attributes` | [attributes](../docs/attributes.md) | [data-attributes](data-attributes.blood.example) | attributes data-attributes |
| `disclosure` | [elements](../docs/elements.md) | [disclosure](disclosure.blood.example) | elements disclosure |
| `disclosure-button` | [attributes](../docs/attributes.md) | [disclosure-button](disclosure-button.blood.example) | attributes disclosure-button |
| `errors` | [rendering](../docs/rendering.md) | [errors](errors.blood.example) | render client checked failures, render client unfinished callback |
| `extensions-fields` | [extensions](../docs/custom-elements.md) | [extensions-fields](extensions-fields.blood.example) | extensions fields |
| `extensions-host` | [extensions](../docs/custom-elements.md) | [extensions-host](extensions-host.blood.example) | extensions host |
| `extensions-library` | [extensions](../docs/custom-elements.md) | [extensions-library](extensions-library.blood.example) | extensions library |
| `extensions-slots` | [extensions](../docs/custom-elements.md) | [extensions-slots](extensions-slots.blood.example) | extensions slots |
| `external-controls` | [forms](../docs/forms.md) | [external-controls](external-controls.blood.example) | forms external-controls |
| `form-actions` | [forms](../docs/forms.md) | [form-actions](form-actions.blood.example) | forms form-actions |
| `fragment` | [dsl](../docs/getting-started.md) | [fragment](fragment.blood.example) | dsl example fragment |
| `fragments` | [rendering](../docs/rendering.md) | [fragments](fragments.blood.example) | render client reusable fragment |
| `global-attributes` | [attributes](../docs/attributes.md) | [global-attributes](global-attributes.blood.example) | attributes global-attributes |
| `glossary` | [elements](../docs/elements.md) | [glossary](glossary.blood.example) | elements glossary |
| `homepage` | [dsl](../docs/getting-started.md) | [homepage](homepage.blood.example) | dsl example homepage |
| `htmx-basic` | [htmx](../docs/htmx.md) | [htmx-basic](htmx-basic.blood.example) | htmx basic |
| `htmx-delete` | [htmx](../docs/htmx.md) | [htmx-delete](htmx-delete.blood.example) | htmx delete |
| `htmx-form` | [htmx](../docs/htmx.md) | [htmx-form](htmx-form.blood.example) | htmx form |
| `htmx-indicator` | [htmx](../docs/htmx.md) | [htmx-indicator](htmx-indicator.blood.example) | htmx indicator |
| `htmx-inline-edit` | [htmx](../docs/htmx.md) | [htmx-inline-edit](htmx-inline-edit.blood.example) | htmx inline-edit |
| `htmx-load-more` | [htmx](../docs/htmx.md) | [htmx-load-more](htmx-load-more.blood.example) | htmx load-more |
| `htmx-navigation` | [htmx](../docs/htmx.md) | [htmx-navigation](htmx-navigation.blood.example) | htmx navigation |
| `htmx-oob` | [htmx](../docs/htmx.md) | [htmx-oob](htmx-oob.blood.example) | htmx oob |
| `htmx-pagination` | [htmx](../docs/htmx.md) | [htmx-pagination](htmx-pagination.blood.example) | htmx pagination |
| `htmx-polling` | [htmx](../docs/htmx.md) | [htmx-polling](htmx-polling.blood.example) | htmx polling |
| `htmx-search` | [htmx](../docs/htmx.md) | [htmx-search](htmx-search.blood.example) | htmx search |
| `htmx-validation` | [htmx](../docs/htmx.md) | [htmx-validation](htmx-validation.blood.example) | htmx validation |
| `interactive-controls` | [forms](../docs/forms.md) | [interactive-controls](interactive-controls.blood.example) | forms interactive-controls |
| `layout` | [dsl](../docs/getting-started.md) | [layout](layout.blood.example) | dsl example layout |
| `limits` | [limits](../docs/limits.md) | [limits](limits.blood.example) | limits client, limit ownership, limit preset |
| `localized-document` | [attributes](../docs/attributes.md) | [localized-document](localized-document.blood.example) | attributes localized-document |
| `login-form` | [forms](../docs/forms.md) | [login-form](login-form.blood.example) | forms login-form |
| `media` | [elements](../docs/elements.md) | [media](media.blood.example) | elements media |
| `navigation` | [dsl](../docs/getting-started.md) | [navigation](navigation.blood.example) | dsl example navigation |
| `nested-layout` | [components](../docs/component-patterns.md) | [nested-layout](nested-layout.blood.example) | component example nested-layout |
| `personal` | [stories](../docs/tutorials/first-component.md) | [personal](personal.blood.example) | story personal |
| `preferences` | [elements](../docs/elements.md) | [preferences](preferences.blood.example) | elements preferences |
| `preferences-form` | [forms](../docs/forms.md) | [preferences-form](preferences-form.blood.example) | forms preferences-form |
| `profile` | [dsl](../docs/getting-started.md) | [profile](profile.blood.example) | dsl example profile |
| `profile-form` | [forms](../docs/forms.md) | [profile-form](profile-form.blood.example) | forms profile-form |
| `recipes` | [stories](../docs/cookbook.md) | [recipes](recipes.blood.example) | story recipes |
| `regions` | [components](../docs/component-patterns.md) | [regions](regions.blood.example) | component example regions |
| `registration` | [dsl](../docs/getting-started.md) | [registration](registration.blood.example) | dsl example registration |
| `registration-form` | [forms](../docs/forms.md) | [registration-form](registration-form.blood.example) | forms registration-form |
| `rendering` | [rendering](../docs/rendering.md) | [rendering](rendering.blood.example) | render client message |
| `search-form` | [forms](../docs/forms.md) | [search-form](search-form.blood.example) | forms search-form |
| `svg-accessible` | [svg](../docs/svg.md) | [svg-accessible](svg-accessible.blood.example) | svg accessible |
| `svg-chart` | [svg](../docs/svg.md) | [svg-chart](svg-chart.blood.example) | svg chart |
| `svg-icon` | [svg](../docs/svg.md) | [svg-icon](svg-icon.blood.example) | svg icon |
| `svg-icon-library` | [svg](../docs/svg.md) | [svg-icon-library](svg-icon-library.blood.example) | svg icon-library |
| `svg-progress` | [svg](../docs/svg.md) | [svg-progress](svg-progress.blood.example) | svg progress |
| `svg-resources` | [svg](../docs/svg.md) | [svg-resources](svg-resources.blood.example) | svg resources |
| `table` | [elements](../docs/elements.md) | [table](table.blood.example) | elements table |
| `tailwind-button-recipe` | [tailwind](../docs/tailwind.md) | [tailwind-button-recipe](tailwind-button-recipe.blood.example) | Tailwind example recipe |
| `tailwind-card` | [tailwind](../docs/tailwind.md) | [tailwind-card](tailwind-card.blood.example) | Tailwind example card |
| `tailwind-theme` | [tailwind](../docs/tailwind-css.md) | [tailwind-theme](tailwind-theme.blood.example) | Tailwind example theme |
| `typography` | [elements](../docs/elements.md) | [typography](typography.blood.example) | elements typography |
| `upload-form` | [forms](../docs/forms.md) | [upload-form](upload-form.blood.example) | forms upload-form |
| `validation-errors` | [forms](../docs/forms.md) | [validation-errors](validation-errors.blood.example) | forms validation-errors |
| `view-context` | [components](../docs/component-patterns.md) | [view-context](view-context.blood.example) | component example view-context |

## Http

Prepare once with `sh tests/http.sh fetch`.

| ID | Guide | Source files | Expected result |
| --- | --- | --- | --- |
| `contact` | [http](../docs/applications/contact-form.md) | [http/server](http/server.blood.example), [http/errors](http/errors.blood.example), [validation-errors](validation-errors.blood.example), [application/models](application/models.blood.example), [application/views](application/views.blood.example), [application/layouts](application/layouts.blood.example), [application/pages](application/pages.blood.example), [http/conversion](http/conversion.blood.example), [http/contact](http/contact.blood.example) | HTTP loopback checks passed, Contact flow passed |
| `htmx-events` | [htmx-http](../docs/htmx-http.md) | [htmx-events](htmx-events.blood.example), [htmx-application/server](htmx-application/server.blood.example), [htmx-application/views](htmx-application/views.blood.example) | Loopback teardown passed |
| `http` | [http](../docs/http.md) | [http/server](http/server.blood.example), [http/errors](http/errors.blood.example), [validation-errors](validation-errors.blood.example), [application/models](application/models.blood.example), [application/views](application/views.blood.example), [application/layouts](application/layouts.blood.example), [application/pages](application/pages.blood.example), [http/conversion](http/conversion.blood.example), [http/contact](http/contact.blood.example) | HTTP loopback checks passed, Contact flow passed |
| `serve-http` | [http](../docs/http-server.md) | [http/server](http/server.blood.example), [http/errors](http/errors.blood.example), [validation-errors](validation-errors.blood.example), [application/models](application/models.blood.example), [application/views](application/views.blood.example), [application/layouts](application/layouts.blood.example), [application/pages](application/pages.blood.example), [http/contact](http/contact.blood.example) | Live server prints a loopback URL |
| `tailwind-http` | [tailwind-app](../docs/tailwind-http.md) | [tailwind-http/page](tailwind-http/page.blood.example), [tailwind-http/server](tailwind-http/server.blood.example) | Tailwind application verified |

## Browser

Prepare once with `sh tests/http.sh fetch && sh tests/htmx-browser.sh fetch`.

| ID | Guide | Source files | Expected result |
| --- | --- | --- | --- |
| `serve-tasks` | [htmx-browser](../docs/htmx.md) | [htmx-application/server](htmx-application/server.blood.example), [htmx-application/views](htmx-application/views.blood.example) | Live server prints a loopback URL |
| `tasks` | [htmx-browser](../docs/applications/tasks.md) | [htmx-application/server](htmx-application/server.blood.example), [htmx-application/views](htmx-application/views.blood.example) | Task flow passed, JavaScript=True, Task flow passed, JavaScript=False |

## Graphql

Prepare once with `sh tests/graphql.sh fetch`.

| ID | Guide | Source files | Expected result |
| --- | --- | --- | --- |
| `graphql` | [graphql](../docs/applications/graphql.md) | [graphql](graphql.blood.example) | GraphQL directory passed |
