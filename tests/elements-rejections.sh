#!/bin/sh
. "$(dirname "$0")/dsl-client.sh"
. "$root/tests/reject-call.sh"
probe=client/probe_tests.blood
cp "$root/tests/element-forms.blood.example" "$probe"
pass_one 'elements forms'

reject closure 'h.wbr { _ => }'
reject type_mismatch 'h.bdo("rtl", "text")'
reject argument_arity_mismatch 'h.bdo()'
reject argument_arity_mismatch 'h.data("x")'
reject closure 'h.col { _ => }'
reject closure 'h.colgroup_span(2) { _ => }'
reject type_mismatch 'h.th("x", .{ scope: "row" })'
reject extra_struct_field 'h.td("x", .{ scope: .Some(.Row) })'
reject type_mismatch 'h.template("<b>raw</b>") { _ => }'
reject missing_struct_field 'h.source(.{ type: .Some("video/mp4") })'
reject missing_struct_field 'h.track(.{ kind: .Captions })'
reject missing_struct_field 'h.track(.{ src: "/s" })'
reject type_mismatch 'h.track(.{ src: "/s", kind: "text" })'
reject argument_arity_mismatch 'h.track(.{ src: "/s", kind: .Captions }) { _ => }'
reject argument_arity_mismatch 'h.source(.{ src: "/s" }) { _ => }'
reject missing_struct_field 'h.optgroup(.{ disabled: true }) { _ => }'
reject closure 'h.option { _ => }'
reject closure 'h.textarea { _ => }'
reject type_mismatch 'let .Ok(v) = html_dsl.fragment { _ => } else { return }; h.textarea(v)'
reject type_mismatch 'let .Ok(v) = html_dsl.fragment { _ => } else { return }; h.option(v)'
reject missing_struct_field 'h.meter(.{ max: .Some(10) })'
for tag in area map picture selectedcontent base embed iframe noscript object script style; do
    reject dot_call "h.$tag()"
done
reject closure 'h.button { _ => }'
reject closure 'h.label("input") { _ => }'
reject type_mismatch 'let .Ok(v) = html_dsl.fragment { _ => } else { return }; h.button(v)'
reject type_mismatch 'let .Ok(v) = html_dsl.fragment { _ => } else { return }; h.label("a", v)'
