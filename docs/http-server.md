# Run the native HTTP example

Use [the adapter setup](http.md) and run these commands from a new checkout.

```sh
sh tests/http.sh fetch
sh tests/http.sh serve
```

The runner assembles the three workspace members, builds `client.main`
and starts the [server](../examples/http/server.blood.example). It binds
127.0.0.1 on port zero and prints the URL with the port the OS assigned.
In another terminal set `base` to that printed URL without a trailing slash.

```sh
curl -i "$base/dashboard"
curl -I "$base/dashboard"
curl -i "$base/notifications"
```

Expect a 200 dashboard with no-store and nosniff headers. HEAD reports
the same byte length and sends no body. The notifications fragment
matches the section inside the dashboard. Press Control-C in the server
terminal to stop it. The runner removes its temporary workspace.

| Path | Expected GET response |
| --- | --- |
| `/`, `/account`, `/dashboard` | Complete documents with the shared layout |
| `/notifications` | Just the notifications section |
| `/empty`, `/unicode`, `/escape` | Empty, multibyte and escaped fragments |
| `/validation` | 422 with the accessible email error from the forms example |
| `/large` | A 139,305-byte document |
| `/failure` | A generic plain 500 after a late rendering failure |
| `/contact` | A contact form that shows the local message count after a submission |
| Unknown path | The missing-page view with status 404 |

Each `Site` keeps the first successful render of `/large` and clones it
for later GET and HEAD requests. This retains 139,305 bytes of HTML and
is safe only because the page has no user or request data. If rendering
fails, the server returns 500 and tries again on the next request.

The application selects the view, status and response headers. It passes
the native request date and connection policy to the writer on every
request. All routes accept GET and HEAD. Only `/contact` also accepts
POST. Other methods return 405. Keep authentication, routing and input
handling in the host application.
