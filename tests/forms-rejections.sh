#!/bin/sh
. "$(dirname "$0")/dsl-client.sh"
. "$root/tests/reject-call.sh"
probe=client/probe_tests.blood
cp "$root/tests/form-attributes.blood.example" "$probe"
pass_one 'forms vocabulary'
reject type_mismatch 'h.input("x", "text")'
reject argument_arity_mismatch 'h.input()'
reject closure 'h.input("x", .Radio) { _ => }'
reject type_mismatch 'h.form(.{ method: .Some("post") }) { _ => }'
reject unknown_field 'h.form(.{ enctype: .Some(.Json) }) { _ => }'
reject unknown_field 'h.form(.{ accept_charset: .Some(.Latin1) }) { _ => }'
reject missing_struct_field 'h.input("x", .Text, .{ autocomplete: .Some(.Details(.{})) })'
reject type_mismatch 'h.input("x", .Text, .{ autocomplete: .Some("email") })'
reject syntax_error 'h.input("x", .Text, .{ autocomplete: .Some(.Details(.{ field: .Name, field: .Email })) })'
reject type_mismatch 'let .Ok(v) = html_dsl.fragment { _ => } else { return }; h.textarea_with(v, .{})'
reject closure 'h.textarea_with({ _ => }, .{})'
