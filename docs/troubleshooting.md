# Diagnose a failed example

Run commands from the checkout root. An intentionally rejected client
passes its check only when the expected diagnostic matches.

| Symptom | Cause and correction | Verify |
| --- | --- | --- |
| Entry-point diagnostic for main | Blood reserves main. Use `main_block` in the body. | `sh examples/run.sh homepage` |
| Mutable argument mismatch | Pass the active builder as `mut h` to a component. | `sh tests/components-rejections.sh` and `sh examples/run.sh components` |
| Use after move | Borrow with `read()` before consuming with `take()`. | `sh tests/rendering-consumer.sh` |
| InvalidContext | A full document cannot be inserted. Render a fragment instead. | `sh examples/run.sh fragments` |
| DuplicateAttribute | Two active names survived merging. Remove the legacy or default value. | `sh examples/run.sh recipes` |
| UnsafeUrl | A scheme or destination is refused. Choose an authorized local path. | `sh examples/run.sh errors` and `sh examples/run.sh navigation` |
| InvalidText | The model contains a null byte. Reject the input upstream. | `sh examples/run.sh personal` |
| Limit exceeded | Inspect the exhausted dimension. Reduce work and retry with a fresh owner. | `sh examples/run.sh recipes` |
| Missing Clock or schedule grant | Copy both the direct and transitive [HTTP grants](http.md#workspace-permissions). | `sh tests/http-rejections.sh` then `sh tests/http.sh test` |
| Nested Git selection fails | The root lies outside the nested member. Use both members from one revision. | [Workspace steps](http.md) |
| Missing standard store or unbound Option in an unchanged checkout | Start a fresh [verified session](development.md#toolchain). | `python3 -B tests/toolchain.py verify` |
| Stale lock or package cache | Keep the reviewed lock. In a fresh session run `sh tests/http.sh fetch` or `sh tests/graphql.sh fetch` for the failed graph. A local Git mirror alone is insufficient. | `sh tests/graphql.sh test` or `sh tests/http.sh test` |
| Missing runtime, browser or integrity mismatch | Prepare the pinned assets with `sh tests/htmx-browser.sh fetch`. | `sh examples/run.sh tasks` |

See [compatibility](compatibility.md) for the verified toolchain and
[checked failures](rendering-contract.md) for ownership and retry rules.
