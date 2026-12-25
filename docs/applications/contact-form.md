# Submit a contact form

Prepare [HTTP](../http.md) and run `sh examples/run.sh http` to verify the
flow. Run `sh examples/run.sh serve-http` and open `/contact` at the printed
address. Stop with Ctrl-C.

The [handler](../../examples/http/server.blood.example) passes a native POST
to [the form](../../examples/http/contact.blood.example). Try `<b>&`.
A 422 response associates the error with the field and the browser displays
the draft as text. The demo accepts 8 to 200 trimmed UTF-8 bytes. Correct
the message and submit. The handler increments a local count and redirects
with 303. Reloading the GET leaves that count unchanged.

This loopback demo shares the count and discards it on shutdown. It sends
no mail and stores no message. Add request limits, authentication where
needed, CSRF defenses, abuse controls and a delivery policy before deploying.
See [form security](../form-security.md).
