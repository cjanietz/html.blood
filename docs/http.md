# Optional Blood HTTP adapter

Use Blood 0.0.20 with its matching standard store, Clang 16+, Python 3.9+
and a POSIX shell. Use one checkout for the renderer and adapter. From its
root run the following commands in order.

```sh
sh tests/consumer.sh
sh tests/http.sh fetch
sh tests/http.sh test
```

The first command needs no HTTP packages. Fetch prepares the ignored
`.blood/http/pkgs` cache from the [HTTP fixture lock](../tests/http/package.lock).
The last command checks a temporary workspace offline, apart from local
loopback traffic. It compares the regenerated lock with the recorded bytes.
An intentional dependency update uses `sh tests/http.sh lock` followed by
review of that lock and a new fetch. Never use lock regeneration to hide
an unexplained difference.

## Workspace permissions

The [client manifest](../tests/http/package.blood.example) and
[workspace grants](../tests/http/workspace.blood.example) are the tested
templates. Copy root Blood files into the html_dsl member, http/*.blood
into html_dsl_http and application files into client. Use the same revision
for both members and put the fixture lock at the workspace root.

| Edge | Capabilities |
| --- | --- |
| Client and adapter to html_dsl | None |
| Client to html_dsl_http | Clock, Fs, Net, Process, Random, Scheduler |
| Client and adapter to native http | Clock, Fs, Net, Process, Random, Scheduler |
| http to schedule | Clock |
| http to tls | Fs |
| http to tls.io | Fs, Net |

The compiler checks package edges even for an in-memory response. A
missing Clock grant on the direct HTTP or adapter edge prevents the
client from running. Missing schedule authorization prevents resolution.
Keep the listener and request handling in the application.

## Installation evidence

Blood 0.0.20 installed the root package from a disposable local Git
repository at a pinned revision as the sole dependency, `html_dsl`
at development version 0.1.0. The independent homepage test passed and the offline lock matched.
For 1.0.0 use the [reviewed checkout](installation.md#install-from-github)
for both workspace members. Run the same preparation and tests above.
Check success and safe error responses, then run `sh tests/http-rejections.sh`
and `sh tests/htmx-http.sh` to verify permissions and teardown.

Selecting `--path=http` separately failed. With local transitive Git
dependencies enabled only for the disposable probe, Blood requested
a root workspace. A second disposable probe naming both members then
reported that the workspace dependency html_dsl must resolve to a
subdirectory inside the fetched repository. The core is at the root.
Use the workspace layout above. The [workspace helper](../tests/http/workspace.sh)
shows the exact copies. No local-Git override is needed to run it.

See [responses](http-responses.md), [errors](http-errors.md) and
[the runnable server](http-server.md).
