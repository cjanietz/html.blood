# Forms with HTMX

Start with [multipart submission](../examples/htmx-form.blood.example).
Keep native action, method and enctype for clients without scripting. Pair
hx_encoding with multipart form data. Use hx_validate for an explicit
boolean. See [validation](../examples/htmx-validation.blood.example) and
[inline editing](../examples/htmx-inline-edit.blood.example) for an empty
password field and escaped redisplay. [Delete](../examples/htmx-delete.blood.example)
uses confirmation. Prompt and confirmation text are literal messages.

Use hx_params with All, None, Include or Exclude. Choose unique field names
without spaces, commas or reserved filter words. Use typed key/value pairs
for hx_vals, header pairs for hx_headers and a record with timeout_ms,
credentials and no_headers for hx_request. See the [public examples](../tests/htmx-attributes.blood.example).
Objects encode as JSON before HTML quoting. Never put secrets in these
attributes. Keep custom header names and request settings under application
control. Do not override HX fields or browser-managed headers.

Validate all submitted data on the server. Issue a per-session CSRF token
and check it on every mutation even if the request carries HX-Request.
A confirmation dialog, parameter filter or hidden input is no authorization.
