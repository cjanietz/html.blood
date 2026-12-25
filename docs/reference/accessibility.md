# Roles and ARIA

Choose the semantic element first. Set a role or state on its attributes. Validate references and keyboard behavior in the application.

[Guide](../accessibility.md) · [Tested client](../../tests/attribute-forms.blood.example) · [Index](README.md)

## html_dsl.AriaAutocomplete

Choose one of the alternatives below.

`pub enum AriaAutocomplete`

- `None`
- `Inline`
- `List`
- `Both`

## html_dsl.AriaChecked

Choose one of the alternatives below.

`pub enum AriaChecked`

- `True`
- `False`
- `Mixed`
- `Undefined`

## html_dsl.AriaCurrent

Choose one of the alternatives below.

`pub enum AriaCurrent`

- `Page`
- `Step`
- `Location`
- `Date`
- `Time`
- `True`
- `False`

## html_dsl.AriaHaspopup

Choose one of the alternatives below.

`pub enum AriaHaspopup`

- `False`
- `True`
- `Menu`
- `Listbox`
- `Tree`
- `Grid`
- `Dialog`

## html_dsl.AriaInvalid

Choose one of the alternatives below.

`pub enum AriaInvalid`

- `True`
- `False`
- `Grammar`
- `Spelling`

## html_dsl.AriaLive

Choose one of the alternatives below.

`pub enum AriaLive`

- `Off`
- `Polite`
- `Assertive`

## html_dsl.AriaOrientation

Choose one of the alternatives below.

`pub enum AriaOrientation`

- `Horizontal`
- `Vertical`
- `Undefined`

## html_dsl.AriaPressed

Choose one of the alternatives below.

`pub enum AriaPressed`

- `True`
- `False`
- `Mixed`
- `Undefined`

## html_dsl.AriaSort

Choose one of the alternatives below.

`pub enum AriaSort`

- `None`
- `Ascending`
- `Descending`
- `Other`

## html_dsl.Attrs.aria_activedescendant

Set `aria-activedescendant` on the returned options.

`pub fn Attrs.aria_activedescendant(move a: Attrs, value: str) -> Attrs`

## html_dsl.Attrs.aria_atomic

Set `aria-atomic` on the returned options.

`pub fn Attrs.aria_atomic(move a: Attrs, value: bool) -> Attrs`

## html_dsl.Attrs.aria_autocomplete

Set `aria-autocomplete` on the returned options.

`pub fn Attrs.aria_autocomplete(move a: Attrs, value: AriaAutocomplete) -> Attrs`

## html_dsl.Attrs.aria_busy

Set `aria-busy` on the returned options.

`pub fn Attrs.aria_busy(move a: Attrs, value: bool) -> Attrs`

## html_dsl.Attrs.aria_checked

Set `aria-checked` on the returned options.

`pub fn Attrs.aria_checked(move a: Attrs, value: AriaChecked) -> Attrs`

## html_dsl.Attrs.aria_colcount

Set `aria-colcount` on the returned options.

`pub fn Attrs.aria_colcount(move a: Attrs, value: i64) -> Attrs`

## html_dsl.Attrs.aria_colindex

Set `aria-colindex` on the returned options.

`pub fn Attrs.aria_colindex(move a: Attrs, value: i64) -> Attrs`

## html_dsl.Attrs.aria_colspan

Set `aria-colspan` on the returned options.

`pub fn Attrs.aria_colspan(move a: Attrs, value: i64) -> Attrs`

## html_dsl.Attrs.aria_controls

Set `aria-controls` on the returned options.

`pub fn Attrs.aria_controls(move a: Attrs, value: [str]) -> Attrs`

## html_dsl.Attrs.aria_current

Set `aria-current` on the returned options.

`pub fn Attrs.aria_current(move a: Attrs, value: AriaCurrent) -> Attrs`

## html_dsl.Attrs.aria_describedby

Set `aria-describedby` on the returned options.

`pub fn Attrs.aria_describedby(move a: Attrs, value: [str]) -> Attrs`

## html_dsl.Attrs.aria_description

Set `aria-description` on the returned options.

`pub fn Attrs.aria_description(move a: Attrs, value: str) -> Attrs`

## html_dsl.Attrs.aria_details

Set `aria-details` on the returned options.

`pub fn Attrs.aria_details(move a: Attrs, value: str) -> Attrs`

## html_dsl.Attrs.aria_disabled

Set `aria-disabled` on the returned options.

