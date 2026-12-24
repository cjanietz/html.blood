# Rendering untrusted data

Use `text` for strings and `insert` only for completed fragments.
There is no unchecked raw constructor. A completed document cannot be
inserted as a fragment. A successful result represents HTML for ordinary
child content. Its extracted string still needs the appropriate encoding
if another application embeds it in a different context.

## Element and attribute policies

The renderer accepts only declared names and value kinds. Text and quoted
values escape ampersands, angle brackets and both quotes. Input containing
U+0000 fails. Ordinary operations cannot write script, style, event handlers,
inline styles or embedded HTML. See [attribute rules](rendering.md).

URL checks run on the original input before quoting.

| Context | Accepted |
| --- | --- |
| All supported URL slots | Nonempty relative paths, root-relative paths, queries, fragments and HTTP or HTTPS destinations with an explicit host |
| `link` and `link_block` (anchor href) | Also nonempty mailto and tel destinations |
| `link_resource` href, `image` src, `form` action and div `hx-get` | Only the common set above |
| cite on blockquote, q, ins and del | Only the common set above |
| audio, video, source and track src, video poster | Only the common set above |

Scheme checks ignore ASCII case. The renderer rejects empty input,
ASCII whitespace, controls through U+001F, DEL, backslashes, a leading
double slash, unknown schemes and malformed first-segment prefixes.
It checks for a host after any credentials, handles bracketed hosts and
checks numeric ports against 65535. It neither trims the input nor decodes
percent escapes or HTML references. For example, `/café?q=a%20b&next=x:y`
becomes `/café?q=a%20b&amp;next=x:y` inside the quotes. An apparent entity
in `/p?x=&amp;` becomes `/p?x=&amp;amp;`.

URL lists (srcset, imagesrcset and ping) and undeclared routes such as
data and xlink:href are unavailable. The extension allowlist
cannot enable an alternate spelling for them.

This policy filters schemes and ambiguous syntax. Applications must still
validate destinations for their own purposes, including permitted hosts,
origins, credentials, redirects and request authorization. Do not rely on
it for full browser URL parsing, sanitizing existing HTML or protecting
data later executed by JavaScript.

See the [public destination tests](../tests/dsl_url_tests.blood), [URL cases](../tests/url_tests.blood), [attribute cases](../tests/attribute_tests.blood)
and [private reporting guidance](../SECURITY.md).

The application selects custom data keys. Only supply untrusted text as a
value, and treat it as untrusted again when read from the DOM. Frameworks
can interpret data attributes as instructions. The dedicated data option
reserves hx- because HTMX recognizes data-hx-* as an alternate syntax.
The four div extensions and their destination rules remain unchanged.

Destination checks also apply when supplying download, target, relation,
preload or other options. Only anchor href accepts mailto and tel. Resource
href, image and playback src and video poster keep the resource policy.
Choose trusted resource origins and appropriate referrer, opener and
cross-origin policies. The renderer quotes integrity, media and type as
literal text. It does not verify resource contents or integrity metadata.

See [form security](form-security.md) for submitter overrides, safe redisplay,
CSRF fields and upload handling.
