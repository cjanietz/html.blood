# HTMX and native HTTP

Prepare the [HTTP workspace](http.md) with `sh tests/http.sh fetch`, then
run `sh tests/htmx-http.sh`. The [native client](../tests/htmx/http.blood.example)
tests these calls against the pinned HTTP/1.1 parser and writer.

Pass the parsed head and its original receive buffer to
`html_dsl_http.inspect_hx(req.head, rx)`. The result owns its fields.
Malformed flags, bad text and repeated recognized headers fail inspection.
Treat all eight fields as untrusted. A handler can reject the request,
force a full page, or use `html_dsl_http.wants_fragment(metadata)`.
Only a valid HX-Request true without history restoration selects a fragment.
Boost alone has no effect on that choice.

For a cacheable route apply `html_dsl_http.vary_hx(move response)` to
both representations. This includes HX-Request and HX-History-Restore-Request
and retains earlier values such as Accept-Encoding. Preserve Vary: *.
If you also change the result based on other fields include those in Vary.
Keep private views out of shared caches.

## Response controls

Pass a native response and a list of HxHeader choices to
`html_dsl_http.with_hx`. Match the checked result before sending anything.
Location takes a URL only. Redirect requests a full navigation. Refresh
requests a reload. Pick at most one. Push and Replace accept Some(url)
or None to suppress history. Pick one of those two. Reswap, Retarget
and Reselect change the response destination. Use printable ASCII in
header values and percent-encode non-ASCII URL bytes. Authorize origins
and paths in the handler. Avoid using HTMX response instructions on a
3xx response because a browser can follow it before HTMX sees headers.

[Event example](../examples/htmx-events.blood.example) shows multiple
phases. Trigger, AfterSwap and AfterSettle each carry a single JSON
object. Keep event names, routing keys and selectors application-owned.
The JSON encoder escapes Unicode for HTTP and preserves text as data.
Duplicate headers, conflicts and invalid wire bytes fail atomically.
A 204 can carry an immediate event without swapping. Native navigation
uses ordinary redirects. For validation errors, configure an explicit
422 swap before the general error rule. Default HTMX 2.x ignores 422 bodies.
See [response handling](https://htmx.org/docs/#response-handling).
