# Form security

Use [multipart POST](../examples/upload-form.blood.example) for uploads.
The accept attribute is a picker hint. Inspect the received bytes, size,
file type and access rights on the server. Never trust a client filename.

Use the existing [resource URL policy](security.md) for action, formaction
and image sources. Restrict destinations to those the application authorizes,
even when the scheme passes. Repeat validation, authentication and authorization
on the server, including when a submitter bypasses browser constraints.

Supply a server-generated CSRF token as an ordinary hidden value. The
[security tests](../tests/form_security_tests.blood) show literal escaping.
Verify the token on the server and keep secrets out of errors and logs.
[Registration](../examples/registration-form.blood.example) redisplays the
escaped email but never copies the password. A form render failure exposes
no partial markup. A fresh render can present a safe fallback.
