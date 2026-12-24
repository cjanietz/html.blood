# Accessible forms

[Email errors](../examples/validation-errors.blood.example) link a summary
to the affected control, retain its visible label and order the description
IDs as hint then error. After correction, remove the error text, invalid state
and obsolete reference. Group radio choices using a fieldset and legend as
in [preferences](../examples/preferences-form.blood.example). Use native
checked and required flags. Avoid aria-checked on native checkboxes or radios.

Typed checks consider input state, list association, switch presentation
and select multiple or size. Multiple files and email addresses do not
create listboxes. A select with multiple or size above one does. Check
unique IDs, target existence, keyboard navigation, focus after submission
and announcements in the assembled application. See [ARIA](aria.md).
