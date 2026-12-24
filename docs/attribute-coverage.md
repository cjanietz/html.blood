# Attribute coverage

HTML covers 237 distinct names across 386 contexts.
Of these, 109 names are supported in 202 contexts.
The API also supports 47 ARIA attributes and 81 role values.

See [sources and counting](../tools/README.md), [options](attributes.md) and [security](security.md).
Each HTML row is one name and context. A star covers calls accepting shared options.
The document root accepts a subset. The role and aria contexts cover typed choices.
Custom denotes form-associated custom elements. The legacy div extensions are counted separately
and consist of data-id, aria-label, hx-get and hx-target.
See the [attribute assertions](../tests/attribute-forms.blood.example) and
[form assertions](../tests/form-attributes.blood.example) for evidence keys.

| Context | Name | Status | Call | Value | Presence | Policy or reason | Evidence |
|---|---|---|---|---|---|---|---|
| `th` | `abbr` | `supported` | `abbr` | `text` | `omit if absent` | `escape, reject null` | `th/abbr` |
| `input` | `accept` | `supported` | `accept` | `Accept` | `omit if absent` | `nonempty distinct list` | `input/accept` |
| `form` | `accept-charset` | `supported` | `accept_charset` | `FormCharset` | `omit if absent` | `UTF-8 only` | `form/accept-charset` |
| `*` | `accesskey` | `supported` | `accesskey` | `tokens` | `omit if absent` | `validate members` | `html/accesskey` |
| `form` | `action` | `supported` | `action` | `resource URL` | `omit if absent` | `resource URL` | `form/action` |
| `iframe` | `allow` | `restricted` | `-` | `-` | `-` | `Restricted element` | `-` |
| `iframe` | `allowfullscreen` | `restricted` | `-` | `-` | `-` | `Restricted element` | `-` |
| `input` | `alpha` | `supported` | `alpha` | `presence` | `omit false` | `color only` | `input/alpha` |
| `area` | `alt` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `img` | `alt` | `supported` | `alt` | `text` | `required on variant` | `escape, reject null` | `img/alt` |
| `input` | `alt` | `supported` | `alt` | `text` | `omit if absent` | `image only, nonempty and required` | `input/alt` |
| `link` | `as` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `script` | `async` | `supported` | `asynchronous` | `bool` | `omit if false` | `external script only` | `script/async` |
| `*` | `autocapitalize` | `supported` | `autocapitalize` | `Capitalization` | `omit if absent` | `declared tokens` | `html/autocapitalize` |
| `form` | `autocomplete` | `supported` | `autocomplete` | `FormAutocomplete` | `omit if absent` | `on or off` | `form/autocomplete` |
| `input` | `autocomplete` | `supported` | `autocomplete` | `Autocomplete` | `omit if absent` | `applicable states, details only on hidden` | `input/autocomplete` |
| `select` | `autocomplete` | `supported` | `autocomplete` | `Autocomplete` | `omit if absent` | `checked tokens` | `select/autocomplete` |
| `textarea` | `autocomplete` | `supported` | `autocomplete` | `Autocomplete` | `omit if absent` | `checked tokens` | `textarea/autocomplete` |
| `*` | `autocorrect` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `*` | `autofocus` | `supported` | `autofocus` | `presence` | `omit false` | `bare name` | `html/autofocus` |
| `audio` | `autoplay` | `supported` | `autoplay` | `presence` | `omit false` | `bare name` | `audio/autoplay` |
| `video` | `autoplay` | `supported` | `autoplay` | `presence` | `omit false` | `bare name` | `video/autoplay` |
| `link` | `blocking` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `script` | `blocking` | `restricted` | `-` | `-` | `-` | `Outside the source-only script API` | `-` |
| `style` | `blocking` | `restricted` | `-` | `-` | `-` | `Restricted element` | `-` |
| `meta` | `charset` | `supported` | `meta_charset` | `text` | `required on variant` | `UTF-8 only` | `meta/charset` |
| `input` | `checked` | `supported` | `checked` | `presence` | `omit false` | `applicable input states only` | `input/checked` |
| `blockquote` | `cite` | `supported` | `cite` | `resource URL` | `omit if absent` | `resource URL` | `blockquote/cite` |
| `del` | `cite` | `supported` | `cite` | `resource URL` | `omit if absent` | `resource URL` | `del/cite` |
| `ins` | `cite` | `supported` | `cite` | `resource URL` | `omit if absent` | `resource URL` | `ins/cite` |
| `q` | `cite` | `supported` | `cite` | `resource URL` | `omit if absent` | `resource URL` | `q/cite` |
| `*` | `class` | `supported` | `add_class` | `text` | `omit if absent` | `escape, reject null` | `html/class` |
| `dialog` | `closedby` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `link` | `color` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `input` | `colorspace` | `supported` | `colorspace` | `ColorSpace` | `omit if absent` | `color only` | `input/colorspace` |
| `textarea` | `cols` | `supported` | `cols` | `unsigned` | `omit if absent` | `positive` | `textarea/cols` |
| `td` | `colspan` | `supported` | `colspan` | `unsigned` | `omit if absent` | `1 through 1000` | `td/colspan` |
| `th` | `colspan` | `supported` | `colspan` | `unsigned` | `omit if absent` | `1 through 1000` | `th/colspan` |
| `button` | `command` | `supported` | `command` | `Command` | `omit if absent` | `paired target, no overrides` | `button/command` |
| `button` | `commandfor` | `supported` | `commandfor` | `ID` | `omit if absent` | `paired command` | `button/commandfor` |
| `meta` | `content` | `supported` | `content` | `text` | `required on variant` | `escape, reject null` | `meta/content` |
| `*` | `contenteditable` | `supported` | `contenteditable` | `Editing` | `omit if absent` | `declared tokens` | `html/contenteditable` |
| `audio` | `controls` | `supported` | `controls` | `presence` | `omit false` | `bare name` | `audio/controls` |
| `img` | `controls` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `video` | `controls` | `supported` | `controls` | `presence` | `omit false` | `bare name` | `video/controls` |
| `area` | `coords` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `audio` | `crossorigin` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `img` | `crossorigin` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `link` | `crossorigin` | `supported` | `crossorigin` | `CrossOrigin` | `omit if absent` | `declared tokens` | `link/crossorigin` |
| `script` | `crossorigin` | `supported` | `crossorigin` | `CrossOrigin` | `omit if absent` | `external script only` | `script/crossorigin` |
| `video` | `crossorigin` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `*` | `customelementregistry` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `object` | `data` | `restricted` | `-` | `-` | `-` | `Restricted element` | `-` |
| `*` | `data-*` | `supported` | `data` | `checked suffix` | `omit if absent` | `reserve hx-` | `html/data-*` |
| `del` | `datetime` | `supported` | `datetime` | `text` | `omit if absent` | `checked date` | `del/datetime` |
| `ins` | `datetime` | `supported` | `datetime` | `text` | `omit if absent` | `checked date` | `ins/datetime` |
| `time` | `datetime` | `supported` | `datetime` | `text` | `omit if absent` | `checked date` | `time/datetime` |
| `img` | `decoding` | `supported` | `decoding` | `Decoding` | `omit if absent` | `declared tokens` | `img/decoding` |
| `track` | `default` | `supported` | `default` | `presence` | `omit false` | `bare name` | `track/default` |
| `script` | `defer` | `supported` | `deferred` | `bool` | `omit if false` | `external script only` | `script/defer` |
| `*` | `dir` | `supported` | `dir` | `TextDirection` | `omit if absent` | `declared tokens` | `html/dir` |
| `bdo` | `dir` | `supported` | `direction` | `Direction` | `required on variant` | `declared tokens` | `bdo/dir` |
| `input` | `dirname` | `supported` | `dirname` | `text` | `omit if absent` | `nonempty` | `input/dirname` |
| `textarea` | `dirname` | `supported` | `dirname` | `text` | `omit if absent` | `nonempty` | `textarea/dirname` |
| `button` | `disabled` | `supported` | `disabled` | `presence` | `omit false` | `bare name` | `button/disabled` |
| `custom` | `disabled` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `fieldset` | `disabled` | `supported` | `disabled` | `presence` | `omit false` | `bare name` | `fieldset/disabled` |
| `input` | `disabled` | `supported` | `disabled` | `presence` | `omit false` | `bare name` | `input/disabled` |
| `link` | `disabled` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `optgroup` | `disabled` | `supported` | `disabled` | `presence` | `omit false` | `bare name` | `optgroup/disabled` |
| `option` | `disabled` | `supported` | `disabled` | `presence` | `omit false` | `bare name` | `option/disabled` |
| `select` | `disabled` | `supported` | `disabled` | `presence` | `omit false` | `bare name` | `select/disabled` |
| `textarea` | `disabled` | `supported` | `disabled` | `presence` | `omit false` | `bare name` | `textarea/disabled` |
| `a` | `download` | `supported` | `download` | `Download` | `omit, bare or quoted` | `escape filename, reject null` | `a/download` |
| `area` | `download` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `*` | `draggable` | `supported` | `draggable` | `bool` | `omit if absent` | `true or false` | `html/draggable` |
| `form` | `enctype` | `supported` | `enctype` | `FormEncoding` | `omit if absent` | `declared tokens` | `form/enctype` |
| `*` | `enterkeyhint` | `supported` | `enterkeyhint` | `EnterKeyHint` | `omit if absent` | `declared tokens` | `html/enterkeyhint` |
| `img` | `fetchpriority` | `supported` | `fetchpriority` | `FetchPriority` | `omit if absent` | `declared tokens` | `img/fetchpriority` |
| `link` | `fetchpriority` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `script` | `fetchpriority` | `restricted` | `-` | `-` | `-` | `Outside the source-only script API` | `-` |
| `label` | `for` | `supported` | `label` | `text` | `required on variant` | `escape, reject null` | `label/for` |
| `output` | `for` | `supported` | `for` | `IDs` | `omit if absent` | `ordered distinct references` | `output/for` |
| `template` | `for` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `button` | `form` | `supported` | `form` | `ID` | `omit if absent` | `single owner ID` | `button/form` |
| `custom` | `form` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `fieldset` | `form` | `supported` | `form` | `ID` | `omit if absent` | `single owner ID` | `fieldset/form` |
| `input` | `form` | `supported` | `form` | `ID` | `omit if absent` | `single owner ID` | `input/form` |
| `object` | `form` | `restricted` | `-` | `-` | `-` | `Restricted element` | `-` |
| `output` | `form` | `supported` | `form` | `ID` | `omit if absent` | `single owner ID` | `output/form` |
| `select` | `form` | `supported` | `form` | `ID` | `omit if absent` | `single owner ID` | `select/form` |
| `textarea` | `form` | `supported` | `form` | `ID` | `omit if absent` | `single owner ID` | `textarea/form` |
| `button` | `formaction` | `supported` | `formaction` | `resource URL` | `omit if absent` | `submitter only` | `button/formaction` |
| `input` | `formaction` | `supported` | `formaction` | `resource URL` | `omit if absent` | `submitter only` | `input/formaction` |
| `button` | `formenctype` | `supported` | `formenctype` | `FormEncoding` | `omit if absent` | `submitter only` | `button/formenctype` |
| `input` | `formenctype` | `supported` | `formenctype` | `FormEncoding` | `omit if absent` | `submitter only` | `input/formenctype` |
| `button` | `formmethod` | `supported` | `formmethod` | `FormMethod` | `omit if absent` | `submitter only` | `button/formmethod` |
| `input` | `formmethod` | `supported` | `formmethod` | `FormMethod` | `omit if absent` | `submitter only` | `input/formmethod` |
| `button` | `formnovalidate` | `supported` | `formnovalidate` | `presence` | `omit false` | `submitter only` | `button/formnovalidate` |
| `input` | `formnovalidate` | `supported` | `formnovalidate` | `presence` | `omit false` | `submitter only` | `input/formnovalidate` |
| `button` | `formtarget` | `supported` | `formtarget` | `Target` | `omit if absent` | `submitter only` | `button/formtarget` |
| `input` | `formtarget` | `supported` | `formtarget` | `Target` | `omit if absent` | `submitter only` | `input/formtarget` |
| `td` | `headers` | `supported` | `headers` | `ordered tokens` | `omit if absent` | `nonempty list, no blank members, whitespace or nulls` | `td/headers` |
| `th` | `headers` | `supported` | `headers` | `ordered tokens` | `omit if absent` | `nonempty list, no blank members, whitespace or nulls` | `th/headers` |
| `*` | `headingoffset` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `*` | `headingreset` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `canvas` | `height` | `supported` | `height` | `unsigned` | `omit if absent` | `unsigned` | `canvas/height` |
| `embed` | `height` | `restricted` | `-` | `-` | `-` | `Restricted element` | `-` |
| `iframe` | `height` | `restricted` | `-` | `-` | `-` | `Restricted element` | `-` |
| `img` | `height` | `supported` | `height` | `unsigned` | `omit if absent` | `unsigned` | `img/height` |
| `input` | `height` | `supported` | `height` | `unsigned` | `omit if absent` | `image only` | `input/height` |
| `object` | `height` | `restricted` | `-` | `-` | `-` | `Restricted element` | `-` |
| `source` | `height` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `video` | `height` | `supported` | `height` | `unsigned` | `omit if absent` | `unsigned` | `video/height` |
| `*` | `hidden` | `supported` | `hidden` | `flag or until-found` | `omit false` | `bare or until-found` | `html/hidden` |
| `meter` | `high` | `supported` | `high` | `signed` | `omit if absent` | `within meter bounds, low at most high` | `meter/high` |
| `a` | `href` | `supported` | `href` | `navigation URL` | `required on variant` | `navigation URL` | `a/href` |
| `area` | `href` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `base` | `href` | `restricted` | `-` | `-` | `-` | `Restricted element` | `-` |
| `link` | `href` | `supported` | `href` | `resource URL` | `required on variant` | `resource URL` | `link/href` |
| `a` | `hreflang` | `supported` | `hreflang` | `text` | `omit if absent` | `escape, reject null` | `a/hreflang` |
| `link` | `hreflang` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `meta` | `http-equiv` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `*` | `id` | `supported` | `id` | `text` | `omit if absent` | `escape, reject null` | `html/id` |
| `link` | `imagesizes` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `link` | `imagesrcset` | `restricted` | `-` | `-` | `-` | `Needs URL list validation` | `-` |
| `*` | `inert` | `supported` | `inert` | `presence` | `omit false` | `bare name` | `html/inert` |
| `*` | `inputmode` | `supported` | `inputmode` | `InputMode` | `omit if absent` | `declared tokens` | `html/inputmode` |
| `link` | `integrity` | `supported` | `integrity` | `text` | `omit if absent` | `escape, reject null` | `link/integrity` |
| `script` | `integrity` | `supported` | `integrity` | `str` | `omit if absent` | `external script only` | `script/integrity` |
| `*` | `is` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `img` | `ismap` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `*` | `itemid` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `*` | `itemprop` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `*` | `itemref` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `*` | `itemscope` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `*` | `itemtype` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `track` | `kind` | `supported` | `kind` | `TrackKind` | `required on variant` | `declared tokens` | `track/kind` |
| `optgroup` | `label` | `supported` | `label` | `text` | `required on variant` | `nonempty, escape, reject null` | `optgroup/label` |
| `option` | `label` | `supported` | `label` | `text` | `omit if absent` | `nonempty` | `option/label` |
| `track` | `label` | `supported` | `label` | `text` | `omit if absent` | `nonempty, escape, reject null` | `track/label` |
| `*` | `lang` | `supported` | `lang` | `text` | `omit if absent` | `escape, reject null` | `html/lang` |
| `input` | `list` | `supported` | `list` | `ID` | `omit if absent` | `single ID, eligible input` | `input/list` |
| `audio` | `loading` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `iframe` | `loading` | `restricted` | `-` | `-` | `-` | `Restricted element` | `-` |
| `img` | `loading` | `supported` | `loading` | `Loading` | `omit if absent` | `declared tokens` | `img/loading` |
| `video` | `loading` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `audio` | `loop` | `supported` | `r#loop` | `presence` | `omit false` | `bare name` | `audio/loop` |
| `video` | `loop` | `supported` | `r#loop` | `presence` | `omit false` | `bare name` | `video/loop` |
| `meter` | `low` | `supported` | `low` | `signed` | `omit if absent` | `within meter bounds, low at most high` | `meter/low` |
| `input` | `max` | `supported` | `max` | `bound` | `omit if absent` | `numeric or temporal` | `input/max` |
| `meter` | `max` | `supported` | `max` | `signed` | `omit if absent` | `signed` | `meter/max` |
| `progress` | `max` | `supported` | `max` | `unsigned` | `omit if absent` | `unsigned` | `progress/max` |
| `input` | `maxlength` | `supported` | `maxlength` | `unsigned` | `omit if absent` | `at least minlength` | `input/maxlength` |
| `textarea` | `maxlength` | `supported` | `maxlength` | `unsigned` | `omit if absent` | `at least minlength` | `textarea/maxlength` |
| `link` | `media` | `supported` | `media` | `text` | `omit if absent` | `escape, reject null` | `link/media` |
| `meta` | `media` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `source` | `media` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `style` | `media` | `restricted` | `-` | `-` | `-` | `Restricted element` | `-` |
| `form` | `method` | `supported` | `method` | `FormMethod` | `omit if absent` | `declared tokens` | `form/method` |
| `input` | `min` | `supported` | `min` | `bound` | `omit if absent` | `numeric or temporal` | `input/min` |
| `meter` | `min` | `supported` | `min` | `signed` | `omit if absent` | `signed` | `meter/min` |
| `input` | `minlength` | `supported` | `minlength` | `unsigned` | `omit if absent` | `at most maxlength` | `input/minlength` |
| `textarea` | `minlength` | `supported` | `minlength` | `unsigned` | `omit if absent` | `at most maxlength` | `textarea/minlength` |
| `input` | `multiple` | `supported` | `multiple` | `presence` | `omit false` | `applicable input states only` | `input/multiple` |
| `select` | `multiple` | `supported` | `multiple` | `presence` | `omit false` | `bare name` | `select/multiple` |
| `audio` | `muted` | `supported` | `muted` | `presence` | `omit false` | `bare name` | `audio/muted` |
| `video` | `muted` | `supported` | `muted` | `presence` | `omit false` | `bare name` | `video/muted` |
| `button` | `name` | `supported` | `name` | `text` | `omit if absent` | `escape, reject null` | `button/name` |
| `custom` | `name` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `details` | `name` | `supported` | `name` | `text` | `omit if absent` | `nonempty, escape, reject null` | `details/name` |
| `fieldset` | `name` | `supported` | `name` | `text` | `omit if absent` | `escape, reject null` | `fieldset/name` |
| `form` | `name` | `supported` | `name` | `text` | `omit if absent` | `nonempty` | `form/name` |
| `iframe` | `name` | `restricted` | `-` | `-` | `-` | `Restricted element` | `-` |
| `input` | `name` | `supported` | `name` | `text` | `omit if absent` | `escape, reject null` | `input/name` |
| `map` | `name` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `meta` | `name` | `supported` | `name` | `text` | `required on variant` | `escape, reject null` | `meta/name` |
| `object` | `name` | `restricted` | `-` | `-` | `-` | `Restricted element` | `-` |
| `output` | `name` | `supported` | `name` | `text` | `omit if absent` | `escape, reject null` | `output/name` |
| `select` | `name` | `supported` | `name` | `text` | `omit if absent` | `escape, reject null` | `select/name` |
| `slot` | `name` | `supported` | `name` | `text` | `omit if absent` | `escape, reject null` | `slot/name` |
| `textarea` | `name` | `supported` | `name` | `text` | `omit if absent` | `escape, reject null` | `textarea/name` |
| `script` | `nomodule` | `restricted` | `-` | `-` | `-` | `Outside the source-only script API` | `-` |
| `*` | `nonce` | `restricted` | `-` | `-` | `-` | `Only available on external_script, never as a shared option` | `-` |
| `form` | `novalidate` | `supported` | `novalidate` | `presence` | `omit false` | `bare name` | `form/novalidate` |
| `body` | `onafterprint` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onauxclick` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onbeforeinput` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onbeforematch` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `body` | `onbeforeprint` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onbeforetoggle` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `body` | `onbeforeunload` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onblur` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `oncancel` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `oncanplay` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `oncanplaythrough` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onchange` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onclick` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onclose` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `oncommand` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `oncontextlost` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `oncontextmenu` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `oncontextrestored` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `oncopy` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `oncuechange` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `oncut` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `ondblclick` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `ondrag` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `ondragend` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `ondragenter` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `ondragleave` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `ondragover` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `ondragstart` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `ondrop` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `ondurationchange` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onemptied` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onended` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onerror` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onfocus` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onformdata` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `body` | `onhashchange` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `oninput` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `oninvalid` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onkeydown` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onkeypress` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onkeyup` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `body` | `onlanguagechange` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onload` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onloadeddata` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onloadedmetadata` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onloadstart` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `body` | `onmessage` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `body` | `onmessageerror` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onmousedown` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onmouseenter` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onmouseleave` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onmousemove` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onmouseout` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onmouseover` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onmouseup` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `body` | `onoffline` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `body` | `ononline` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `body` | `onpagehide` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `body` | `onpagereveal` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `body` | `onpageshow` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `body` | `onpageswap` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onpaste` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onpause` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onplay` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onplaying` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `body` | `onpopstate` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onprogress` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onratechange` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `body` | `onrejectionhandled` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onreset` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onresize` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onscroll` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onscrollend` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onsecuritypolicyviolation` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onseeked` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onseeking` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onselect` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onslotchange` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onstalled` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `body` | `onstorage` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onsubmit` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onsuspend` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `ontimeupdate` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `ontoggle` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `body` | `onunhandledrejection` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `body` | `onunload` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onvolumechange` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onwaiting` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `*` | `onwheel` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `details` | `open` | `supported` | `open` | `presence` | `omit false` | `bare name` | `details/open` |
| `dialog` | `open` | `supported` | `open` | `presence` | `omit false` | `bare name` | `dialog/open` |
| `meter` | `optimum` | `supported` | `optimum` | `signed` | `omit if absent` | `within meter bounds, low at most high` | `meter/optimum` |
| `input` | `pattern` | `supported` | `pattern` | `text` | `omit if absent` | `escaped, not executed` | `input/pattern` |
| `a` | `ping` | `restricted` | `-` | `-` | `-` | `Needs URL list validation` | `-` |
| `area` | `ping` | `restricted` | `-` | `-` | `-` | `Needs URL list validation` | `-` |
| `input` | `placeholder` | `supported` | `placeholder` | `text` | `omit if absent` | `escaped hint` | `input/placeholder` |
| `textarea` | `placeholder` | `supported` | `placeholder` | `text` | `omit if absent` | `escape, reject null` | `textarea/placeholder` |
| `video` | `playsinline` | `supported` | `playsinline` | `presence` | `omit false` | `bare name` | `video/playsinline` |
| `*` | `popover` | `supported` | `popover` | `Popover` | `omit if absent` | `declared tokens` | `html/popover` |
| `button` | `popovertarget` | `supported` | `popovertarget` | `ID` | `omit if absent` | `plain button only` | `button/popovertarget` |
| `input` | `popovertarget` | `supported` | `popovertarget` | `ID` | `omit if absent` | `plain button only` | `input/popovertarget` |
| `button` | `popovertargetaction` | `supported` | `popovertargetaction` | `PopoverAction` | `omit if absent` | `requires target` | `button/popovertargetaction` |
| `input` | `popovertargetaction` | `supported` | `popovertargetaction` | `PopoverAction` | `omit if absent` | `requires target` | `input/popovertargetaction` |
| `video` | `poster` | `supported` | `poster` | `resource URL` | `omit if absent` | `resource URL` | `video/poster` |
| `audio` | `preload` | `supported` | `preload` | `Preload` | `omit if absent` | `declared tokens` | `audio/preload` |
| `video` | `preload` | `supported` | `preload` | `Preload` | `omit if absent` | `declared tokens` | `video/preload` |
| `custom` | `readonly` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `input` | `readonly` | `supported` | `readonly` | `presence` | `omit false` | `applicable input states only` | `input/readonly` |
| `textarea` | `readonly` | `supported` | `readonly` | `presence` | `omit false` | `conflicts with required` | `textarea/readonly` |
| `a` | `referrerpolicy` | `supported` | `referrerpolicy` | `ReferrerPolicy` | `omit if absent` | `declared tokens` | `a/referrerpolicy` |
| `area` | `referrerpolicy` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `iframe` | `referrerpolicy` | `restricted` | `-` | `-` | `-` | `Restricted element` | `-` |
| `img` | `referrerpolicy` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `link` | `referrerpolicy` | `supported` | `referrerpolicy` | `ReferrerPolicy` | `omit if absent` | `declared tokens` | `link/referrerpolicy` |
| `script` | `referrerpolicy` | `restricted` | `-` | `-` | `-` | `Outside the source-only script API` | `-` |
| `a` | `rel` | `supported` | `rel` | `ordered tokens` | `omit if absent` | `nonempty list, no blank members, whitespace or nulls` | `a/rel` |
| `area` | `rel` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `link` | `rel` | `supported` | `rel` | `text` | `required on variant` | `escape, reject null` | `link/rel` |
| `input` | `required` | `supported` | `required` | `presence` | `omit false` | `applicable input states only` | `input/required` |
| `select` | `required` | `supported` | `required` | `presence` | `omit false` | `bare name` | `select/required` |
| `textarea` | `required` | `supported` | `required` | `presence` | `omit false` | `conflicts with readonly` | `textarea/required` |
| `ol` | `reversed` | `supported` | `reversed` | `presence` | `omit false` | `bare name` | `ol/reversed` |
| `*` | `role` | `supported` | `with_role` | `Role or legacy text` | `omit if absent` | `local checks for typed options` | `html/role` |
| `textarea` | `rows` | `supported` | `rows` | `unsigned` | `omit if absent` | `positive` | `textarea/rows` |
| `td` | `rowspan` | `supported` | `rowspan` | `unsigned` | `omit if absent` | `0 through 65534` | `td/rowspan` |
| `th` | `rowspan` | `supported` | `rowspan` | `unsigned` | `omit if absent` | `0 through 65534` | `th/rowspan` |
| `iframe` | `sandbox` | `restricted` | `-` | `-` | `-` | `Restricted element` | `-` |
| `th` | `scope` | `supported` | `scope` | `Scope` | `omit if absent` | `declared tokens` | `th/scope` |
| `option` | `selected` | `supported` | `selected` | `presence` | `omit false` | `bare name` | `option/selected` |
| `template` | `shadowrootclonable` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `template` | `shadowrootcustomelementregistry` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `template` | `shadowrootdelegatesfocus` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `template` | `shadowrootmode` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `template` | `shadowrootserializable` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `template` | `shadowrootslotassignment` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `area` | `shape` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `input` | `size` | `supported` | `size` | `unsigned` | `omit if absent` | `positive` | `input/size` |
| `select` | `size` | `supported` | `size` | `unsigned` | `omit if absent` | `positive` | `select/size` |
| `img` | `sizes` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `link` | `sizes` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `source` | `sizes` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `*` | `slot` | `supported` | `slot` | `text` | `omit if absent` | `escape, reject null` | `html/slot` |
| `col` | `span` | `supported` | `span` | `unsigned` | `omit if absent` | `1 through 1000` | `col/span` |
| `colgroup` | `span` | `supported` | `colgroup_span` | `unsigned` | `required on variant` | `1 through 1000` | `colgroup/span` |
| `*` | `spellcheck` | `supported` | `spellcheck` | `bool` | `omit if absent` | `true or false` | `html/spellcheck` |
| `audio` | `src` | `supported` | `src` | `resource URL` | `omit if absent` | `resource URL` | `audio/src` |
| `embed` | `src` | `restricted` | `-` | `-` | `-` | `Restricted element` | `-` |
| `iframe` | `src` | `restricted` | `-` | `-` | `-` | `Restricted element` | `-` |
| `img` | `src` | `supported` | `src` | `resource URL` | `required on variant` | `resource URL` | `img/src` |
| `input` | `src` | `supported` | `src` | `resource URL` | `omit if absent` | `image only, required` | `input/src` |
| `script` | `src` | `supported` | `src` | `URL` | `required` | `external script only` | `script/src` |
| `source` | `src` | `supported` | `src` | `resource URL` | `required on variant` | `resource URL` | `source/src` |
| `track` | `src` | `supported` | `src` | `resource URL` | `required on variant` | `resource URL` | `track/src` |
| `video` | `src` | `supported` | `src` | `resource URL` | `omit if absent` | `resource URL` | `video/src` |
| `iframe` | `srcdoc` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `track` | `srclang` | `supported` | `srclang` | `text` | `required for subtitles` | `escape, reject null` | `track/srclang` |
| `img` | `srcset` | `restricted` | `-` | `-` | `-` | `Needs URL list validation` | `-` |
| `source` | `srcset` | `restricted` | `-` | `-` | `-` | `Needs URL list validation` | `-` |
| `ol` | `start` | `supported` | `start` | `signed` | `omit if absent` | `signed` | `ol/start` |
| `input` | `step` | `supported` | `step` | `Step` | `omit if absent` | `positive decimal or any` | `input/step` |
| `*` | `style` | `restricted` | `-` | `-` | `-` | `Executable or privileged context` | `-` |
| `input` | `switch` | `supported` | `switch` | `presence` | `omit false` | `checkbox only` | `input/switch` |
| `*` | `tabindex` | `supported` | `tabindex` | `signed` | `omit if absent` | `signed` | `html/tabindex` |
| `a` | `target` | `supported` | `target` | `Target` | `omit if absent` | `declared tokens` | `a/target` |
| `area` | `target` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `base` | `target` | `restricted` | `-` | `-` | `-` | `Restricted element` | `-` |
| `form` | `target` | `supported` | `target` | `Target` | `omit if absent` | `declared tokens` | `form/target` |
| `*` | `title` | `supported` | `title` | `text` | `omit if absent` | `escape, reject null` | `html/title` |
| `abbr` | `title` | `supported` | `title` | `text` | `omit if absent` | `escape, reject null` | `abbr/title` |
| `dfn` | `title` | `supported` | `title` | `text` | `omit if absent` | `escape, reject null` | `dfn/title` |
| `input` | `title` | `supported` | `title` | `text` | `omit if absent` | `escape, reject null` | `input/title` |
| `link` | `title` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `style` | `title` | `restricted` | `-` | `-` | `-` | `Restricted element` | `-` |
| `*` | `translate` | `supported` | `translate` | `bool` | `omit if absent` | `yes or no` | `html/translate` |
| `a` | `type` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `button` | `type` | `supported` | `kind` | `ButtonKind` | `omit if absent` | `button, submit or reset` | `button/type` |
| `embed` | `type` | `restricted` | `-` | `-` | `-` | `Restricted element` | `-` |
| `input` | `type` | `supported` | `kind` | `InputKind` | `required on variant` | `InputKind` | `input/type` |
| `link` | `type` | `supported` | `type` | `text` | `omit if absent` | `escape, reject null` | `link/type` |
| `object` | `type` | `restricted` | `-` | `-` | `-` | `Restricted element` | `-` |
| `ol` | `type` | `supported` | `numbering` | `Numbering` | `omit if absent` | `Numbering` | `ol/type` |
| `script` | `type` | `restricted` | `-` | `-` | `-` | `Outside the source-only script API` | `-` |
| `source` | `type` | `supported` | `type` | `text` | `omit if absent` | `escape, reject null` | `source/type` |
| `img` | `usemap` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `button` | `value` | `supported` | `value` | `text` | `omit if absent` | `preserve empty` | `button/value` |
| `data` | `value` | `supported` | `data` | `text` | `required on variant` | `escape, reject null` | `data/value` |
| `input` | `value` | `supported` | `value` | `text` | `omit if absent` | `escape, reject null` | `input/value` |
| `li` | `value` | `supported` | `value` | `signed` | `omit if absent` | `signed` | `li/value` |
| `meter` | `value` | `supported` | `value` | `signed` | `required on variant` | `signed` | `meter/value` |
| `option` | `value` | `supported` | `value` | `text` | `omit if absent` | `escape, reject null` | `option/value` |
| `progress` | `value` | `supported` | `value` | `unsigned` | `omit if absent` | `unsigned` | `progress/value` |
| `canvas` | `width` | `supported` | `width` | `unsigned` | `omit if absent` | `unsigned` | `canvas/width` |
| `embed` | `width` | `restricted` | `-` | `-` | `-` | `Restricted element` | `-` |
| `iframe` | `width` | `restricted` | `-` | `-` | `-` | `Restricted element` | `-` |
| `img` | `width` | `supported` | `width` | `unsigned` | `omit if absent` | `unsigned` | `img/width` |
| `input` | `width` | `supported` | `width` | `unsigned` | `omit if absent` | `image only` | `input/width` |
| `object` | `width` | `restricted` | `-` | `-` | `-` | `Restricted element` | `-` |
| `source` | `width` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `video` | `width` | `supported` | `width` | `unsigned` | `omit if absent` | `unsigned` | `video/width` |
| `textarea` | `wrap` | `supported` | `wrap` | `Wrap` | `omit if absent` | `hard requires cols` | `textarea/wrap` |
| `*` | `writingsuggestions` | `deferred` | `-` | `-` | `-` | `Needs a dedicated option and context checks` | `-` |
| `aria` | `aria-activedescendant` | `supported` | `aria_activedescendant` | `ID reference` | `omit if absent` | `local role and state checks` | `aria/aria-activedescendant` |
| `aria` | `aria-atomic` | `supported` | `aria_atomic` | `true/false` | `omit if absent` | `local role and state checks` | `aria/aria-atomic` |
| `aria` | `aria-autocomplete` | `supported` | `aria_autocomplete` | `token` | `omit if absent` | `local role and state checks` | `aria/aria-autocomplete` |
| `aria` | `aria-busy` | `supported` | `aria_busy` | `true/false` | `omit if absent` | `local role and state checks` | `aria/aria-busy` |
| `aria` | `aria-checked` | `supported` | `aria_checked` | `tristate` | `omit if absent` | `local role and state checks` | `aria/aria-checked` |
| `aria` | `aria-colcount` | `supported` | `aria_colcount` | `integer` | `omit if absent` | `local role and state checks` | `aria/aria-colcount` |
| `aria` | `aria-colindex` | `supported` | `aria_colindex` | `integer` | `omit if absent` | `local role and state checks` | `aria/aria-colindex` |
| `aria` | `aria-colspan` | `supported` | `aria_colspan` | `integer` | `omit if absent` | `local role and state checks` | `aria/aria-colspan` |
| `aria` | `aria-controls` | `supported` | `aria_controls` | `ID reference list` | `omit if absent` | `local role and state checks` | `aria/aria-controls` |
| `aria` | `aria-current` | `supported` | `aria_current` | `token` | `omit if absent` | `local role and state checks` | `aria/aria-current` |
| `aria` | `aria-describedby` | `supported` | `aria_describedby` | `ID reference list` | `omit if absent` | `local role and state checks` | `aria/aria-describedby` |
| `aria` | `aria-description` | `supported` | `aria_description` | `string` | `omit if absent` | `local role and state checks` | `aria/aria-description` |
| `aria` | `aria-details` | `supported` | `aria_details` | `ID reference` | `omit if absent` | `local role and state checks` | `aria/aria-details` |
| `aria` | `aria-disabled` | `supported` | `aria_disabled` | `true/false` | `omit if absent` | `local role and state checks` | `aria/aria-disabled` |
| `aria` | `aria-dropeffect` | `obsolete` | `-` | `-` | `-` | `Deprecated in ARIA` | `-` |
| `aria` | `aria-errormessage` | `supported` | `aria_errormessage` | `ID reference` | `omit if absent` | `local role and state checks` | `aria/aria-errormessage` |
| `aria` | `aria-expanded` | `supported` | `aria_expanded` | `true/false/undefined` | `omit if absent` | `local role and state checks` | `aria/aria-expanded` |
| `aria` | `aria-flowto` | `supported` | `aria_flowto` | `ID reference list` | `omit if absent` | `local role and state checks` | `aria/aria-flowto` |
| `aria` | `aria-grabbed` | `obsolete` | `-` | `-` | `-` | `Deprecated in ARIA` | `-` |
| `aria` | `aria-haspopup` | `supported` | `aria_haspopup` | `token` | `omit if absent` | `local role and state checks` | `aria/aria-haspopup` |
| `aria` | `aria-hidden` | `supported` | `aria_hidden` | `true/false/undefined` | `omit if absent` | `local role and state checks` | `aria/aria-hidden` |
| `aria` | `aria-invalid` | `supported` | `aria_invalid` | `token` | `omit if absent` | `local role and state checks` | `aria/aria-invalid` |
| `aria` | `aria-keyshortcuts` | `supported` | `aria_keyshortcuts` | `string` | `omit if absent` | `local role and state checks` | `aria/aria-keyshortcuts` |
| `aria` | `aria-label` | `supported` | `aria_label` | `string` | `omit if absent` | `local role and state checks` | `aria/aria-label` |
| `aria` | `aria-labelledby` | `supported` | `aria_labelledby` | `ID reference list` | `omit if absent` | `local role and state checks` | `aria/aria-labelledby` |
| `aria` | `aria-level` | `supported` | `aria_level` | `integer` | `omit if absent` | `local role and state checks` | `aria/aria-level` |
| `aria` | `aria-live` | `supported` | `aria_live` | `token` | `omit if absent` | `local role and state checks` | `aria/aria-live` |
| `aria` | `aria-modal` | `supported` | `aria_modal` | `true/false` | `omit if absent` | `local role and state checks` | `aria/aria-modal` |
| `aria` | `aria-multiline` | `supported` | `aria_multiline` | `true/false` | `omit if absent` | `local role and state checks` | `aria/aria-multiline` |
| `aria` | `aria-multiselectable` | `supported` | `aria_multiselectable` | `true/false` | `omit if absent` | `local role and state checks` | `aria/aria-multiselectable` |
| `aria` | `aria-orientation` | `supported` | `aria_orientation` | `token` | `omit if absent` | `local role and state checks` | `aria/aria-orientation` |
| `aria` | `aria-owns` | `supported` | `aria_owns` | `ID reference list` | `omit if absent` | `local role and state checks` | `aria/aria-owns` |
| `aria` | `aria-placeholder` | `supported` | `aria_placeholder` | `string` | `omit if absent` | `local role and state checks` | `aria/aria-placeholder` |
| `aria` | `aria-posinset` | `supported` | `aria_posinset` | `integer` | `omit if absent` | `local role and state checks` | `aria/aria-posinset` |
| `aria` | `aria-pressed` | `supported` | `aria_pressed` | `tristate` | `omit if absent` | `local role and state checks` | `aria/aria-pressed` |
| `aria` | `aria-readonly` | `supported` | `aria_readonly` | `true/false` | `omit if absent` | `local role and state checks` | `aria/aria-readonly` |
| `aria` | `aria-relevant` | `supported` | `aria_relevant` | `token list` | `omit if absent` | `local role and state checks` | `aria/aria-relevant` |
| `aria` | `aria-required` | `supported` | `aria_required` | `true/false` | `omit if absent` | `local role and state checks` | `aria/aria-required` |
| `aria` | `aria-roledescription` | `supported` | `aria_roledescription` | `string` | `omit if absent` | `local role and state checks` | `aria/aria-roledescription` |
| `aria` | `aria-rowcount` | `supported` | `aria_rowcount` | `integer` | `omit if absent` | `local role and state checks` | `aria/aria-rowcount` |
| `aria` | `aria-rowindex` | `supported` | `aria_rowindex` | `integer` | `omit if absent` | `local role and state checks` | `aria/aria-rowindex` |
| `aria` | `aria-rowspan` | `supported` | `aria_rowspan` | `integer` | `omit if absent` | `local role and state checks` | `aria/aria-rowspan` |
| `aria` | `aria-selected` | `supported` | `aria_selected` | `true/false/undefined` | `omit if absent` | `local role and state checks` | `aria/aria-selected` |
| `aria` | `aria-setsize` | `supported` | `aria_setsize` | `integer` | `omit if absent` | `local role and state checks` | `aria/aria-setsize` |
| `aria` | `aria-sort` | `supported` | `aria_sort` | `token` | `omit if absent` | `local role and state checks` | `aria/aria-sort` |
| `aria` | `aria-valuemax` | `supported` | `aria_valuemax` | `number` | `omit if absent` | `local role and state checks` | `aria/aria-valuemax` |
| `aria` | `aria-valuemin` | `supported` | `aria_valuemin` | `number` | `omit if absent` | `local role and state checks` | `aria/aria-valuemin` |
| `aria` | `aria-valuenow` | `supported` | `aria_valuenow` | `number` | `omit if absent` | `local role and state checks` | `aria/aria-valuenow` |
| `aria` | `aria-valuetext` | `supported` | `aria_valuetext` | `string` | `omit if absent` | `local role and state checks` | `aria/aria-valuetext` |
| `role` | `alert` | `supported` | `with_role(.Alert)` | `Role` | `omit if absent` | `local role and state checks` | `role/alert` |
| `role` | `alertdialog` | `supported` | `with_role(.Alertdialog)` | `Role` | `omit if absent` | `local role and state checks` | `role/alertdialog` |
| `role` | `application` | `supported` | `with_role(.Application)` | `Role` | `omit if absent` | `local role and state checks` | `role/application` |
| `role` | `article` | `supported` | `with_role(.Article)` | `Role` | `omit if absent` | `local role and state checks` | `role/article` |
| `role` | `banner` | `supported` | `with_role(.Banner)` | `Role` | `omit if absent` | `local role and state checks` | `role/banner` |
| `role` | `blockquote` | `supported` | `with_role(.Blockquote)` | `Role` | `omit if absent` | `local role and state checks` | `role/blockquote` |
| `role` | `button` | `supported` | `with_role(.Button)` | `Role` | `omit if absent` | `local role and state checks` | `role/button` |
| `role` | `caption` | `supported` | `with_role(.Caption)` | `Role` | `omit if absent` | `local role and state checks` | `role/caption` |
| `role` | `cell` | `supported` | `with_role(.Cell)` | `Role` | `omit if absent` | `local role and state checks` | `role/cell` |
| `role` | `checkbox` | `supported` | `with_role(.Checkbox)` | `Role` | `omit if absent` | `local role and state checks` | `role/checkbox` |
| `role` | `code` | `supported` | `with_role(.Code)` | `Role` | `omit if absent` | `local role and state checks` | `role/code` |
| `role` | `columnheader` | `supported` | `with_role(.Columnheader)` | `Role` | `omit if absent` | `local role and state checks` | `role/columnheader` |
| `role` | `combobox` | `supported` | `with_role(.Combobox)` | `Role` | `omit if absent` | `local role and state checks` | `role/combobox` |
| `role` | `command` | `restricted` | `-` | `-` | `-` | `Abstract role` | `-` |
| `role` | `complementary` | `supported` | `with_role(.Complementary)` | `Role` | `omit if absent` | `local role and state checks` | `role/complementary` |
| `role` | `composite` | `restricted` | `-` | `-` | `-` | `Abstract role` | `-` |
| `role` | `contentinfo` | `supported` | `with_role(.Contentinfo)` | `Role` | `omit if absent` | `local role and state checks` | `role/contentinfo` |
| `role` | `definition` | `supported` | `with_role(.Definition)` | `Role` | `omit if absent` | `local role and state checks` | `role/definition` |
| `role` | `deletion` | `supported` | `with_role(.Deletion)` | `Role` | `omit if absent` | `local role and state checks` | `role/deletion` |
| `role` | `dialog` | `supported` | `with_role(.Dialog)` | `Role` | `omit if absent` | `local role and state checks` | `role/dialog` |
| `role` | `directory` | `obsolete` | `-` | `-` | `-` | `Deprecated in ARIA` | `-` |
| `role` | `document` | `supported` | `with_role(.Document)` | `Role` | `omit if absent` | `local role and state checks` | `role/document` |
| `role` | `emphasis` | `supported` | `with_role(.Emphasis)` | `Role` | `omit if absent` | `local role and state checks` | `role/emphasis` |
| `role` | `feed` | `supported` | `with_role(.Feed)` | `Role` | `omit if absent` | `local role and state checks` | `role/feed` |
| `role` | `figure` | `supported` | `with_role(.Figure)` | `Role` | `omit if absent` | `local role and state checks` | `role/figure` |
| `role` | `form` | `supported` | `with_role(.Form)` | `Role` | `omit if absent` | `local role and state checks` | `role/form` |
| `role` | `generic` | `supported` | `with_role(.Generic)` | `Role` | `omit if absent` | `local role and state checks` | `role/generic` |
| `role` | `grid` | `supported` | `with_role(.Grid)` | `Role` | `omit if absent` | `local role and state checks` | `role/grid` |
| `role` | `gridcell` | `supported` | `with_role(.Gridcell)` | `Role` | `omit if absent` | `local role and state checks` | `role/gridcell` |
| `role` | `group` | `supported` | `with_role(.Group)` | `Role` | `omit if absent` | `local role and state checks` | `role/group` |
| `role` | `heading` | `supported` | `with_role(.Heading)` | `Role` | `omit if absent` | `local role and state checks` | `role/heading` |
| `role` | `img` | `supported` | `with_role(.Img)` | `Role` | `omit if absent` | `local role and state checks` | `role/img` |
| `role` | `input` | `restricted` | `-` | `-` | `-` | `Abstract role` | `-` |
| `role` | `insertion` | `supported` | `with_role(.Insertion)` | `Role` | `omit if absent` | `local role and state checks` | `role/insertion` |
| `role` | `landmark` | `restricted` | `-` | `-` | `-` | `Abstract role` | `-` |
| `role` | `link` | `supported` | `with_role(.Link)` | `Role` | `omit if absent` | `local role and state checks` | `role/link` |
| `role` | `list` | `supported` | `with_role(.List)` | `Role` | `omit if absent` | `local role and state checks` | `role/list` |
| `role` | `listbox` | `supported` | `with_role(.Listbox)` | `Role` | `omit if absent` | `local role and state checks` | `role/listbox` |
| `role` | `listitem` | `supported` | `with_role(.Listitem)` | `Role` | `omit if absent` | `local role and state checks` | `role/listitem` |
| `role` | `log` | `supported` | `with_role(.Log)` | `Role` | `omit if absent` | `local role and state checks` | `role/log` |
| `role` | `main` | `supported` | `with_role(.Main)` | `Role` | `omit if absent` | `local role and state checks` | `role/main` |
| `role` | `marquee` | `supported` | `with_role(.Marquee)` | `Role` | `omit if absent` | `local role and state checks` | `role/marquee` |
| `role` | `math` | `supported` | `with_role(.Math)` | `Role` | `omit if absent` | `local role and state checks` | `role/math` |
| `role` | `menu` | `supported` | `with_role(.Menu)` | `Role` | `omit if absent` | `local role and state checks` | `role/menu` |
| `role` | `menubar` | `supported` | `with_role(.Menubar)` | `Role` | `omit if absent` | `local role and state checks` | `role/menubar` |
| `role` | `menuitem` | `supported` | `with_role(.Menuitem)` | `Role` | `omit if absent` | `local role and state checks` | `role/menuitem` |
| `role` | `menuitemcheckbox` | `supported` | `with_role(.Menuitemcheckbox)` | `Role` | `omit if absent` | `local role and state checks` | `role/menuitemcheckbox` |
| `role` | `menuitemradio` | `supported` | `with_role(.Menuitemradio)` | `Role` | `omit if absent` | `local role and state checks` | `role/menuitemradio` |
| `role` | `meter` | `supported` | `with_role(.Meter)` | `Role` | `omit if absent` | `local role and state checks` | `role/meter` |
| `role` | `navigation` | `supported` | `with_role(.Navigation)` | `Role` | `omit if absent` | `local role and state checks` | `role/navigation` |
| `role` | `none` | `supported` | `with_role(.None)` | `Role` | `omit if absent` | `local role and state checks` | `role/none` |
| `role` | `note` | `supported` | `with_role(.Note)` | `Role` | `omit if absent` | `local role and state checks` | `role/note` |
| `role` | `option` | `supported` | `with_role(.Option)` | `Role` | `omit if absent` | `local role and state checks` | `role/option` |
| `role` | `paragraph` | `supported` | `with_role(.Paragraph)` | `Role` | `omit if absent` | `local role and state checks` | `role/paragraph` |
| `role` | `presentation` | `supported` | `with_role(.Presentation)` | `Role` | `omit if absent` | `local role and state checks` | `role/presentation` |
| `role` | `progressbar` | `supported` | `with_role(.Progressbar)` | `Role` | `omit if absent` | `local role and state checks` | `role/progressbar` |
| `role` | `radio` | `supported` | `with_role(.Radio)` | `Role` | `omit if absent` | `local role and state checks` | `role/radio` |
| `role` | `radiogroup` | `supported` | `with_role(.Radiogroup)` | `Role` | `omit if absent` | `local role and state checks` | `role/radiogroup` |
| `role` | `range` | `restricted` | `-` | `-` | `-` | `Abstract role` | `-` |
| `role` | `region` | `supported` | `with_role(.Region)` | `Role` | `omit if absent` | `local role and state checks` | `role/region` |
| `role` | `roletype` | `restricted` | `-` | `-` | `-` | `Abstract role` | `-` |
| `role` | `row` | `supported` | `with_role(.Row)` | `Role` | `omit if absent` | `local role and state checks` | `role/row` |
| `role` | `rowgroup` | `supported` | `with_role(.Rowgroup)` | `Role` | `omit if absent` | `local role and state checks` | `role/rowgroup` |
| `role` | `rowheader` | `supported` | `with_role(.Rowheader)` | `Role` | `omit if absent` | `local role and state checks` | `role/rowheader` |
| `role` | `scrollbar` | `supported` | `with_role(.Scrollbar)` | `Role` | `omit if absent` | `local role and state checks` | `role/scrollbar` |
| `role` | `search` | `supported` | `with_role(.Search)` | `Role` | `omit if absent` | `local role and state checks` | `role/search` |
| `role` | `searchbox` | `supported` | `with_role(.Searchbox)` | `Role` | `omit if absent` | `local role and state checks` | `role/searchbox` |
| `role` | `section` | `restricted` | `-` | `-` | `-` | `Abstract role` | `-` |
| `role` | `sectionhead` | `restricted` | `-` | `-` | `-` | `Abstract role` | `-` |
| `role` | `select` | `restricted` | `-` | `-` | `-` | `Abstract role` | `-` |
| `role` | `separator` | `supported` | `with_role(.Separator)` | `Role` | `omit if absent` | `local role and state checks` | `role/separator` |
| `role` | `slider` | `supported` | `with_role(.Slider)` | `Role` | `omit if absent` | `local role and state checks` | `role/slider` |
| `role` | `spinbutton` | `supported` | `with_role(.Spinbutton)` | `Role` | `omit if absent` | `local role and state checks` | `role/spinbutton` |
| `role` | `status` | `supported` | `with_role(.Status)` | `Role` | `omit if absent` | `local role and state checks` | `role/status` |
| `role` | `strong` | `supported` | `with_role(.Strong)` | `Role` | `omit if absent` | `local role and state checks` | `role/strong` |
| `role` | `structure` | `restricted` | `-` | `-` | `-` | `Abstract role` | `-` |
| `role` | `subscript` | `supported` | `with_role(.Subscript)` | `Role` | `omit if absent` | `local role and state checks` | `role/subscript` |
| `role` | `superscript` | `supported` | `with_role(.Superscript)` | `Role` | `omit if absent` | `local role and state checks` | `role/superscript` |
| `role` | `switch` | `supported` | `with_role(.Switch)` | `Role` | `omit if absent` | `local role and state checks` | `role/switch` |
| `role` | `tab` | `supported` | `with_role(.Tab)` | `Role` | `omit if absent` | `local role and state checks` | `role/tab` |
| `role` | `table` | `supported` | `with_role(.Table)` | `Role` | `omit if absent` | `local role and state checks` | `role/table` |
| `role` | `tablist` | `supported` | `with_role(.Tablist)` | `Role` | `omit if absent` | `local role and state checks` | `role/tablist` |
| `role` | `tabpanel` | `supported` | `with_role(.Tabpanel)` | `Role` | `omit if absent` | `local role and state checks` | `role/tabpanel` |
| `role` | `term` | `supported` | `with_role(.Term)` | `Role` | `omit if absent` | `local role and state checks` | `role/term` |
| `role` | `textbox` | `supported` | `with_role(.Textbox)` | `Role` | `omit if absent` | `local role and state checks` | `role/textbox` |
| `role` | `time` | `supported` | `with_role(.Time)` | `Role` | `omit if absent` | `local role and state checks` | `role/time` |
| `role` | `timer` | `supported` | `with_role(.Timer)` | `Role` | `omit if absent` | `local role and state checks` | `role/timer` |
| `role` | `toolbar` | `supported` | `with_role(.Toolbar)` | `Role` | `omit if absent` | `local role and state checks` | `role/toolbar` |
| `role` | `tooltip` | `supported` | `with_role(.Tooltip)` | `Role` | `omit if absent` | `local role and state checks` | `role/tooltip` |
| `role` | `tree` | `supported` | `with_role(.Tree)` | `Role` | `omit if absent` | `local role and state checks` | `role/tree` |
| `role` | `treegrid` | `supported` | `with_role(.Treegrid)` | `Role` | `omit if absent` | `local role and state checks` | `role/treegrid` |
| `role` | `treeitem` | `supported` | `with_role(.Treeitem)` | `Role` | `omit if absent` | `local role and state checks` | `role/treeitem` |
| `role` | `widget` | `restricted` | `-` | `-` | `-` | `Abstract role` | `-` |
| `role` | `window` | `restricted` | `-` | `-` | `-` | `Abstract role` | `-` |
