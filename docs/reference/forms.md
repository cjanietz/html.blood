# Form controls

Supply the control options for its input kind. Invalid combinations can reject the render. The application validates submissions.

[Guide](../forms.md) · [Tested client](../../tests/form-attributes.blood.example) · [Index](README.md)

## html_dsl.Accept

Choose one of the alternatives below.

`pub enum Accept`

- `Audio`
- `Video`
- `Image`
- `Mime(str)`
- `Extension(str)`

## html_dsl.AddressGroup

Choose one of the alternatives below.

`pub enum AddressGroup`

- `Shipping`
- `Billing`

## html_dsl.Autocomplete

Choose one of the alternatives below.

`pub enum Autocomplete`

- `On`
- `Off`
- `Field(AutofillField)`
- `Details(Autofill)`

## html_dsl.Autofill

Supply the fields below. Defaults are shown when available.

`pub struct Autofill`

- `field: AutofillField`
- `section: Option<str> = .None`
- `group: Option<AddressGroup> = .None`
- `contact: Option<ContactHint> = .None`
- `webauthn: bool = false`

## html_dsl.AutofillField

Choose one of the alternatives below.

`pub enum AutofillField`

- `Name`
- `HonorificPrefix`
- `GivenName`
- `AdditionalName`
- `FamilyName`
- `HonorificSuffix`
- `Nickname`
- `OrganizationTitle`
- `Username`
- `NewPassword`
- `CurrentPassword`
- `OneTimeCode`
- `Organization`
- `StreetAddress`
- `AddressLine1`
- `AddressLine2`
- `AddressLine3`
- `AddressLevel4`
- `AddressLevel3`
- `AddressLevel2`
- `AddressLevel1`
- `Country`
- `CountryName`
- `PostalCode`
- `CcName`
- `CcGivenName`
- `CcAdditionalName`
- `CcFamilyName`
- `CcNumber`
- `CcExp`
- `CcExpMonth`
- `CcExpYear`
- `CcCsc`
- `CcType`
- `TransactionCurrency`
- `TransactionAmount`
- `Language`
- `Bday`
- `BdayDay`
- `BdayMonth`
- `BdayYear`
- `Sex`
- `Url`
- `Photo`
- `Tel`
- `TelCountryCode`
- `TelNational`
- `TelAreaCode`
- `TelLocal`
- `TelLocalPrefix`
- `TelLocalSuffix`
- `TelExtension`
- `Email`
- `Impp`

## html_dsl.Builder.button

Render `<button>`.

`pub fn Builder.button(mut h: Builder, label: str, options: Button = Button {})`

## html_dsl.Builder.button_block

Render `<button>`.

`pub fn Builder.button_block(mut h: Builder, options: Button = Button {}, body: (mut Builder) -> ())`

## html_dsl.Builder.fieldset

Render `<fieldset>`.

`pub fn Builder.fieldset(mut h: Builder, options: Fieldset = Fieldset {}, body: (mut Builder) -> ())`

## html_dsl.Builder.form

Render `<form>`.

`pub fn Builder.form(mut h: Builder, options: Form = Form {}, body: (mut Builder) -> ())`

## html_dsl.Builder.input

Render `<input>`.

`pub fn Builder.input(mut h: Builder, id: str, kind: InputKind, options: Input = Input {})`

## html_dsl.Builder.label

Render `<label>`.

`pub fn Builder.label(mut h: Builder, r#for: str, value: str, attrs: Attrs = Attrs {})`

## html_dsl.Builder.optgroup

Render `<optgroup>`.

`pub fn Builder.optgroup(mut h: Builder, options: OptGroup, body: (mut Builder) -> ())`

## html_dsl.Builder.option

Render `<option>`.

`pub fn Builder.option(mut h: Builder, label: str, options: Choice = Choice {})`

## html_dsl.Builder.output_block_with

Render `<output>`.

`pub fn Builder.output_block_with(mut h: Builder, options: Output, body: (mut Builder) -> ())`