`pub fn Attrs.aria_disabled(move a: Attrs, value: bool) -> Attrs`

## html_dsl.Attrs.aria_errormessage

Set `aria-errormessage` on the returned options.

`pub fn Attrs.aria_errormessage(move a: Attrs, value: str) -> Attrs`

## html_dsl.Attrs.aria_expanded

Set `aria-expanded` on the returned options.

`pub fn Attrs.aria_expanded(move a: Attrs, value: bool) -> Attrs`

## html_dsl.Attrs.aria_expanded_undefined

Set `aria-expanded-undefined` on the returned options.

`pub fn Attrs.aria_expanded_undefined(move a: Attrs) -> Attrs`

## html_dsl.Attrs.aria_flowto

Set `aria-flowto` on the returned options.

`pub fn Attrs.aria_flowto(move a: Attrs, value: [str]) -> Attrs`

## html_dsl.Attrs.aria_haspopup

Set `aria-haspopup` on the returned options.

`pub fn Attrs.aria_haspopup(move a: Attrs, value: AriaHaspopup) -> Attrs`

## html_dsl.Attrs.aria_hidden

Set `aria-hidden` on the returned options.

`pub fn Attrs.aria_hidden(move a: Attrs, value: bool) -> Attrs`

## html_dsl.Attrs.aria_hidden_undefined

Set `aria-hidden-undefined` on the returned options.

`pub fn Attrs.aria_hidden_undefined(move a: Attrs) -> Attrs`

## html_dsl.Attrs.aria_invalid

Set `aria-invalid` on the returned options.

`pub fn Attrs.aria_invalid(move a: Attrs, value: AriaInvalid) -> Attrs`

## html_dsl.Attrs.aria_keyshortcuts

Set `aria-keyshortcuts` on the returned options.

`pub fn Attrs.aria_keyshortcuts(move a: Attrs, value: str) -> Attrs`

## html_dsl.Attrs.aria_label

Set `aria-label` on the returned options.

`pub fn Attrs.aria_label(move a: Attrs, value: str) -> Attrs`

## html_dsl.Attrs.aria_labelledby

Set `aria-labelledby` on the returned options.

`pub fn Attrs.aria_labelledby(move a: Attrs, value: [str]) -> Attrs`

## html_dsl.Attrs.aria_level

Set `aria-level` on the returned options.

`pub fn Attrs.aria_level(move a: Attrs, value: i64) -> Attrs`

## html_dsl.Attrs.aria_live

Set `aria-live` on the returned options.

`pub fn Attrs.aria_live(move a: Attrs, value: AriaLive) -> Attrs`

## html_dsl.Attrs.aria_modal

Set `aria-modal` on the returned options.

`pub fn Attrs.aria_modal(move a: Attrs, value: bool) -> Attrs`

## html_dsl.Attrs.aria_multiline

Set `aria-multiline` on the returned options.

`pub fn Attrs.aria_multiline(move a: Attrs, value: bool) -> Attrs`

## html_dsl.Attrs.aria_multiselectable

Set `aria-multiselectable` on the returned options.

`pub fn Attrs.aria_multiselectable(move a: Attrs, value: bool) -> Attrs`

## html_dsl.Attrs.aria_orientation

Set `aria-orientation` on the returned options.

`pub fn Attrs.aria_orientation(move a: Attrs, value: AriaOrientation) -> Attrs`

## html_dsl.Attrs.aria_owns

Set `aria-owns` on the returned options.

`pub fn Attrs.aria_owns(move a: Attrs, value: [str]) -> Attrs`

## html_dsl.Attrs.aria_placeholder

Set `aria-placeholder` on the returned options.

`pub fn Attrs.aria_placeholder(move a: Attrs, value: str) -> Attrs`

## html_dsl.Attrs.aria_posinset

Set `aria-posinset` on the returned options.

`pub fn Attrs.aria_posinset(move a: Attrs, value: i64) -> Attrs`

## html_dsl.Attrs.aria_pressed

Set `aria-pressed` on the returned options.

`pub fn Attrs.aria_pressed(move a: Attrs, value: AriaPressed) -> Attrs`

## html_dsl.Attrs.aria_readonly

Set `aria-readonly` on the returned options.

`pub fn Attrs.aria_readonly(move a: Attrs, value: bool) -> Attrs`

## html_dsl.Attrs.aria_relevant

Set `aria-relevant` on the returned options.

`pub fn Attrs.aria_relevant(move a: Attrs, value: [Relevant]) -> Attrs`

