# Native and enhanced tasks

After [preparation](../htmx.md#run-the-task-application), run
`sh examples/run.sh tasks` for the browser checks or `sh examples/run.sh serve-tasks`
to try the app. Follow [the server](../../examples/htmx-application/server.blood.example)
from request inspection through session and CSRF validation to an update.
The [views](../../examples/htmx-application/views.blood.example) render the
board both inside a page and as the target of an enhanced request.

Search for tea, clear the search, follow Next and go back. Submit a blank
title to see an accessible error. Add a task, edit it, toggle completion
and delete it. Check the count after each operation. The enhanced response
replaces the board and updates status and count out of band. Reloading the
URL returns a complete page. With scripting off use Enter to submit each
native form. Successful changes redirect, while validation returns 422.

The shared board holds at most 100 tasks across sessions. Ctrl-C discards
changes. Restart to return to the three seed tasks. See the [interaction
checks](../../tests/htmx/browser.py) and [request policy](../htmx-security.md).
