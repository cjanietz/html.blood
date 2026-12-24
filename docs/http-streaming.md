# Buffered delivery and native streams

The [HTTP adapter](http.md) hands off one completed document or fragment.
A handler can still change its status and headers after a late rendering
failure. The [example](../examples/http/errors.blood.example) writes a
122,880-byte prefix into the builder before rejecting a link. The
loopback check receives only the fixed 500 fallback.

The complete render occupies memory until handoff. During serialization
the native send buffer can coexist with the representation. A capacity
hint is no output limit. Bound large application collections or paginate
them. The measurements in [performance](performance.md) do not establish
a maximum safe page size.

## Blood 0.0.20 boundaries

- The HTTP/1.1 response writer can begin a linear `ChunkWriter`. Its
  writes append framed bytes to a transmit buffer. Finish or abort the
  writer exactly once. Chunk framing alone provides no consumer demand
  signal and cannot recall bytes already sent.
- Native pull streams distinguish More, Wait, Done and Abort. An
  application owning a producer has to stop on cancellation and resume
  only when the transport permits another write. A synchronous render
  in this adapter has no disconnect callback during construction.
- The separate streaming handler interface offers `StartSse` with
  queue and write-timeout settings. Its close hook reports peer closure,
  overflow, write timeout, I/O error, normal closure or shutdown. An
  application using it must release per-connection state, cancel producers
  and respect queue bounds. SSE also has its own event encoding.

After headers go out, a later error cannot become a replacement 500.
An application delivering multiple finished fragments must choose how
to end or signal a failed sequence. Each fragment can be checked before
sending, but earlier fragments remain visible. M8 provides no incremental
builder or streaming session. These notes describe the pinned native
interfaces, without claiming live streaming or backpressure tests.
