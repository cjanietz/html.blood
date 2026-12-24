#!/bin/sh
. "$(dirname "$0")/dsl-client.sh"
. "$root/tests/reject-call.sh"
probe=client/probe_tests.blood
cp "$root/tests/htmx-attributes.blood.example" "$probe"
pass_one 'htmx vocabulary'
reject dot_call 'h.script()'
reject missing_struct_field 'h.external_script(.{ deferred: true })'
reject argument_arity_mismatch 'h.external_script(.{ src: "/app.js" }, "run()")'
reject argument_arity_mismatch 'h.external_script(.{ src: "/app.js" }) { _ => }'
reject extra_struct_field 'h.external_script(.{ src: "/app.js", onload: "run()" })'
reject extra_struct_field 'h.external_script(.{ src: "/app.js", attrs: .id("x") })'
reject type_mismatch 'h.div(html_dsl.Attrs.new().hx_swap("bad")) { _ => }'
reject type_mismatch 'h.div(html_dsl.Attrs.new().hx_select(html_dsl.HxSelector.Next)) { _ => }'
reject argument_arity_mismatch 'h.div(html_dsl.Attrs.new().hx_poll_ms(5, true)) { _ => }'
reject type_mismatch 'h.div(html_dsl.Attrs.new().hx_trigger("click")) { _ => }'
reject type_mismatch 'h.div(html_dsl.Attrs.new().hx_vals("js:bad")) { _ => }'
reject type_mismatch 'h.div(html_dsl.Attrs.new().hx_headers("javascript:bad")) { _ => }'
reject type_mismatch 'h.div(html_dsl.Attrs.new().hx_request("js:bad")) { _ => }'