## html_dsl.Attrs.aria_required

Set `aria-required` on the returned options.

`pub fn Attrs.aria_required(move a: Attrs, value: bool) -> Attrs`

## html_dsl.Attrs.aria_roledescription

Set `aria-roledescription` on the returned options.

`pub fn Attrs.aria_roledescription(move a: Attrs, value: str) -> Attrs`

## html_dsl.Attrs.aria_rowcount

Set `aria-rowcount` on the returned options.

`pub fn Attrs.aria_rowcount(move a: Attrs, value: i64) -> Attrs`

## html_dsl.Attrs.aria_rowindex

Set `aria-rowindex` on the returned options.

`pub fn Attrs.aria_rowindex(move a: Attrs, value: i64) -> Attrs`

## html_dsl.Attrs.aria_rowspan

Set `aria-rowspan` on the returned options.

`pub fn Attrs.aria_rowspan(move a: Attrs, value: i64) -> Attrs`

## html_dsl.Attrs.aria_selected

Set `aria-selected` on the returned options.

`pub fn Attrs.aria_selected(move a: Attrs, value: bool) -> Attrs`

## html_dsl.Attrs.aria_selected_undefined

Set `aria-selected-undefined` on the returned options.

`pub fn Attrs.aria_selected_undefined(move a: Attrs) -> Attrs`

## html_dsl.Attrs.aria_setsize

Set `aria-setsize` on the returned options.

`pub fn Attrs.aria_setsize(move a: Attrs, value: i64) -> Attrs`

## html_dsl.Attrs.aria_sort

Set `aria-sort` on the returned options.

`pub fn Attrs.aria_sort(move a: Attrs, value: AriaSort) -> Attrs`

## html_dsl.Attrs.aria_valuemax

Set `aria-valuemax` on the returned options.

`pub fn Attrs.aria_valuemax(move a: Attrs, value: f64) -> Attrs`

## html_dsl.Attrs.aria_valuemin

Set `aria-valuemin` on the returned options.

`pub fn Attrs.aria_valuemin(move a: Attrs, value: f64) -> Attrs`

## html_dsl.Attrs.aria_valuenow

Set `aria-valuenow` on the returned options.

`pub fn Attrs.aria_valuenow(move a: Attrs, value: f64) -> Attrs`

## html_dsl.Attrs.aria_valuetext

Set `aria-valuetext` on the returned options.

`pub fn Attrs.aria_valuetext(move a: Attrs, value: str) -> Attrs`

## html_dsl.Attrs.with_role

Choose a typed role.

`pub fn Attrs.with_role(move a: Attrs, value: Role) -> Attrs`

## html_dsl.Relevant

Choose one of the alternatives below.

`pub enum Relevant`

- `Additions`
- `Removals`
- `Text`
- `All`

## html_dsl.Role

Choose one of the alternatives below.

`pub enum Role`

- `Alert`
- `Alertdialog`
- `Application`
- `Article`
- `Banner`
- `Blockquote`
- `Button`
- `Caption`
- `Cell`
- `Checkbox`
- `Code`
- `Columnheader`
- `Combobox`
- `Complementary`
- `Contentinfo`
- `Definition`
- `Deletion`
- `Dialog`
- `Document`
- `Emphasis`
- `Feed`
- `Figure`
- `Form`
- `Generic`
- `Grid`
- `Gridcell`
- `Group`
- `Heading`
- `Img`
- `Insertion`
- `Link`
- `List`
- `Listbox`
- `Listitem`
- `Log`
- `Main`
- `Marquee`
- `Math`
- `Menu`
- `Menubar`
- `Menuitem`
- `Menuitemcheckbox`
- `Menuitemradio`
- `Meter`
- `Navigation`
- `None`
- `Note`
- `Option`
- `Paragraph`
- `Presentation`
- `Progressbar`
- `Radio`
- `Radiogroup`
- `Region`
- `Row`
- `Rowgroup`
- `Rowheader`
- `Scrollbar`
- `Search`
- `Searchbox`
- `Separator`
- `Slider`
- `Spinbutton`
- `Status`
- `Strong`
- `Subscript`
- `Superscript`
- `Switch`
- `Tab`
- `Table`
- `Tablist`
- `Tabpanel`
- `Term`
- `Textbox`
- `Time`
- `Timer`
- `Toolbar`
- `Tooltip`
- `Tree`
- `Treegrid`
- `Treeitem`
