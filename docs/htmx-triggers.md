# Events and concurrent requests

Run `sh tests/htmx-consumer.sh search`, then repeat with `polling` and
`indicator`. Keep a labeled search field and a native submit button for
keyboard users. The [search example](../examples/htmx-search.blood.example)
waits 300 ms after the last changed input and replaces an older in-flight
request. The [polling example](../examples/htmx-polling.blood.example) uses
a positive interval in milliseconds.

Use hx_trigger for one event and hx_triggers for an ordered list. Set once,
changed, delay_ms, throttle_ms, consume, source, target and queue as needed.
A custom name starts with an ASCII letter followed by letters, digits,
colon, underscore, dot or hyphen. The polling word every is reserved.
Filters are unavailable. Source and target take one simple tag, class or ID.
An event queue accepts First, Last, All or None.

Use hx_sync for coordination across requests. Its selector excludes commas
and colons. Strategies are Drop, Abort, Replace, QueueFirst, QueueLast and
QueueAll. Provide lists to hx_indicator and hx_disabled_elt. Use an existing
status region for announcements and retain a visible focus indication.
See [all choices](../tests/htmx-attributes.blood.example).
