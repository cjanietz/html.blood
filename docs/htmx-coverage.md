# HTMX 2.0.11 coverage

See [reference and refresh procedure](../tools/README.md#htmx-2011). Inheritance describes runtime behavior. The renderer never copies options onto descendants.

| Group | Name | Status | Inherited | API | Policy | Evidence |
|---|---|---|---|---|---|---|
| attributes | `hx-get` | supported | no | `hx_get` | Checked resource URL, one verb per element | [client](../tests/htmx-attributes.blood.example) |
| attributes | `hx-post` | supported | no | `hx_post` | Checked resource URL, one verb per element | [client](../tests/htmx-attributes.blood.example) |
| attributes | `hx-on*` | unsupported | no | `-` | Inline handlers prohibited | - |
| attributes | `hx-push-url` | supported | yes | `hx_push_url` | Typed options only | [client](../tests/htmx-attributes.blood.example) |
| attributes | `hx-select` | restricted | yes | `hx_select` | Application CSS only | [client](../tests/htmx-attributes.blood.example) |
| attributes | `hx-select-oob` | supported | yes | `hx_select_oob` | Typed options only | [client](../tests/htmx-attributes.blood.example) |
| attributes | `hx-swap` | supported | yes | `hx_swap`, `hx_swap_with` | Nine modes plus ordered typed modifiers | [client](../tests/htmx-attributes.blood.example) |
| attributes | `hx-swap-oob` | supported | no | `hx_swap_oob`, `hx_swap_oob_with` | Typed options only | [client](../tests/htmx-attributes.blood.example) |
| attributes | `hx-partial` | deferred | special | `-` | Special element, outside attribute API | - |
| attributes | `hx-target` | restricted | yes | `hx_target` | Structured traversal or trusted CSS | [client](../tests/htmx-attributes.blood.example) |
| attributes | `hx-trigger` | restricted | no | `hx_trigger`, `hx_triggers`, `hx_poll_ms` | Structured events or polling, no filters | [client](../tests/htmx-attributes.blood.example) |
| attributes | `hx-vals` | restricted | yes | `hx_vals` | Structured JSON only | [client](../tests/htmx-attributes.blood.example) |
| attributes-additional | `hx-boost` | supported | yes | `hx_boost` | Typed options only | [client](../tests/htmx-attributes.blood.example) |
| attributes-additional | `hx-confirm` | supported | yes | `hx_confirm` | Typed options only | [client](../tests/htmx-attributes.blood.example) |
| attributes-additional | `hx-delete` | supported | no | `hx_delete` | Checked resource URL, one verb per element | [client](../tests/htmx-attributes.blood.example) |
| attributes-additional | `hx-disable` | supported | special | `hx_disable` | Typed options only | [client](../tests/htmx-attributes.blood.example) |
| attributes-additional | `hx-disabled-elt` | supported | yes | `hx_disabled_elt` | Typed options only | [client](../tests/htmx-attributes.blood.example) |
| attributes-additional | `hx-disinherit` | supported | special | `hx_disinherit` | Typed options only | [client](../tests/htmx-attributes.blood.example) |
| attributes-additional | `hx-encoding` | supported | yes | `hx_encoding` | Typed options only | [client](../tests/htmx-attributes.blood.example) |
| attributes-additional | `hx-ext` | deferred | yes | `-` | Third-party extensions | - |
| attributes-additional | `hx-headers` | restricted | yes | `hx_headers` | Checked field pairs, no expressions | [client](../tests/htmx-attributes.blood.example) |
| attributes-additional | `hx-history` | supported | special | `hx_history` | Typed options only | [client](../tests/htmx-attributes.blood.example) |
| attributes-additional | `hx-history-elt` | supported | no | `hx_history_elt` | Typed options only | [client](../tests/htmx-attributes.blood.example) |
| attributes-additional | `hx-include` | restricted | yes | `hx_include` | Nonempty selector list | [client](../tests/htmx-attributes.blood.example) |
| attributes-additional | `hx-indicator` | supported | yes | `hx_indicator` | Typed options only | [client](../tests/htmx-attributes.blood.example) |
| attributes-additional | `hx-inherit` | supported | special | `hx_inherit` | Typed options only | [client](../tests/htmx-attributes.blood.example) |
| attributes-additional | `hx-params` | supported | yes | `hx_params` | Typed options only | [client](../tests/htmx-attributes.blood.example) |
| attributes-additional | `hx-patch` | supported | no | `hx_patch` | Checked resource URL, one verb per element | [client](../tests/htmx-attributes.blood.example) |
| attributes-additional | `hx-preserve` | supported | no | `hx_preserve` | Typed options only | [client](../tests/htmx-attributes.blood.example) |
| attributes-additional | `hx-prompt` | supported | yes | `hx_prompt` | Typed options only | [client](../tests/htmx-attributes.blood.example) |
| attributes-additional | `hx-put` | supported | no | `hx_put` | Checked resource URL, one verb per element | [client](../tests/htmx-attributes.blood.example) |
| attributes-additional | `hx-replace-url` | supported | yes | `hx_replace_url` | Typed options only | [client](../tests/htmx-attributes.blood.example) |
| attributes-additional | `hx-request` | restricted | yes | `hx_request` | Timeout, credentials, noHeaders only | [client](../tests/htmx-attributes.blood.example) |
| attributes-additional | `hx-sync` | restricted | yes | `hx_sync` | One target without colon or comma and one strategy | [client](../tests/htmx-attributes.blood.example) |
| attributes-additional | `hx-validate` | supported | no | `hx_validate` | Typed options only | [client](../tests/htmx-attributes.blood.example) |
| attributes-additional | `hx-vars` | deprecated | yes | `-` | Use structured hx-vals | - |
| request_headers | `HX-Boosted` | supported | - | `inspect_hx` | Untrusted optional field | [client](../tests/htmx/http.blood.example) |
| request_headers | `HX-Current-URL` | supported | - | `inspect_hx` | Untrusted optional field | [client](../tests/htmx/http.blood.example) |
| request_headers | `HX-History-Restore-Request` | supported | - | `inspect_hx` | Untrusted optional field | [client](../tests/htmx/http.blood.example) |
| request_headers | `HX-Prompt` | supported | - | `inspect_hx` | Untrusted optional field | [client](../tests/htmx/http.blood.example) |
| request_headers | `HX-Request` | supported | - | `inspect_hx` | Untrusted optional field | [client](../tests/htmx/http.blood.example) |
| request_headers | `HX-Target` | supported | - | `inspect_hx` | Untrusted optional field | [client](../tests/htmx/http.blood.example) |
| request_headers | `HX-Trigger-Name` | supported | - | `inspect_hx` | Untrusted optional field | [client](../tests/htmx/http.blood.example) |
| request_headers | `HX-Trigger` | supported | - | `inspect_hx` | Untrusted optional field | [client](../tests/htmx/http.blood.example) |
| response_headers | `HX-Location` | restricted | - | `with_hx` | URL only | [client](../tests/htmx/http.blood.example) |
| response_headers | `HX-Push-Url` | supported | - | `with_hx` | Checked HTTP header | [client](../tests/htmx/http.blood.example) |
| response_headers | `HX-Redirect` | supported | - | `with_hx` | Checked HTTP header | [client](../tests/htmx/http.blood.example) |
| response_headers | `HX-Refresh` | supported | - | `with_hx` | Checked HTTP header | [client](../tests/htmx/http.blood.example) |
| response_headers | `HX-Replace-Url` | supported | - | `with_hx` | Checked HTTP header | [client](../tests/htmx/http.blood.example) |
| response_headers | `HX-Reswap` | supported | - | `with_hx` | Checked HTTP header | [client](../tests/htmx/http.blood.example) |
| response_headers | `HX-Retarget` | supported | - | `with_hx` | Checked HTTP header | [client](../tests/htmx/http.blood.example) |
| response_headers | `HX-Reselect` | supported | - | `with_hx` | Checked HTTP header | [client](../tests/htmx/http.blood.example) |
| response_headers | `HX-Trigger` | supported | - | `with_hx` | Checked HTTP header | [client](../tests/htmx/http.blood.example) |
| response_headers | `HX-Trigger-After-Settle` | supported | - | `with_hx` | Checked HTTP header | [client](../tests/htmx/http.blood.example) |
| response_headers | `HX-Trigger-After-Swap` | supported | - | `with_hx` | Checked HTTP header | [client](../tests/htmx/http.blood.example) |
