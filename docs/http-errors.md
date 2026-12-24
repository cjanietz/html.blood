# Handling rendering failure

Match the checked result before writing a status line. The adapter only
accepts the completed value. The [example](../examples/http/errors.blood.example)
uses `answer` for a fixed plain 500 fallback and `with_error_view` for an
independent HTML error document. If that render also fails, it takes the
plain path once. Neither path sends diagnostics or the original input.

An application can match `.Err(reason)` to select its own policy before
calling the native writer. The first rejection survives later writes. In
the [client tests](../tests/http/errors.blood.example) an unsafe link after
a large prefix yields `UnsafeUrl` despite a subsequent NUL. The request
after an error receives a fresh render.

## Result helper experiment

Both the explicit match and the fixture-only `try_response` compiled on
Blood 0.0.20 for a document and a fragment. Both preserved the desired
body. The helper preserved the typed error but still required the caller
to branch and choose the fallback. The example's single shared `answer`
already handles both views with one match. Keep that policy in the
application and the extra helper out of the public interface.

After [HTTP preparation](http.md), run `sh tests/http.sh test` to exercise
both branches and the failed error view.

The [limited reply test](../tests/http/errors.blood.example) exhausts a
14-byte allowance after a private paragraph. An independent error page
also exceeds its allowance, so the handler writes one fixed plain response.
The next request succeeds with a larger allowance. Keep limit kinds, error
details and partial bytes out of both responses.
