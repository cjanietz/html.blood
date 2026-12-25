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

## Serving HTML

Only pass a completed renderer value to the [optional adapter](http.md).
Its conversion transfers the original bytes. Calling native
`http.SafeHtml.raw_trusted` yourself bypasses the renderer's checks.
Keep any such use restricted to trusted program markup. The application
chooses Content-Security-Policy, Cache-Control, X-Content-Type-Options
(e.g. nosniff), Referrer-Policy and Vary. Include the relevant request
headers in Vary when the same URL can return multiple representations.
Use native header methods and keep private diagnostics out of error pages.

After HTTP preparation, run `sh tests/http-rejections.sh` for direct,
transitive and adapter grant checks, ownership and invalid inputs.
The [handler tests](../tests/http/handler.blood.example) distinguish
header-like body text from actual HTTP fields.

## External scripts

Only [external_script](elements.md#external-scripts) emits a script element.
Its required source passes the resource URL policy. Never let a user choose
the URL, its redirects, integrity metadata or page configuration. A valid
URL can serve executable code. Choose trusted origins, pin asset bytes and
configure CORS for cross-origin integrity checks. The browser verifies the
integrity hash and enforces CSP. Generate a fresh unpredictable nonce for
each response if the policy uses one, and pass the same value to the CSP
header and the script record. Rendering only quotes those values. Inline
code, child callbacks and arbitrary attributes remain unavailable.
## Static SVG

Use [typed SVG methods](svg.md) for inline HTML. Never treat the library as
an SVG importer or sanitizer. SVG callbacks have no raw writer, embedded HTML,
event handlers, arbitrary CSS, namespace overrides, scripts, external resources
or animation. Escaped text stays literal, including at the title and desc
integration points. Supply checked colors, lengths and local references.
Control the document base URL and verify target IDs and types. Constrain
untrusted geometry and [filter workloads](svg-filters.md) in application code.
## Custom hosts

Choose [custom element names, fields and choices](custom-elements.md) in
trusted code. Treat them as part of the application, since registering a
custom element can execute client code. Use Resource for a field that will
load a URL. Never reinterpret an escaped literal as a script, template or
URL without the corresponding downstream checks. Check any framework that
reads normal data attributes. The legacy div extension list is unchanged.

## Runtime controls

The [regression index](../tests/security.json) lists the controls for each
rendering boundary. The [conformance report](conformance.md) checks those
cases alongside isolated compiler diagnostics. The [web preset](limits.md)
is opt-in. Set separate bounds on request bodies, collections, expensive
callbacks and browser workloads. See [HTTP errors](http-errors.md) for a
bounded-render fallback.

## Security corrections

A fix restoring a documented rejection can ship as a patch. For example,
if a prohibited URL spelling were accepted, document its previous acceptance,
the corrected rejection, a permitted replacement and the regression case
in the [security index](../tests/security.json). Review the [compatibility policy](compatibility.md)
when a fix also changes supported behavior. Explain that version choice and
migration in public notes without disclosing private reports.
