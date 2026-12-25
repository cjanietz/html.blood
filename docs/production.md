# Before serving a page

## Decide who controls the input

| Input or operation | Renderer or adapter | Application |
| --- | --- | --- |
| Text and quoted values | [Escapes literal content](security.md) and validates supported names | Pass raw values once. Do not treat arbitrary markup as sanitized. |
| Links and resources | [Checks destination syntax](security.md) | Authorize origins, redirects and private resources before rendering. |
| Scripts and graphics | [External script restrictions](security.md#external-scripts) and [SVG scope](svg.md) | Choose trusted assets, integrity metadata, CSP and browser resource limits. |
| Forms and HTMX | [Checked controls](form-security.md) and [typed request options](htmx-security.md) | Authenticate and authorize each operation, verify CSRF, enforce size and rate limits and vary caches by representation. |
| Responses | [Consumes completed HTML](http-responses.md) | Select status and security headers. Redact diagnostics and request data from logs. |
| Accessibility | [Named controls and ARIA](accessibility.md) | Check heading order, keyboard use, focus and labels with real users. |

Trace the renderer cases in the [security index](../tests/security.json)
and the [conformance procedure](conformance.md). Browser fixtures only
cover the interactions they exercise.

## Set a per-route budget

Ordinary entry points stay unlimited. Capacity reserves storage.
Use the [verified web preset and accounting rules](limits.md#web-preset)
for output bytes, depth, element count, attributes per element, escaped
value bytes, input text bytes per call, fragment size, path commands and
filter primitives. Bounds include equality. Zero permits zero. Override
only the dimensions the route needs.

Run `sh examples/run.sh recipes`. The same unlimited child fails insertion
under a tight limit and succeeds in a fresh render. Match `.Limit` separately
from `.Render`. Callbacks can still execute. Independently bound CPU work,
application allocations, request size, concurrency and timeouts.

## Deployment checklist

- Check the [buffering model](http-streaming.md) and budget for concurrent responses. Review [measurements and their environment](performance.md) on comparable inputs.
- Finish rendering before sending headers. If the error view also fails, return one fixed response without private values. Run `sh tests/http.sh test` after preparation to exercise [the failing and subsequent successful requests](../tests/http/errors.blood.example).
- Test authorization, CSRF, CSP, cache policy, private logging and keyboard flows for your own routes. Keep demo state and test credentials out of production.
- Recheck [qualification evidence](readiness.md) on the same public tree.
