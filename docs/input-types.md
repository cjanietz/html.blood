# Input types

Use the [applicability matrix](../tools/form-reference.json) to check which
options each type accepts. Each input requires an ID, takes no children and
writes one void tag. All types accept `attrs`, `name`, `disabled` and `form`.
Omit `value` for absence and pass `.Some("")` for an empty value where
allowed. Only File and Image forbid a value.

## Choosing a type

| InputKind | HTML type | Type-specific options |
| --- | --- | --- |
| Text, Search, Tel, Url | text, search, tel, url | autocomplete, dirname, list, maxlength, minlength, pattern, placeholder, readonly, required, size |
| Email | email | Text options plus multiple |
| Password | password | Text options except list |
| Hidden | hidden | dirname, [autofill details](autocomplete.md) |
| Date, Month, Week, Time, DateTimeLocal | date, month, week, time, datetime-local | autocomplete, list, min, max, step, readonly, required |
| Number | number | Date options plus placeholder |
| Range | range | autocomplete, list, min, max, step |
| Color | color | alpha, autocomplete, colorspace, list |
| Checkbox | checkbox | checked, required, `r#switch` |
| Radio | radio | checked, required |
| File | file | accept, multiple, required |
| Submit | submit | dirname, overrides |
| Image | image | src, alt, width, height, overrides |
| Reset | reset | No additional options |
| Button | button | popovertarget, popovertargetaction |

Use the [constraint formats](form-constraints.md) for bounds and steps.
The [overrides record](forms.md#submission-controls) groups all five
submission settings. A present option on an unsupported type fails with
`UnsupportedAttribute`. False flags are omitted.

## Migrating exhaustive matches

Existing constructor calls keep their defaults. If a match previously
covered Text, Email, Password, Hidden and Submit, add arms for the other
17 types above. Handle `FormMethod.Dialog` alongside Get and Post. Blood
0.0.20 reports `non_exhaustive_match` for missing cases. Use a wildcard
only when every remaining case should have the same behavior.

## Special controls

Use .File with an ordered accept list of .Audio, .Video, .Image,
.Mime("application/pdf") or .Extension(".txt"). Omit value entirely.
[Multipart uploads](../examples/upload-form.blood.example) still need
[server checks](form-security.md). Image submitters require a checked src
and nonempty alt and accept unsigned dimensions. Only color fields admit
alpha and LimitedSrgb or DisplayP3. Use r#switch on a checkbox. Browser
support for switch styling, alpha and color spaces varies.
