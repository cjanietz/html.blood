# Accessible markup

Prefer native controls with visible labels. Use an empty image alt only
for decorative content. Identify the document language, give each control
a unique ID, and order references as the descriptions should be read.

| Example | What to check in the application |
| --- | --- |
| [Navigation](../examples/accessible-navigation.blood.example) | One current page in the named navigation, and a real target for the external panel |
| [Form](../examples/accessible-form.blood.example) | A useful label, a visible error and matching description IDs |
| [Disclosure](../examples/disclosure-button.blood.example) | Keyboard activation, focus behavior and synchronized visibility and expansion |

Run `sh tests/attributes-consumer.sh accessible-navigation` or substitute
accessible-form or disclosure-button. These clients check the HTML bytes.

[Typed roles](roles.md) and [ARIA options](aria.md) catch conflicts on the
current tag. For instance, a switch cannot be mixed, a presentation role
cannot be labeled and the body cannot be hidden from assistive technology.
Checks consider both input kind and image alt. An unsupported placement
returns UnsupportedAttribute. Incompatible values return InvalidContext.

The renderer cannot resolve targets in other fragments, compute a final
accessible name, check ancestor semantics, ensure unique IDs across a page
or test keyboard and screen reader behavior. Verify those in the assembled
application. Successful rendering alone cannot establish accessibility.
