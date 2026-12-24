#!/bin/sh
. "$(dirname "$0")/dsl-client.sh"
. "$root/tests/reject-call.sh"
probe=client/probe_tests.blood
cp "$root/tests/svg-control.blood.example" "$probe"
pass_one 'svg control'
reject dot_call 'let .Ok(v) = html_dsl.fragment { _ => } else { return }; h.svg { s => s.insert(v) }'
reject dot_call 'h.svg { s => s.emit("<script>") }'
reject dot_call 'h.svg { s => s.div { _ => } }'
reject trait_impl 'h.svg { s => let _ = s.finish() }'
reject sealed_field_write 'h.svg { s => s.token = 0 }'
reject dot_call 'h.svg { s => s.custom("user-card") { _ => } }'
reject dot_call 'h.svg { s => s.element("script") }'
reject extra_struct_field 'h.svg(.{ xmlns: "xml" }) { _ => }'
reject extra_struct_field 'h.svg(.{ onload: "go()" }) { _ => }'
reject extra_struct_field 'h.svg(.{ style: "display:none" }) { _ => }'
reject extra_struct_field 'h.svg { s => s.use_element(.{ href: "a", xlink_href: "a" }) }'
reject type_mismatch 'h.svg(.{ attrs: [.Fill("url(https://example.org)")] }) { _ => }'
reject type_mismatch 'h.svg(.{ attrs: [.Transform([.Matrix([1.0, 0.0])])] }) { _ => }'
for name in animate animate_motion animate_transform mpath set script style foreign_object image fe_image; do
    reject dot_call "h.svg { s => s.$name() }"
done
# This diagnostic is attached to the enclosing function on Blood 0.0.20.
reject privacy_violation 'h.svg { s => if s.state is .Active(doc) { let _ = doc.finish() } }' 2
