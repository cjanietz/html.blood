# 3. Serve a page

Keep the pure views from [lesson two](first-component.md). An HTTP program
also needs the [client manifest and grants](../http.md#workspace-permissions).
Use the [sample handler](../../examples/http/server.blood.example) as the
entry point. Start from the root with Python 3.9+ and the Blood toolchain.

```sh
sh tests/http.sh fetch
sh examples/run.sh http
sh examples/run.sh serve-http
```

The check exercises a disposable client before the live server starts.
Open the printed loopback address. `/` returns 200 with a Welcome heading.
`/notifications` returns a section without a document wrapper. `/failure`
returns 500 with only `Internal server error`. The [response helper](../../examples/http/errors.blood.example)
chooses the status after completion, so it can discard a private prefix.
Try [the contact form](../applications/contact-form.md) and stop with Ctrl-C.
Next, [enhance a form](first-htmx-app.md).