## html_dsl.Builder.output_with

Render `<output>`.

`pub fn Builder.output_with(mut h: Builder, value: str, options: Output)`

## html_dsl.Builder.select

Render `<select>`.

`pub fn Builder.select(mut h: Builder, options: Select = Select {}, body: (mut Builder) -> ())`

## html_dsl.Builder.textarea_with

Render `<textarea>`.

`pub fn Builder.textarea_with(mut h: Builder, value: str, options: Textarea)`

## html_dsl.Button

Supply the fields below. Defaults are shown when available.

`pub struct Button`

- `attrs: Attrs = Attrs {}`
- `disabled: bool = false`
- `expanded: Option<bool> = .None`
- `kind: Option<ButtonKind> = .None`
- `name: Option<str> = .None`
- `value: Option<str> = .None`
- `form: Option<str> = .None`
- `overrides: SubmitOverrides = SubmitOverrides {}`
- `command: Option<Command> = .None`
- `commandfor: Option<str> = .None`
- `popovertarget: Option<str> = .None`
- `popovertargetaction: Option<PopoverAction> = .None`

## html_dsl.ButtonKind

Choose one of the alternatives below.

`pub enum ButtonKind`

- `Button`
- `Submit`
- `Reset`

## html_dsl.Choice

Supply the fields below. Defaults are shown when available.

`pub struct Choice`

- `attrs: Attrs = Attrs {}`
- `value: Option<str> = .None`
- `selected: bool = false`
- `disabled: bool = false`
- `label: Option<str> = .None`

## html_dsl.ColorSpace

Choose one of the alternatives below.

`pub enum ColorSpace`

- `LimitedSrgb`
- `DisplayP3`

## html_dsl.Command

Choose one of the alternatives below.

`pub enum Command`

- `ShowModal`
- `Close`
- `RequestClose`
- `ShowPopover`
- `HidePopover`
- `TogglePopover`
- `Custom(str)`

## html_dsl.ContactHint

Choose one of the alternatives below.

`pub enum ContactHint`

- `Home`
- `Work`
- `Mobile`
- `Fax`
- `Pager`

## html_dsl.Eq_for_ColorSpace

Compare two values for equality.

`impl Eq for html_dsl.ColorSpace`

## html_dsl.Eq_for_InputKind

Compare two values for equality.

`impl Eq for html_dsl.InputKind`

## html_dsl.Fieldset

Supply the fields below. Defaults are shown when available.

`pub struct Fieldset`

- `attrs: Attrs = Attrs {}`
- `disabled: bool = false`
- `name: Option<str> = .None`
- `form: Option<str> = .None`

## html_dsl.Form

Supply the fields below. Defaults are shown when available.

`pub struct Form`

- `attrs: Attrs = Attrs {}`
- `method: Option<FormMethod> = .None`
- `action: Option<str> = .None`
- `enctype: Option<FormEncoding> = .None`
- `accept_charset: Option<FormCharset> = .None`
- `name: Option<str> = .None`
- `novalidate: bool = false`
- `target: Option<Target> = .None`
- `autocomplete: Option<FormAutocomplete> = .None`

## html_dsl.FormAutocomplete

Choose one of the alternatives below.

`pub enum FormAutocomplete`

- `On`
- `Off`

## html_dsl.FormCharset

Choose one of the alternatives below.

`pub enum FormCharset`

- `Utf8`

## html_dsl.FormEncoding

Choose one of the alternatives below.

`pub enum FormEncoding`

- `UrlEncoded`
- `MultipartFormData`
- `PlainText`

## html_dsl.FormMethod

Choose one of the alternatives below.

`pub enum FormMethod`

- `Get`
- `Post`
- `Dialog`

## html_dsl.Input

Supply the fields below. Defaults are shown when available.

`pub struct Input`

