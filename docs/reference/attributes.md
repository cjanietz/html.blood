# Global attributes

Construct options in order. A consuming chain returns the next set. Class tokens combine. Other repeated present names fail at completion.

[Guide](../attributes.md) · [Tested client](../../tests/attribute-forms.blood.example) · [Index](README.md)

## html_dsl.Attrs

Opaque value. Use the public operations for this type.

`pub struct Attrs`

## html_dsl.Attrs.accesskey

Set `accesskey` on the returned options.

`pub fn Attrs.accesskey(move a: Attrs, keys: [str]) -> Attrs`

## html_dsl.Attrs.add_class

Append a class token to the merged class value.

`pub fn Attrs.add_class(move a: Attrs, value: str) -> Attrs`

## html_dsl.Attrs.autocapitalize

Set `autocapitalize` on the returned options.

`pub fn Attrs.autocapitalize(move a: Attrs, choice: Capitalization) -> Attrs`

## html_dsl.Attrs.autofocus

Set `autofocus` on the returned options.

`pub fn Attrs.autofocus(move a: Attrs, on: bool) -> Attrs`

## html_dsl.Attrs.class

Set `class` on the returned options.

`pub fn Attrs.class(value: str) -> Attrs`

## html_dsl.Attrs.class_if

Add a class only when enabled.

`pub fn Attrs.class_if(move a: Attrs, enabled: bool, value: str) -> Attrs`

## html_dsl.Attrs.classes

Append a list of class tokens in order.

`pub fn Attrs.classes(move a: Attrs, values: [str]) -> Attrs`

## html_dsl.Attrs.classes_if

Append all supplied classes only when enabled.

`pub fn Attrs.classes_if(move a: Attrs, enabled: bool, values: [str]) -> Attrs`

## html_dsl.Attrs.combine

Combine two borrowed sets in order.

`pub fn Attrs.combine(left: Attrs, right: Attrs) -> Attrs`

## html_dsl.Attrs.contenteditable

Set `contenteditable` on the returned options.

`pub fn Attrs.contenteditable(move a: Attrs, choice: Editing) -> Attrs`

## html_dsl.Attrs.data

Append a checked data-* field using a key suffix.

`pub fn Attrs.data(move a: Attrs, key: str, value: str) -> Attrs`

## html_dsl.Attrs.dir

Set `dir` on the returned options.

`pub fn Attrs.dir(move a: Attrs, choice: TextDirection) -> Attrs`

## html_dsl.Attrs.draggable

Set `draggable` on the returned options.

`pub fn Attrs.draggable(move a: Attrs, on: bool) -> Attrs`

## html_dsl.Attrs.enterkeyhint

Set `enterkeyhint` on the returned options.

`pub fn Attrs.enterkeyhint(move a: Attrs, choice: EnterKeyHint) -> Attrs`

## html_dsl.Attrs.extension

Supply a permitted legacy extension on a div.

`pub fn Attrs.extension(move a: Attrs, name: str, value: str) -> Attrs`

## html_dsl.Attrs.hidden

Set `hidden` on the returned options.

`pub fn Attrs.hidden(move a: Attrs, on: bool) -> Attrs`

## html_dsl.Attrs.hidden_until_found

Request the until-found state of hidden.

`pub fn Attrs.hidden_until_found(move a: Attrs) -> Attrs`

## html_dsl.Attrs.id

Set `id` on the returned options.

`pub fn Attrs.id(value: str) -> Attrs`

## html_dsl.Attrs.inert

Set `inert` on the returned options.

`pub fn Attrs.inert(move a: Attrs, on: bool) -> Attrs`

## html_dsl.Attrs.inputmode

Set `inputmode` on the returned options.

`pub fn Attrs.inputmode(move a: Attrs, choice: InputMode) -> Attrs`

## html_dsl.Attrs.lang

Set `lang` on the returned options.

`pub fn Attrs.lang(move a: Attrs, value: str) -> Attrs`

## html_dsl.Attrs.merge

Consume the left options and append the right.

`pub fn Attrs.merge(move a: Attrs, other: Attrs) -> Attrs`

## html_dsl.Attrs.new

Start with no attributes.

`pub fn Attrs.new() -> Attrs`

## html_dsl.Attrs.optional_lang

Omit lang when the language is absent.

`pub fn Attrs.optional_lang(move a: Attrs, value: Option<str>) -> Attrs`

## html_dsl.Attrs.optional_title

Omit title when the value is absent.

`pub fn Attrs.optional_title(move a: Attrs, value: Option<str>) -> Attrs`

## html_dsl.Attrs.popover

Set `popover` on the returned options.

`pub fn Attrs.popover(move a: Attrs, choice: Popover) -> Attrs`

## html_dsl.Attrs.role

Set `role` on the returned options.

`pub fn Attrs.role(move a: Attrs, value: str) -> Attrs`

## html_dsl.Attrs.slot

Set `slot` on the returned options.

`pub fn Attrs.slot(move a: Attrs, name: str) -> Attrs`

## html_dsl.Attrs.spellcheck

Set `spellcheck` on the returned options.

`pub fn Attrs.spellcheck(move a: Attrs, on: bool) -> Attrs`

## html_dsl.Attrs.tabindex

Set `tabindex` on the returned options.

`pub fn Attrs.tabindex(move a: Attrs, n: i64) -> Attrs`

## html_dsl.Attrs.title

Set `title` on the returned options.

`pub fn Attrs.title(move a: Attrs, value: str) -> Attrs`

## html_dsl.Attrs.translate

Set `translate` on the returned options.

`pub fn Attrs.translate(move a: Attrs, on: bool) -> Attrs`

## html_dsl.Attrs.with_id

Set the ID on existing options.

`pub fn Attrs.with_id(move a: Attrs, value: str) -> Attrs`

## html_dsl.Capitalization

Choose one of the alternatives below.

`pub enum Capitalization`

- `Off`
- `None`
- `On`
- `Sentences`
- `Words`
- `Characters`

## html_dsl.Editing

Choose one of the alternatives below.

`pub enum Editing`

- `True`
- `False`
- `PlaintextOnly`

## html_dsl.EnterKeyHint

Choose one of the alternatives below.

`pub enum EnterKeyHint`

- `Enter`
- `Done`
- `Go`
- `Next`
- `Previous`
- `Search`
- `Send`

## html_dsl.InputMode

Choose one of the alternatives below.

`pub enum InputMode`

- `None`
- `Text`
- `Decimal`
- `Numeric`
- `Tel`
- `Search`
- `Email`
- `Url`

## html_dsl.Popover

Choose one of the alternatives below.

`pub enum Popover`

- `Auto`
- `Manual`
- `Hint`

## html_dsl.TextDirection

Choose one of the alternatives below.

`pub enum TextDirection`

- `Ltr`
- `Rtl`
- `Auto`
