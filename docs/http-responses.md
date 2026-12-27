# Serving completed HTML

The [conversion example](../examples/http/conversion.blood.example)
returns a checked result containing native `html.Html`. After you match a successful
render, `html_dsl_http.into_safe_html(move page)` transfers the finished
bytes. Read or reuse the original before conversion. Use
`html_dsl_http.ok(move page)` for a 200 response or
`html_dsl_http.response(404, move page)` for another final status.

Both constructors return a native `http.Response`. The [wire tests](../tests/http/response.blood.example)
show how to add headers to that value.

```blood
let result = html_dsl_http.ok(move page)
    .with_header("Cache-Control", "no-store")
    .with_header("X-Content-Type-Options", "nosniff")
```

Documents and fragments use the same path. An empty fragment gives a zero-byte
200. Content-Type defaults to `text/html; charset=utf-8`. The application
selects a valid final status and controls the headers.

<a id="http11-framing-on-blood-0020"></a>

## HTTP/1.1 framing on Blood 0.0.25

The native writer decides which body bytes reach the connection. For HEAD
pass `http.BodyMode.HeadOnly` with the same representation as GET. For example,
`<p>é</p>` carries Content-Length 9 for both methods. Only GET sends those
bytes. For 204 and 304 the writer sends neither body nor Content-Length.
For 205 it sends Content-Length zero and no body. A constructed response
can still hold the representation in memory before serialization.

Run `sh tests/http.sh test` after [preparation](http.md) to check these cases.
