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
| Unknown path | The missing-page view with status 404 |

The application selects the view, status and response headers. It passes
the native request date and connection policy to the writer. It accepts
GET and HEAD and returns 405 for other methods. The example uses fixed
data and does not receive form submissions. Keep authentication, routing
and input handling in the host application.
