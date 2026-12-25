# Native HTTP adapter

Use the prepared workspace and its explicit HTTP grants. Convert completed values before sending headers. Check HTMX metadata and directive results independently.

[Guide](../http.md) · [Tested client](../../tests/http/response.blood.example) · [Index](README.md)

## html_dsl_http.HxError

Choose one of the alternatives below.

`pub enum HxError`

- `InvalidRequest`
- `Duplicate`
- `InvalidHeader`
- `Conflict`
- `UnsafeUrl`

## html_dsl_http.HxHeader

Choose one of the alternatives below.

`pub enum HxHeader`

- `Location(str)`
- `Redirect(str)`
- `Push(Option<str>)`
- `Replace(Option<str>)`
- `Refresh`
- `Reswap(html_dsl.HxSwap)`
- `Retarget(html_dsl.HxSelector)`
- `Reselect(str)`
- `Trigger(Vec<html_dsl.HxPair>)`
- `AfterSettle(Vec<html_dsl.HxPair>)`
- `AfterSwap(Vec<html_dsl.HxPair>)`

## html_dsl_http.HxMetadata

Supply the fields below. Defaults are shown when available.

`pub struct HxMetadata`

- `requested: Option<bool> = .None`
- `boosted: Option<bool> = .None`
- `restore: Option<bool> = .None`
- `current_url: Option<str> = .None`
- `prompt: Option<str> = .None`
- `target: Option<str> = .None`
- `trigger: Option<str> = .None`
- `trigger_name: Option<str> = .None`

## html_dsl_http.inspect_hx

Read and validate request metadata.

`pub fn inspect_hx(head: http.RequestHead, rx: [u8]) -> Result<HxMetadata, HxError>`

## html_dsl_http.into_safe_html

Transfer the bytes to the native safe HTML type without another escape.

`pub fn into_safe_html(move html: html_dsl.Html) -> http.SafeHtml`

## html_dsl_http.ok

Transfer a completed body into a 200 response.

`pub fn ok(move html: html_dsl.Html) -> http.Response`

## html_dsl_http.response

Transfer a completed body with the given status.

`pub fn response(status: u16, move html: html_dsl.Html) -> http.Response`

## html_dsl_http.vary_hx

Include representation selectors in Vary.

`pub fn vary_hx(move r: http.Response) -> http.Response`

## html_dsl_http.wants_fragment

Decide whether the request can receive a fragment.

`pub fn wants_fragment(metadata: Result<HxMetadata, HxError>) -> bool`

## html_dsl_http.with_hx

Apply checked response directives.

`pub fn with_hx(move r: http.Response, directives: [HxHeader]) -> Result<http.Response, HxError>`
