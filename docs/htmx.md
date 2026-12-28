# HTMX with Blood

Run `sh tests/htmx-consumer.sh basic` to compile the [reload button](../examples/htmx-basic.blood.example).
Start a chain with `html_dsl.Attrs.new()` or `html_dsl.Attrs.class("btn")`.
Use hx_get, hx_post, hx_put, hx_patch or hx_delete with a nonempty
[resource URL](security.md). A native action and method can coexist on a
form. Keep one HTMX verb per tag. Rejecting invalid destinations does not
authorize a host. Set request routes in application code.

Use shared options on content elements, including buttons and inputs.
The root and head reject HTMX instructions. Legacy div extensions retain
their four names. Remove the corresponding extension when moving to a typed
option or the duplicate will fail completion. Never use data-hx aliases.
See the [versioned coverage](htmx-coverage.md). No runtime loads by default.

## Run the task application

The [native server](../examples/htmx-application/server.blood.example)
and [shared views](../examples/htmx-application/views.blood.example) use the
optional HTTP workspace. With Blood 0.0.26, Python 3, venv and curl installed,
prepare the pinned dependencies once. The browser preparation also installs
Playwright 1.58.0 and its Chromium 145.0.7632.6 headless shell. Use the same
[verified session](development.md#toolchain) for preparation and checks.
Run `sh tests/htmx-browser.sh test` for the five automated checks.

```sh
sh tests/http.sh fetch
sh tests/htmx-browser.sh fetch
sh tests/htmx-browser.sh serve
```

Open the printed loopback URL. Search for tea, clear the field and follow
Next. Use All tasks to return. Submit an empty title to see validation,
then add a task, change its title, mark it complete and delete it.
Repeat with JavaScript off. Stop with Ctrl-C to discard all changes.
The demo shares its task list across sessions and accepts up to 100 tasks.

To try the native POST from another terminal, substitute the printed URL.

```sh
url=http://127.0.0.1:PORT
jar=$(mktemp)
page=$(curl -fsS -c "$jar" "$url/tasks")
token=$(printf '%s' "$page" | sed -n 's/.*name="csrf" value="\([^"]*\)".*/\1/p')
curl -i -b "$jar" --data-urlencode "csrf=$token" --data-urlencode "title=Buy coffee" "$url/create"
curl -fsS -b "$jar" -H 'HX-Request: true' "$url/tasks"
rm -f "$jar"
```

A successful native POST returns 303 and a link to the full page in
Location. Enhanced submissions replace the list and update the status and
count separately. The JavaScript distribution is never part of the core.

See [attributes and navigation](htmx-attributes.md), [triggers](htmx-triggers.md),
[forms](htmx-forms.md), [swaps](htmx-swaps.md), [request and response headers](htmx-http.md)
and [security](htmx-security.md). Run `sh tests/htmx-http.sh` after HTTP
preparation or `sh tests/htmx-browser.sh test` after both preparation steps.
