#!/bin/sh
. "$(dirname "$0")/dsl-client.sh"
cp "$root/examples/limits.blood.example" client/limits_tests.blood
pass_one 'limits client'
pass_one 'limit ownership'
pass_one 'limit preset'
