# HTMX options

Set one request verb per element. Invalid destinations or incompatible directives reject completion. Loading the browser runtime is separate.

[Guide](../htmx-attributes.md) · [Tested client](../../tests/htmx-attributes.blood.example) · [Index](README.md)

## html_dsl.Attrs.hx_boost

Set `hx-boost` on the returned options.

`pub fn Attrs.hx_boost(move a: Attrs, on: bool) -> Attrs`

## html_dsl.Attrs.hx_confirm

Set `hx-confirm` on the returned options.

`pub fn Attrs.hx_confirm(move a: Attrs, text: str) -> Attrs`

## html_dsl.Attrs.hx_delete

Set `hx-delete` on the returned options.

`pub fn Attrs.hx_delete(move a: Attrs, url: str) -> Attrs`

## html_dsl.Attrs.hx_disable

Set `hx-disable` on the returned options.

`pub fn Attrs.hx_disable(move a: Attrs) -> Attrs`

## html_dsl.Attrs.hx_disabled_elt

Set `hx-disabled-elt` on the returned options.

`pub fn Attrs.hx_disabled_elt(move a: Attrs, selectors: [HxSelector]) -> Attrs`

## html_dsl.Attrs.hx_disinherit

Set `hx-disinherit` on the returned options.

`pub fn Attrs.hx_disinherit(move a: Attrs, options: HxInheritance) -> Attrs`

## html_dsl.Attrs.hx_encoding

Set `hx-encoding` on the returned options.

`pub fn Attrs.hx_encoding(move a: Attrs) -> Attrs`

## html_dsl.Attrs.hx_get

Set `hx-get` on the returned options.

`pub fn Attrs.hx_get(move a: Attrs, url: str) -> Attrs`

## html_dsl.Attrs.hx_headers

Set `hx-headers` on the returned options.

`pub fn Attrs.hx_headers(move a: Attrs, headers: [(str, str)]) -> Attrs`

## html_dsl.Attrs.hx_history

Set `hx-history` on the returned options.

`pub fn Attrs.hx_history(move a: Attrs, on: bool) -> Attrs`

## html_dsl.Attrs.hx_history_elt

Set `hx-history-elt` on the returned options.

`pub fn Attrs.hx_history_elt(move a: Attrs) -> Attrs`

## html_dsl.Attrs.hx_include

Set `hx-include` on the returned options.

`pub fn Attrs.hx_include(move a: Attrs, selectors: [HxSelector]) -> Attrs`

## html_dsl.Attrs.hx_indicator

Set `hx-indicator` on the returned options.

`pub fn Attrs.hx_indicator(move a: Attrs, selectors: [HxSelector]) -> Attrs`

## html_dsl.Attrs.hx_inherit

Set `hx-inherit` on the returned options.

`pub fn Attrs.hx_inherit(move a: Attrs, options: HxInheritance) -> Attrs`

## html_dsl.Attrs.hx_params

Set `hx-params` on the returned options.

`pub fn Attrs.hx_params(move a: Attrs, params: HxParams) -> Attrs`

## html_dsl.Attrs.hx_patch

Set `hx-patch` on the returned options.

`pub fn Attrs.hx_patch(move a: Attrs, url: str) -> Attrs`

## html_dsl.Attrs.hx_poll_ms

Request periodic updates in milliseconds.

`pub fn Attrs.hx_poll_ms(move a: Attrs, ms: u64) -> Attrs`

## html_dsl.Attrs.hx_post

Set `hx-post` on the returned options.

`pub fn Attrs.hx_post(move a: Attrs, url: str) -> Attrs`

## html_dsl.Attrs.hx_preserve

Set `hx-preserve` on the returned options.

`pub fn Attrs.hx_preserve(move a: Attrs) -> Attrs`

## html_dsl.Attrs.hx_prompt

Set `hx-prompt` on the returned options.

