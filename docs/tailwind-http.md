# Serving Tailwind CSS over Blood HTTP

The [styled HTTP example](../examples/tailwind-http) renders its page with
`html_dsl` and transfers the checked output with `html_dsl_http`. Its
`http.App` layer uses the same style configuration for both serving modes.

Use the existing pinned HTTP workspace and grants described in
[Blood HTTP integration](http.md). Add the `tw`, `tw_build`, and `tw_http`
members. Add these dependency edges to the application manifest alongside the
existing HTML and HTTP entries.

**Illustration**

```blood
Dep { name: "tw", caps: [] }
Dep { name: "tw_build", caps: [.Fs] }
Dep { name: "tw_http", caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler] }
```

The example binds to loopback and prints the URL. Run it in the qualified
Blood 0.0.26 environment with the pinned HTTP packages available in the
offline cache.

```sh
sh tests/tailwind-app.sh serve
sh tests/tailwind-app.sh serve-production
```

In development, the page links to `/assets/app.css`. Every stylesheet
request scans the configured source roots and returns fresh CSS with
`Cache-Control: no-store`. Changes to Blood markup still follow the
application's normal recompilation workflow. Scan and CSS errors return
plain-text diagnostics while the server continues to handle requests.

In production mode, the example builds the CSS once at startup and keeps the
compiled stylesheet in memory. It also writes the fingerprinted file to
`dist/`. The page links to the hashed URL and supplies the matching SRI
value. The native HTTP router handles GET and HEAD and passes conditional
requests to `tw_http.immutable_response`.

Run `sh tests/tailwind-app.sh test` to verify both modes over loopback. Run
`sh tests/tailwind-http.sh` to exercise the development route after editing
its source and to check immutable response serialization.
