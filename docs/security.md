# Rendering untrusted data

Use `text` for strings and `insert` only for completed fragments.
There is no unchecked raw constructor. A completed document cannot be
inserted as a fragment. A successful result represents HTML for ordinary
child content. Its extracted string still needs the appropriate encoding
if another application embeds it in a different context.

## Internal policies for element helpers

The renderer accepts only declared names and value kinds. Text and quoted
values escape ampersands, angle brackets and both quotes. Input containing
U+0000 fails. Ordinary operations cannot write script, style, event handlers,
inline styles or embedded HTML. See [attribute rules](rendering.md).

URL checks run on the original input before quoting.

| Context | Accepted |
| --- | --- |
| All supported URL slots | Nonempty relative paths, root-relative paths, queries, fragments and HTTP or HTTPS destinations with an explicit host |
| Navigation href only | Also nonempty mailto and tel destinations |
| Image src, action, formaction and hx-get | Only the common set above |

Scheme checks ignore ASCII case. The renderer rejects empty input,
ASCII whitespace, controls through U+001F, DEL, backslashes, a leading
double slash, unknown schemes and malformed first-segment prefixes.
It checks for a host after any credentials, handles bracketed hosts and
checks numeric ports against 65535. It neither trims the input nor decodes
percent escapes or HTML references. For example, `/café?q=a%20b&next=x:y`
becomes `/café?q=a%20b&amp;next=x:y` inside the quotes. An apparent entity
in `/p?x=&amp;` becomes `/p?x=&amp;amp;`.

URL lists (srcset, imagesrcset and ping) and undeclared routes such as
poster, cite, data and xlink:href are unavailable. The extension allowlist
cannot enable an alternate spelling for them.

This policy filters schemes and ambiguous syntax. Applications must still
validate destinations for their own purposes, including permitted hosts,
origins, credentials, redirects and request authorization. Do not rely on
it for full browser URL parsing, sanitizing existing HTML or protecting
data later executed by JavaScript.

See the [URL cases](../tests/url_tests.blood), [attribute cases](../tests/attribute_tests.blood)
and [private reporting guidance](../SECURITY.md).
