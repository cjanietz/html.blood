# Media markup

Run `sh tests/elements-consumer.sh media` for the
[video and captions example](../examples/media.blood.example).
Audio and Video accept optional src and boolean controls. Video also accepts
poster. For a single URL use src. For alternative resources omit the parent
src and supply child sources with required src and optional type. The caller
owns media types and source placement. This source helper is for audio and
video. Picture needs its own responsive candidate validation.

Track requires src and kind. Choose Subtitles, Captions, Descriptions,
Chapters or Metadata. Subtitles require a nonempty srclang. An explicit
label must be nonempty. Use `default: true` for the default track. Choose
appropriate language tags and compatible defaults for the group yourself.
Source and track have no children. See [URL checks](security.md).

Canvas accepts optional unsigned width and height, including zero.
Use its final callback for ordinary escaped fallback text or components.
These helpers perform no network requests and provide no player or scripts.

For playback, set preload to `.Some(.None)`, `.Some(.Metadata)` or
`.Some(.Auto)`. An outer `.None` omits preload entirely. After controls
and preload, the flags muted, `r#loop` and autoplay emit bare names only
when true. Blood reserves loop. Video adds unsigned width and height and
the playsinline flag, in that order. For example,
`h.video(.{ preload: .Some(.Metadata), muted: true, playsinline: true }) { _ => }`
emits `<video preload="metadata" muted playsinline></video>`.