`pub fn Attrs.hx_prompt(move a: Attrs, text: str) -> Attrs`

## html_dsl.Attrs.hx_push_url

Set `hx-push-url` on the returned options.

`pub fn Attrs.hx_push_url(move a: Attrs, value: HxHistory) -> Attrs`

## html_dsl.Attrs.hx_put

Set `hx-put` on the returned options.

`pub fn Attrs.hx_put(move a: Attrs, url: str) -> Attrs`

## html_dsl.Attrs.hx_replace_url

Set `hx-replace-url` on the returned options.

`pub fn Attrs.hx_replace_url(move a: Attrs, value: HxHistory) -> Attrs`

## html_dsl.Attrs.hx_request

Set `hx-request` on the returned options.

`pub fn Attrs.hx_request(move a: Attrs, options: HxRequest) -> Attrs`

## html_dsl.Attrs.hx_select

Set `hx-select` on the returned options.

`pub fn Attrs.hx_select(move a: Attrs, css: str) -> Attrs`

## html_dsl.Attrs.hx_select_oob

Set `hx-select-oob` on the returned options.

`pub fn Attrs.hx_select_oob(move a: Attrs, regions: [HxOob]) -> Attrs`

## html_dsl.Attrs.hx_swap

Set `hx-swap` on the returned options.

`pub fn Attrs.hx_swap(move a: Attrs, mode: HxSwap) -> Attrs`

## html_dsl.Attrs.hx_swap_oob

Set `hx-swap-oob` on the returned options.

`pub fn Attrs.hx_swap_oob(move a: Attrs) -> Attrs`

## html_dsl.Attrs.hx_swap_oob_with

Configure an out-of-band swap with a target.

`pub fn Attrs.hx_swap_oob_with(move a: Attrs, mode: HxSwap, target: Option<str> = .None) -> Attrs`

## html_dsl.Attrs.hx_swap_with

Set the swap mode with modifiers.

`pub fn Attrs.hx_swap_with(move a: Attrs, options: HxSwapOptions) -> Attrs`

## html_dsl.Attrs.hx_sync

Set `hx-sync` on the returned options.

`pub fn Attrs.hx_sync(move a: Attrs, target: HxSelector, strategy: HxSync) -> Attrs`

## html_dsl.Attrs.hx_target

Set `hx-target` on the returned options.

`pub fn Attrs.hx_target(move a: Attrs, target: HxSelector) -> Attrs`

## html_dsl.Attrs.hx_trigger

Set `hx-trigger` on the returned options.

`pub fn Attrs.hx_trigger(move a: Attrs, trigger: HxTrigger) -> Attrs`

## html_dsl.Attrs.hx_triggers

Combine multiple triggers in one attribute.

`pub fn Attrs.hx_triggers(move a: Attrs, triggers: [HxTrigger]) -> Attrs`

## html_dsl.Attrs.hx_validate

Set `hx-validate` on the returned options.

`pub fn Attrs.hx_validate(move a: Attrs, on: bool) -> Attrs`

## html_dsl.Attrs.hx_vals

Set `hx-vals` on the returned options.

`pub fn Attrs.hx_vals(move a: Attrs, values: [HxPair]) -> Attrs`

## html_dsl.HxEdge

Choose one of the alternatives below.

`pub enum HxEdge`

- `Top`
- `Bottom`

## html_dsl.HxEvent

Choose one of the alternatives below.

`pub enum HxEvent`

- `Click`
- `DoubleClick`
- `Input`
- `Change`
- `Submit`
- `Focus`
- `Blur`
- `KeyDown`
- `KeyUp`
- `MouseEnter`
- `MouseLeave`
- `Load`
- `Revealed`
- `Intersect`
- `Custom(str)`

## html_dsl.HxHistory

Choose one of the alternatives below.

`pub enum HxHistory`

- `Enabled`
- `Disabled`
- `Url(str)`

## html_dsl.HxInheritance

