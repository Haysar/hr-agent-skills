# Reusable template patterns

Patterns that have worked in real, in-use Personio templates. Adapt names and wording to the user's account.

## Custom attributes: always ask

Custom attribute placeholders only work if the attribute exists in the user's Personio account with exactly that name, language and capitalisation. Before using one, ask the user for the exact display name (e.g. `{{Street}}` or `{{Strasse}}`, `{{IBAN}}`, `{{Personal email}}`). If the user only has the internal key (`dynamic_<id>`), ask for the display name; the display name is the documented way. When unsure whether an attribute exists, use a free placeholder and say so in the hand-off.

Typical needs with no predefined placeholder: employee street, postcode, city, private phone, private e-mail, nationality, residence permit type and validity, marital status, bank details, previous pension fund. Data minimisation: include only what the document really needs.

`date_of_birth` is predefined. Some accounts also have a custom birthday attribute. Ask which one to use and never mix them.

## Rating-level text blocks

One block per competence, each with the same four option labels, e.g. `Outstanding`, `Exceeds Expectations`, `Meets Expectations`, `Needs Improvement`. Typical competences in references and reviews: professional expertise, ownership, coaching, leadership, communication and collaboration, overall performance, regret expression on leaving. Identical labels across blocks make selection fast for HR.

## Role variants plus free text

```
[[Job Profile[Product Owner: ...][Software Engineer: ...][Free text: {{optional Custom Job Profile}}]]]
```

The last option is a free-text escape hatch for roles without a prepared text.

## Inline block inside a sentence

```
Her performance [[Overall Performance [Outstanding: exceeded our expectations in every respect.][Meets Expectations: fully met our expectations.]]]
```

German reference example:

```
Seine Leistung hat unsere Erwartungen [[Overall Performance [Outstanding: in allen Bereichen übertroffen.][Meets Expectations: voll erfüllt.]]]
```

Every option must complete the sentence grammatically.

## Two-signer block

`@@signer_1@@` and `@@signer_2@@` side by side, with names and positions as free placeholders below (`{{signer_1 full name}}`, `{{signer_1_position}}`). Works, but Personio recommends two blank lines after each signature placeholder and caution with tables.

## Formal German references

`||Herr|Frau|| {{last_name}}`, `||seine|ihre||`, `||er|sie||`, `||ihm|ihr||`, `{{hire_date|j. F Y}}`. Two-option gender variables (male, female order) work in practice. Add diverse and undefined options when those employees can occur.

## Forms with prefilled data (e.g. personnel data sheet, tax questionnaires)

- Prefill everything Personio knows: name, address via custom attributes, gender as a four-option gender variable, hire date, position, FTE.
- Leave on purpose blank what Personio doesn't hold or what employees fill in themselves (e.g. salary, children, questionnaire answers), and say so in the hand-off.
- Signatures: `@@Employee@@` and `@@HR@@`, place and date line like `[CITY], @@HR##date@@`.
- Style inserted placeholders uniformly with `"placeholder_style": {"size": <label size>, "font": "<form font>"}`.
- Flatten preselected dropdown content controls (marital status, religion, permit type and similar), otherwise every generated document shows the preselected value.

## Common defects found by the validator in older templates

1. A gender variable with only one option (e.g. `...||Employee||`): a missing option or misplaced delimiter.
2. A hard-coded sample surname left inside a text block option instead of `{{last_name}}`.
3. Typos in option labels (labels are visible to HR, not in the output).
4. "ß" in a Swiss document (Swiss spelling uses "ss").
5. Signature placeholders split across Word runs: may work today, normalise them to be safe.
