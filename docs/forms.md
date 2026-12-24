# Forms

Try [GET search](../examples/search-form.blood.example) with
`sh tests/forms-consumer.sh search-form`. An empty form emits no defaults.
Choose Get, Post or Dialog. Dialog leaves the surrounding dialog and browser
behavior to the caller. Supply a checked action, UrlEncoded, MultipartFormData
or PlainText encoding, Utf8 character set, nonempty name, novalidate flag and
Current, Blank, Parent or Top target as needed. Existing callers can omit
all additions. See [input choices and migration](input-types.md).

## Selection and multiline text

The [profile client](../examples/profile-form.blood.example) selects a
language and renders a biography. Select supports required, multiple,
positive size and [autofill](autocomplete.md). Supply a nonempty label on
Choice to distinguish the label from the option body. An input list ID can
point to a datalist elsewhere in the page.

Use textarea_with for named fields with [constraints](form-constraints.md).
Rows and columns must be positive. Hard wrapping requires cols. The body
always takes literal text. The output preserves initial line feeds, although
a browser discards the first one immediately after the opening tag.

## Submission controls

[Save draft and publish](../examples/form-actions.blood.example) share a
form but send different name/value pairs. Supply an overrides record for
formaction, formmethod, formenctype, formtarget and formnovalidate. These
apply to submit or image inputs and submit buttons. The default button
type stays absent. Explicitly choose Button for non-submitting actions.
A checked URL still needs application authorization.

## Owners and results

[External controls](../examples/external-controls.blood.example) use form
to identify the owner. A [checkout](../examples/checkout-form.blood.example)
can group fields in a named fieldset. Use output_with or output_block_with
with an ordered r#for list of distinct IDs. External references are allowed.
The application computes the displayed total.

## Declarative interactions

[Dialog and help buttons](../examples/interactive-controls.blood.example)
use command plus commandfor on an omitted or plain button type, or a popover
target on an explicit plain button or button input. Use ShowModal, Close,
RequestClose, ShowPopover, HidePopover, TogglePopover or Custom("--add-item").
The custom suffix must be a nonempty token. Popover actions are Show, Hide
and Toggle. Omitting the action emits no default. Keep commands separate
from popovers and submission overrides. Supply targets, keyboard behavior
and any custom listeners in the application. Browser support varies.

## Runnable examples

Run `sh tests/forms-consumer.sh` with any name below, or omit the name
for the whole suite.

| Client | Demonstrates |
| --- | --- |
| [login-form](../examples/login-form.blood.example) | Username, WebAuthn and current password |
| [registration-form](../examples/registration-form.blood.example) | Required email and new password |
| [profile-form](../examples/profile-form.blood.example) | Stored choices and multiline text |
| [search-form](../examples/search-form.blood.example) | GET with suggestions |
| [preferences-form](../examples/preferences-form.blood.example) | Radio groups and checkboxes |
| [address-form](../examples/address-form.blood.example) | Shipping address |
| [upload-form](../examples/upload-form.blood.example) | Multiple attachments |
| [checkout-form](../examples/checkout-form.blood.example) | Fieldsets and alternative actions |
| [validation-errors](../examples/validation-errors.blood.example) | Corrected and invalid states |
| [external-controls](../examples/external-controls.blood.example) | External owners and output |
| [form-actions](../examples/form-actions.blood.example) | Draft and publish |
| [interactive-controls](../examples/interactive-controls.blood.example) | Modal and popover |
