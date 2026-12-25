# 4. Enhance a native form

Use [lesson three's HTTP preparation](first-server.md) and the [task server
and shared views](../applications/tasks.md). From the checkout root add the
pinned browser and local HTMX asset. Preparation needs Python venv and curl.

```sh
sh tests/htmx-browser.sh fetch
sh examples/run.sh tasks
sh examples/run.sh serve-tasks
```

Open `/tasks` on the printed server. Leave the title empty and press Add.
Expect a 422 validation message linked to the field. Enter a title and
submit again. HTMX replaces the list and updates its count and notice.
Disable scripting and reload. The same form now redirects after a valid
POST and renders a complete page on error. Search for tea and press Enter
to exercise the native search. Stop the server with Ctrl-C to reset the
in-memory board. See [the security assumptions](../htmx-security.md).