Choose one of the alternatives below.

`pub enum HxInheritance`

- `All`
- `Names(Vec<str>)`

## html_dsl.HxOob

Supply the fields below. Defaults are shown when available.

`pub struct HxOob`

- `id: str`
- `mode: Option<HxSwap> = .None`

## html_dsl.HxPair

Supply the fields below. Defaults are shown when available.

`pub struct HxPair`

- `key: str`
- `value: HxValue`

## html_dsl.HxParams

Choose one of the alternatives below.

`pub enum HxParams`

- `All`
- `None`
- `Include(Vec<str>)`
- `Exclude(Vec<str>)`

## html_dsl.HxPosition

Supply the fields below. Defaults are shown when available.

`pub struct HxPosition`

- `edge: HxEdge`
- `target: Option<str> = .None`

## html_dsl.HxQueue

Choose one of the alternatives below.

`pub enum HxQueue`

- `First`
- `Last`
- `All`
- `None`

## html_dsl.HxRequest

Supply the fields below. Defaults are shown when available.

`pub struct HxRequest`

- `timeout_ms: Option<u64> = .None`
- `credentials: Option<bool> = .None`
- `no_headers: Option<bool> = .None`

## html_dsl.HxSelector

Choose one of the alternatives below.

`pub enum HxSelector`

- `This`
- `Id(str)`
- `Class(str)`
- `Css(str)`
- `Closest(str)`
- `Find(str)`
- `Next`
- `Previous`

## html_dsl.HxSelector.value

Serialize a valid selector.

`pub fn HxSelector.value(sel: HxSelector) -> Option<str>`

## html_dsl.HxSwap

Choose one of the alternatives below.

`pub enum HxSwap`

- `InnerHtml`
- `OuterHtml`
- `TextContent`
- `BeforeBegin`
- `AfterBegin`
- `BeforeEnd`
- `AfterEnd`
- `Delete`
- `None`

## html_dsl.HxSwap.value

Read the wire spelling of a swap mode.

`pub fn HxSwap.value(mode: HxSwap) -> str`

## html_dsl.HxSwapOptions

Supply the fields below. Defaults are shown when available.

`pub struct HxSwapOptions`

- `mode: HxSwap`
- `swap_ms: Option<u64> = .None`
- `settle_ms: Option<u64> = .None`
- `transition: Option<bool> = .None`
- `scroll: Option<HxPosition> = .None`
- `show: Option<HxPosition> = .None`
- `focus_scroll: Option<bool> = .None`
- `ignore_title: Option<bool> = .None`

## html_dsl.HxSync

Choose one of the alternatives below.

`pub enum HxSync`

- `Drop`
- `Abort`
- `Replace`
- `QueueFirst`
- `QueueLast`
- `QueueAll`

## html_dsl.HxTrigger

Supply the fields below. Defaults are shown when available.

`pub struct HxTrigger`

- `event: HxEvent`
- `once: bool = false`
- `changed: bool = false`
- `delay_ms: Option<u64> = .None`
- `throttle_ms: Option<u64> = .None`
- `consume: bool = false`
- `source: Option<str> = .None`
- `target: Option<str> = .None`
- `queue: Option<HxQueue> = .None`

## html_dsl.HxValue

Choose one of the alternatives below.

`pub enum HxValue`

- `Null`
- `Text(str)`
- `Integer(i64)`
- `Number(f64)`
- `Bool(bool)`
- `Object(Vec<HxPair>)`
- `List(Vec<HxValue>)`

## html_dsl.hx_destination

Check destination syntax for a request.

`pub fn hx_destination(url: str) -> bool`

## html_dsl.hx_event_name

Check a proposed event name.

`pub fn hx_event_name(s: str) -> bool`

## html_dsl.hx_object

Encode supported data as a JSON object.

`pub fn hx_object(pairs: [HxPair]) -> Option<str>`
