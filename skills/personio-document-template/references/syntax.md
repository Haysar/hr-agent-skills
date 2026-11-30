# Personio document template syntax

Sources: Personio Help Center, section "Document Templates and Management" (articles: Create Document Templates - Placeholders; Formatting Dates; Gender Variable; Troubleshoot document templates and placeholders; Create a document template with signature placeholders; Manage document categories and templates). Items marked **[observed]** come from a working, in-use employment reference template, not from Personio's documentation. Items marked **[unverified]** are plausible but not documented.

Supported upload formats: DOCX, DOTX, ODT, OTT (signature articles also mention DOC). Signed documents are stored as PDF.

## Contents
1. Bracket types at a glance
2. Placeholders `{{ }}`
3. Date formats
4. Gender variables `|| ||`
5. Text blocks `[[ ]]`
6. Signature placeholders `@@ @@`
7. Troubleshooting checklist

## 1. Bracket types at a glance

| Construct | Syntax | Filled by |
|---|---|---|
| Predefined attribute | `{{first_name}}` | Personio, from the employee profile |
| Custom attribute | `{{Name Bank}}` | Personio, from a custom attribute (exact name) |
| Free placeholder | `{{Task 1}}` | The person creating the document, free text |
| Date with format | `{{hire_date\|j. F Y}}` | Personio |
| Gender variable | `\|\|Male\|female\|diverse\|undefined\|\|` | Personio, by employee gender |
| Text block | `[[Block[Label: text][Label: text]]]` | The person creating the document picks an option |
| Signature | `@@Employee@@` | Signer, via e-signature |
| Signature place/date | `@@Employee##city@@`, `@@Employee##date@@` | Signer / Personio |

Wrong bracket type is the most common error. Every opening delimiter needs its closing one; an odd number of delimiters produces an error message.

## 2. Placeholders `{{ }}`

