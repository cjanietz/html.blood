# M1 backend comparison

On Blood 0.0.20, E01 checked coexistence using a local stand-in named
`html`. It still checks that two qualified version queries can coexist
and a duplicate `html.version` is refused. Blood 0.0.25 ships a real
`html` package. The [prepared client](../examples/http/conversion.blood.example)
uses native `html.Html` alongside `html_dsl.Html` at the
[reviewed revision](../tests/http/package.lock). Neither requires grants.

E02 uses the [locked Blood packages](../tests/experiments/package.lock)
from Blood v0.0.26. The offline resolver refuses the schedule edge without
Clock and the test loader refuses the direct HTTP edge for Clock. The
[granted control](../tests/experiments/granted.blood.example) passed using
Clock, Fs, Net, Process, Random and Scheduler directly, plus Clock for
schedule, Fs for tls and Fs and Net for tls.io. It produced
`<p id="sample">A&amp;B</p>` in memory. Those grants disqualify the HTTP
package for the grant-free core, even without a socket.

E03 used `std.bytes.Bytes` with no dependency or grant. Both capacity
choices preserved the order of the opening, attribute, text, fragment
and closing operations. This is the eligible candidate for the ownership
and failure probes. It leaves context-aware escaping to the library.

## M2 choice

Use the independent byte buffer behind a private completed value.
E18–E21 verify checked completion, access restrictions, move semantics
and fragment reuse in a grant-free client. Keep one builder per render.
The [rendering contract](rendering-contract.md) lists the security work
this choice entails. Before replacing the buffer with a future native
HTML package, rerun these cases, compare its refusal and escaping
behavior, and verify offline use without grants. Keep the application
call sites independent of that choice.

## Production ownership

The M2 builder owns a private byte buffer and retains the first validation
error. Construction uses `Builder.new()` or `Builder.with_capacity(n)`.
Only consuming `finish()` can expose the output, as a checked result.
The document flag stays private with the completed bytes. The buffer,
unchecked writer and prototype trace method have no public entry points.
Inspect the exported surface with `blood map --sig html_dsl`.

Blood 0.0.20 permitted some private reads, so the writer wrapped its buffer
in a private enum and moved it out and back on each write. Blood 0.0.25
seals the private field directly. The writer can now append to the buffer
in place. A [client check](../tests/rendering/unfinished.blood.example)
requires `sealed_field_read` when a caller tries to read unfinished bytes.

## Optional native HTTP

The [adapter](../http/lib.blood) consumes a completed `Html` through
`take()` and passes the owned string directly to the single internal
`html.Html.raw_trusted` call. Both response constructors use that
conversion. A second escape would turn existing entities into visible
text. No conversion accepts strings, builder storage or prototype traces.
The [HTTP workspace](http.md) keeps the native dependencies out of the
root package. See [response framing](http-responses.md).
