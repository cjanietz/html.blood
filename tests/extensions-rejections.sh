#!/bin/sh
. "$(dirname "$0")/dsl-client.sh"
. "$root/tests/reject-call.sh"
probe=client/probe_tests.blood
cp "$root/examples/extensions-fields.blood.example" "$probe"
pass_one 'extensions fields'
reject dot_call 'h.svg { s => s.custom("user-card") { _ => } }'
reject extra_struct_field 'h.custom("user-card", .{ is: "button" }) { _ => }'
reject type_mismatch 'h.div(html_dsl.CustomOptions {}) { _ => }'
reject type_mismatch 'h.custom("user-card", html_dsl.Attrs.new()) { _ => }'
reject extra_struct_field 'h.svg(.{ groups: [] }) { _ => }'
reject extra_struct_field 'h.external_script(.{ src: "/a.js", groups: [] })'
reject missing_struct_field 'let _ = html_dsl.CustomFields { fields: [] }'
reject unknown_field 'let _ = html_dsl.CustomValue.Raw("x")'
