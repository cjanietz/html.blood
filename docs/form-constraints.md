# Form constraints

The [input matrix](../tools/form-reference.json) lists legal options by
state. Use [grouped choices](../examples/preferences-form.blood.example)
for native checked and required states. False flags disappear. Conflicting
required and readonly flags, zero size and reversed lengths fail. Lengths
may equal zero. Text patterns are escaped and never executed by the DSL.

Use decimal strings for number and range bounds and Step.Any or
`.Amount("0.05")` for step. Supply finite numbers, with a positive step.
Comparisons retain decimal precision and output retains the original
spelling. Use YYYY-MM-DD, YYYY-MM, YYYY-Www, HH:mm with optional seconds
and up to three fraction digits, or a date and time separated by T or space.
Only time ranges can cross midnight with an earlier maximum.

The renderer checks configuration. Applications can redisplay values outside
the configured limits and must validate all submitted data on the server.
