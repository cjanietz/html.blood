#!/bin/sh
. "$(dirname "$0")/dsl-client.sh"
probe=client/probe_tests.blood
cp "$root/tests/dsl-control.blood.example" "$probe"
pass_one 'dsl control'

. "$root/tests/reject-call.sh"

reject closure 'h.br { h => h.text("x") }'
reject unbound_name 'html_dsl.element(mut h, "p", []) { _ => }'
reject dot_call 'h.emit("<script>")'
reject closure 'h.title { h => h.br() }'
reject type_mismatch 'let .Ok(v) = html_dsl.fragment { _ => } else { return }; h.title(v)'
reject argument_arity_mismatch 'h.meta_charset("utf-8") { _ => }'
reject argument_arity_mismatch 'h.meta(.{ name: "x", content: "" }) { _ => }'
reject missing_struct_field 'h.link_resource(.{ href: "/site.css" })'
reject missing_struct_field 'h.link_resource(.{ rel: "stylesheet" })'
reject argument_arity_mismatch 'h.link_resource(.{ rel: "stylesheet", href: "/site.css" }) { _ => }'
reject closure 'h.hr { _ => }'
reject missing_struct_field 'h.link(html_dsl.Link {}, "go")'
reject missing_struct_field 'h.image(.{ src: "/photo" })'
reject missing_struct_field 'h.image(.{ alt: "photo" })'
reject argument_arity_mismatch 'h.image(.{ src: "/photo", alt: "" }) { _ => }'
reject type_mismatch 'h.form(.{ method: "post" }) { _ => }'
reject closure 'h.input("contact", .Email) { _ => }'
reject type_mismatch 'h.input("contact", "invalid")'
reject unknown_field 'h.input("contact", .Unknown)'
