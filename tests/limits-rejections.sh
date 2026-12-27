#!/bin/sh
. "$(dirname "$0")/dsl-client.sh"
. "$root/tests/reject-call.sh"
probe=client/probe_tests.blood
cp "$root/examples/limits.blood.example" "$probe"
pass_one 'limits client'
make='let owner = html_dsl.LimitedBuilder.new(.web())'
reject sealed_field_read "$make; if owner.state is .Active(x) { let _ = x.finish() }" 4
reject use_after_move "$make; let _ = owner.finish(); owner.render { _ => }"
reject sealed_field_write 'h.limits = .None'
