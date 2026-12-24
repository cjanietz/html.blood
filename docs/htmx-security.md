# Trust boundaries for HTMX

Choose routes, hosts, selectors, event names, header names, JSON keys and
configuration in application code. Escaping protects the HTML boundary.
The browser then decodes attributes and HTMX interprets them. Even a
well-formed selector can pick sensitive content. Never interpolate a
user's input into a selector, executable expression or redirect. Render
titles as text or ordinary form values. Keep password fields empty.

The [demo](../examples/htmx-application/server.blood.example) starts with
a fresh random key. The native cookie API signs a session identifier and
a separate, session-bound form token. Each mutation requires a verified
cookie and matching token, even with HX-Request or HX-Boosted. Those headers
are untrusted hints. The example uses HttpOnly, SameSite=Strict, private
no-store responses, disabled history snapshots, a 4 KiB request body cap
and a 100-byte title limit. It binds to loopback. Anyone reaching the demo
can edit the shared list. A production service also needs authentication,
per-object authorization, session expiry, HTTPS and Secure cookies.

Use fixed, trusted external scripts and control redirects. The sample
checks the local HTMX distribution by SHA-256 during preparation and use,
and includes SHA-384 integrity in the document. Pin a trusted origin in
your Content Security Policy. Generate fresh nonces per response if using
them. The source URL policy alone cannot verify content. Constant metadata
disables evaluation and swapped scripts, requests full documents on history
misses and opts in to 422 swaps. Keep error views as carefully escaped as
successful ones. No fragment needs a script.

Use [the adapter](htmx-http.md) to merge Vary for public representations.
Keep personalized pages and tokens out of shared caches and HTMX history.
See also [the rendering policy](security.md).
