#!/bin/sh
set -eu
case "${1:-all}" in all|blog|personal|recipes) ;; *) exit 2 ;; esac
for story in personal blog recipes; do
    if test "${1:-all}" != all && test "$1" != "$story"; then continue; fi
    (
        . "$(dirname "$0")/dsl-client.sh"
        cp "$root/examples/$story.blood.example" client/story_tests.blood
        pass_one "story $story"
    )
done