- `attrs: Attrs = Attrs {}`
- `name: Option<str> = .None`
- `value: Option<str> = .None`
- `disabled: bool = false`
- `form: Option<str> = .None`
- `checked: bool = false`
- `r#switch: bool = false`
- `multiple: bool = false`
- `required: bool = false`
- `readonly: bool = false`
- `placeholder: Option<str> = .None`
- `size: Option<u64> = .None`
- `minlength: Option<u64> = .None`
- `maxlength: Option<u64> = .None`
- `pattern: Option<str> = .None`
- `dirname: Option<str> = .None`
- `list: Option<str> = .None`
- `min: Option<str> = .None`
- `max: Option<str> = .None`
- `step: Option<Step> = .None`
- `autocomplete: Option<Autocomplete> = .None`
- `accept: Option<Vec<Accept>> = .None`
- `src: Option<str> = .None`
- `alt: Option<str> = .None`
- `width: Option<u64> = .None`
- `height: Option<u64> = .None`
- `alpha: bool = false`
- `colorspace: Option<ColorSpace> = .None`
- `overrides: SubmitOverrides = SubmitOverrides {}`
- `popovertarget: Option<str> = .None`
- `popovertargetaction: Option<PopoverAction> = .None`

## html_dsl.InputKind

Choose one of the alternatives below.

`pub enum InputKind`

- `Hidden`
- `Text`
- `Search`
- `Tel`
- `Url`
- `Email`
- `Password`
- `Date`
- `Month`
- `Week`
- `Time`
- `DateTimeLocal`
- `Number`
- `Range`
- `Color`
- `Checkbox`
- `Radio`
- `File`
- `Submit`
- `Image`
- `Reset`
- `Button`

## html_dsl.OptGroup

Supply the fields below. Defaults are shown when available.

`pub struct OptGroup`

- `label: str`
- `attrs: Attrs = Attrs {}`
- `disabled: bool = false`

## html_dsl.Output

Supply the fields below. Defaults are shown when available.

`pub struct Output`

- `attrs: Attrs = Attrs {}`
- `name: Option<str> = .None`
- `form: Option<str> = .None`
- `r#for: Option<Vec<str>> = .None`

## html_dsl.PopoverAction

Choose one of the alternatives below.

`pub enum PopoverAction`

- `Show`
- `Hide`
- `Toggle`

## html_dsl.Select

Supply the fields below. Defaults are shown when available.

`pub struct Select`

- `attrs: Attrs = Attrs {}`
- `name: Option<str> = .None`
- `multiple: bool = false`
- `disabled: bool = false`
- `required: bool = false`
- `size: Option<u64> = .None`
- `form: Option<str> = .None`
- `autocomplete: Option<Autocomplete> = .None`

## html_dsl.Step

Choose one of the alternatives below.

`pub enum Step`

- `Any`
- `Amount(str)`

## html_dsl.SubmitOverrides

Supply the fields below. Defaults are shown when available.

`pub struct SubmitOverrides`

- `formaction: Option<str> = .None`
- `formmethod: Option<FormMethod> = .None`
- `formenctype: Option<FormEncoding> = .None`
- `formtarget: Option<Target> = .None`
- `formnovalidate: bool = false`

## html_dsl.Textarea

Supply the fields below. Defaults are shown when available.

`pub struct Textarea`

- `attrs: Attrs = Attrs {}`
- `name: Option<str> = .None`
- `form: Option<str> = .None`
- `rows: Option<u64> = .None`
- `cols: Option<u64> = .None`
- `dirname: Option<str> = .None`
- `disabled: bool = false`
- `readonly: bool = false`
- `required: bool = false`
- `placeholder: Option<str> = .None`
- `minlength: Option<u64> = .None`
- `maxlength: Option<u64> = .None`
- `autocomplete: Option<Autocomplete> = .None`
- `wrap: Option<Wrap> = .None`

## html_dsl.Wrap

Choose one of the alternatives below.

`pub enum Wrap`

- `Soft`
- `Hard`