- Three kinds: predefined system placeholders, custom attribute placeholders, free placeholders.
- Predefined names are English, lowercase, with underscores, whatever the template language. Full list: `system-placeholders.md`.
- Custom attribute placeholders: use the exact attribute name, same language and capitalisation as the Personio account (examples in the docs: `{{Name Bank}}`, `{{IBAN}}`, `{{BIC}}`).
- **[unverified, community tip]** Instead of the attribute name, the internal key `{{dynamic_<id>}}` can be used (Personio staff in the community forum; the key is visible e.g. in email actions under Settings > On-/Offboarding). Older keys are numeric (`dynamic_2222892`), newer ones can look like `dynamic_68f6...5.1835...`. The official docs only mention the exact name, so test the ID form in a preview. Recognition test: a custom placeholder Personio does not recognise appears as a free-text field when creating the document, or stays empty in the preview.
- Free placeholders have no naming rules (`{{Task 1}}`). Spaces inside the name are fine.
- A name that starts with a number or consists only of a number breaks the template.
- The ampersand `&` cannot be processed (renders empty). Avoid quotes, semicolons, backticks, apostrophes, `…` and bullets in names.
- Number attributes render without thousands separators (864000, not 864'000). Workaround: store as single-line text attribute (cannot be calculated with).
- Placeholders only fill if the profile attribute has a value; dates must be valid dates. Test with a complete profile.
- Flexible lists: wrap variants for 1, 2, 3 items in a text block (`[[Tasks[One: {{Task 1}}][Two: {{Task 1}}, {{Task 2}}]]]`); the creator chooses the count under Options in the employee's Documents tab and fills the matching free placeholders.
- Recruiting offer templates: need at least one other placeholder next to the signature placeholder; Personio auto-fills some placeholders in offers (`{{document_date}}`, `{{first_name}}`, ...; check the "Create an offer with a contract" article for the current list). Placeholders that match no profile attribute are not transferred to the employee profile on hire.

## 3. Date formats

Syntax: `{{attribute|format}}`, e.g. `{{hire_date|l, d. F Y}}`. Add punctuation directly after the token.

| Token | Output |
|---|---|
| `d` | Day, two digits (01-31) |
| `j` | Day, no leading zero (1-31) |
| `S` | English ordinal suffix (st, nd, rd, th) |
| `D` | Weekday abbreviated (Sun) |
| `l` | Weekday full (Sunday) |
| `F` | Month full (January) |
| `M` | Month abbreviated (Jan) |
| `m` | Month two digits (01-12) |
| `n` | Month, no leading zero (1-12) |
| `Y` | Year four digits |
| `y` | Year two digits |

Month and weekday names follow the **document language chosen at upload**. Typical Swiss German: `{{document_date|j. F Y}}` gives "1. Januar 2017". Personio's article has swapped output labels in its weekday examples; trust the token table above. Date fields: hire_date, termination_date, last_working_day, contract_end_date, document_date, probation_period_custom, date_of_birth.

## 4. Gender variables

Syntax: `||male|female|diverse|undefined||`. Personio has four genders: female, male, diverse, undefined. Order in the English article is male, female, diverse, undefined (German article: Männlich, Weiblich, Divers, Unbestimmt).

Examples from the docs: `||Dear Mr.|Dear Ms.|Hello {{first_name}}|Hello {{first_name}}||`; pronouns `||he|she|they|they||`.

- **[observed]** A working reference template uses two options (`||Herr|Frau||`) and works with the male/female order.
- **[unverified]** What Personio renders for diverse/undefined when only two options are given. Give four when it matters.
- A gender variable with one option (`||Mitarbeiter||`) is a bug, typically from a missing option or a misplaced delimiter.
- Placeholders may sit inside options (`Hello {{first_name}}`). **[observed]** Gender variables work inside text block options.
- Hard-to-translate case: rewrite the sentence without a pronoun ("{{first_name}} performed the tasks very efficiently").

## 5. Text blocks

Personio's help article "Text Blocks for Selection" could not be retrieved; syntax is from the troubleshooting article (`[[Block name[Option 1: text][Option 2: text]]]`) and **[observed]** in a working reference template.

```
[[Overall Performance
[Outstanding: text A]
[Meets Expectations: text B]
]]
```

- Outer `[[ ]]` wraps the block; the block name follows `[[`.
- Each option is `[Label: text]`. The label (before the colon) is what the creator sees in the selection; the text after the colon is inserted.
- **[observed]** Options and blocks may span several paragraphs and sit mid-sentence (`... unsere Erwartungen [[Overall Performance [Outstanding: in allen Bereichen übertroffen.] ...]]`).
- **[observed]** Options may contain `{{placeholders}}`, gender variables, even a free-text option such as `[Freitext: {{optional Custom Job Profile}}]`.
- **[observed]** An option with empty text (`[Level 3/Senior:]`) is allowed and inserts nothing.
- **[unverified]** Square brackets inside option text. Avoid them.
- Typical use: evaluations where text depends on a rating, termination reasons, role-specific task lists.
- Commonly used for evaluations; keep each option grammatically complete so any combination reads fluently.

## 6. Signature placeholders

- Syntax `@@Designation@@`, up to 25 per document (12 signers on uploaded documents). Designations are free: `@@Employee@@`, `@@Candidate@@`, `@@Recruiter@@`.
- Designation rules: no spaces, no umlauts (use ae, oe, ue), none of `" ; ` ' … •`, must not start with a number. Case-sensitive and spelled identically everywhere (`@@signer@@` is not `@@Signer@@`).
- Location and date for a signer: `@@Employee##city@@` and `@@Employee##date@@` (lowercase suffix, one suffix per placeholder, designation must match). They do not replace the signature placeholder; with only city/date nobody can sign. The date is filled with the creation/sending date as DD-MM-YYYY, format and font not editable.
- Placement: in the **document body**, not in header or footer. Leave at least two blank lines after each signature placeholder. Prevent line wrapping (avoid end of line, avoid small table cells).
- The designation does not assign the signer; the signer is chosen manually when requesting signatures (the designation helps picking the right person).
- Invalid examples from the docs: `@@Designation##city##date@@`, `@@Designation##cities@@`, `@@Designation##@@`, `@@Führungskraft@@`, `##City`, `@@HR Business Partner@@`.
- **[observed]** A working reference template uses `@@signer_1@@` / `@@signer_2@@` in a table plus free placeholders for names and positions below them (`{{signer_1 Vor- und Nachname}}`, `{{signer_1_position}}`). Works, but the docs recommend two blank lines and caution about tables.

## 7. Troubleshooting checklist (from Personio)

1. Bracket types: `{{ }}` attributes, `[[ ]]` blocks, `|| ||` gender, `@@ @@` signatures; every opener closed.
2. Spelling and case: predefined lowercase with underscores; custom attributes exactly as in Personio, in the account language; signatures consistent.
3. File format: DOCX/DOTX/ODT/OTT.
4. Images: remove cropped areas and picture-editing data or compress; replace PDF images with PNG.
5. Problem elements: headers, footers, embedded images, complex tables can break the upload. Remove one at a time to find the cause. **[observed]** A working template with header, footer and a logo is in use, so these are risk factors, not guaranteed failures.
6. Incompatible characters: straight/curly quotes, semicolons, backticks, apostrophes, umlauts, ellipsis and bullets can break placeholders and auto-filled multi-line profile fields. Replace and retest in the preview.
7. Complex placeholders: test one at a time.
8. Profile data complete and valid; custom attributes filled.
9. Edit the original file and re-upload; existing documents are not changed.
10. **[observed]** Word content controls: dropdown/combo-box fields are not Personio fields. In generated documents they freeze at their current (preselected) value. Flatten them (`templatize.py --flatten-dropdowns`). Dropdowns often use an emoji/symbol font for their arrow; plain text in that font renders garbled, which the flattener strips.
11. Use a supported font. Personio's list of supported fonts is in its article "Important Points When Using Document Templates" (not retrieved). **[observed]** Embedded fonts (e.g. Open Sans) have worked in practice.
