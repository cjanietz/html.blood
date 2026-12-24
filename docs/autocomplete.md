# Autofill

A form takes On or Off. Eligible controls take On, Off, .Field(.Email)
or .Details with a required field. Hidden inputs allow only field or details.
Sections use a nonempty suffix without ASCII whitespace. Group is Shipping
or Billing. Home, Work, Mobile, Fax and Pager apply to telephone, email
and impp only. The optional webauthn marker comes last. See
[login](../examples/login-form.blood.example), [registration](../examples/registration-form.blood.example)
and [shipping address](../examples/address-form.blood.example).

The [HTML autofill table](https://html.spec.whatwg.org/multipage/form-control-infrastructure.html#autofill)
was reviewed on 24 December 2026 (source SHA-256
594423f2c3c84ff74aa6522770a12d26f582a73fd7266276b8b4623804e8a0bc).
The detail field list follows its processing table between on and webauthn.

| Choice | Token |
| --- | --- |
| Name | name |
| HonorificPrefix | honorific-prefix |
| GivenName | given-name |
| AdditionalName | additional-name |
| FamilyName | family-name |
| HonorificSuffix | honorific-suffix |
| Nickname | nickname |
| OrganizationTitle | organization-title |
| Username | username |
| NewPassword | new-password |
| CurrentPassword | current-password |
| OneTimeCode | one-time-code |
| Organization | organization |
| StreetAddress | street-address |
| AddressLine1 | address-line1 |
| AddressLine2 | address-line2 |
| AddressLine3 | address-line3 |
| AddressLevel4 | address-level4 |
| AddressLevel3 | address-level3 |
| AddressLevel2 | address-level2 |
| AddressLevel1 | address-level1 |
| Country | country |
| CountryName | country-name |
| PostalCode | postal-code |
| CcName | cc-name |
| CcGivenName | cc-given-name |
| CcAdditionalName | cc-additional-name |
| CcFamilyName | cc-family-name |
| CcNumber | cc-number |
| CcExp | cc-exp |
| CcExpMonth | cc-exp-month |
| CcExpYear | cc-exp-year |
| CcCsc | cc-csc |
| CcType | cc-type |
| TransactionCurrency | transaction-currency |
| TransactionAmount | transaction-amount |
| Language | language |
| Bday | bday |
| BdayDay | bday-day |
| BdayMonth | bday-month |
| BdayYear | bday-year |
| Sex | sex |
| Url | url |
| Photo | photo |
| Tel | tel |
| TelCountryCode | tel-country-code |
| TelNational | tel-national |
| TelAreaCode | tel-area-code |
| TelLocal | tel-local |
| TelLocalPrefix | tel-local-prefix |
| TelLocalSuffix | tel-local-suffix |
| TelExtension | tel-extension |
| Email | email |
| Impp | impp |
