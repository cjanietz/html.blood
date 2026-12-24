#!/bin/sh
. "$(dirname "$0")/dsl-client.sh"
. "$root/tests/reject-call.sh"
probe=client/probe_tests.blood
cp "$root/examples/components/card.blood.example" client/card.blood
cat > "$probe" <<'BLOOD'
namespace client
test "component controls" {
    let h = html_dsl.Builder.new()
    card(mut h, User { name: "A", bio: "" }, .{ active: true })
    badge(mut h, "B")
    h.div { h => h.text("body") }
    assert h.finish() is .Ok(v) && v.read() == "<article><h2>A</h2><small>Active</small></article><small>B</small><div>body</div>"
}
BLOOD
pass_one 'component controls'
reject type_mismatch 'card(mut h, User { name: "A", bio: "" }, .{ active: "yes" })'
reject convention_mismatch 'badge(h, "B")'
reject argument_arity_mismatch 'h.div(html_dsl.Attrs.new(), badge)'
reject closure 'let child = { mut b: html_dsl.Builder => b.text("body") }; h.div(child)'

cat >client/access.blood <<'BLOOD'
namespace client
enum Access { Denied }
fn restricted(mut h: html_dsl.Builder) fails { Access } { fail Access.Denied }
fn allowed(mut h: html_dsl.Builder) { h.p("ok") }
BLOOD
cat > "$probe" <<'BLOOD'
namespace client
test "entry controls" {
    assert html_dsl.document(allowed) is .Ok(_)
    assert html_dsl.fragment(allowed) is .Ok(_)
}
BLOOD
pass_one 'entry controls'
reject second_class_closure 'let _ = html_dsl.document(restricted)'
reject second_class_closure 'let _ = html_dsl.fragment(restricted)'
