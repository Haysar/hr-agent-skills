---
name: personio-document-template
description: "Creates reliable Personio document templates (.docx with placeholders, gender variables, date formats, text blocks and e-signature fields), either by converting an existing Word document into a reusable template or by building one from scratch, and repairs templates that fail on upload. Use when someone works with Personio document templates (Dokumentvorlagen), placeholders like {{first_name}}, @@ signature fields, text blocks for employment references, contracts or confirmations, or says 'turn this into a Personio template' or 'my template upload fails'. Also for partial jobs: only validate, only add a signature field, only a text block."
license: MIT
metadata:
  author: Andy Lein
  version: "0.1"
---

# Personio document templates

Turns a Word document (or an idea for one) into a .docx that Personio accepts on upload and fills correctly when HR generates a document from an employee profile. The syntax is strict and Personio's upload errors are vague, so the result is checked by scripts instead of by eye.

## Step 0: Locale

Read `references/locales.md` and determine country and output language before anything else.

Template text follows the document type: German for German-language document types (Arbeitszeugnis, Swiss or German contract documents), otherwise the company's working language (ask once). No em-dashes in template text. Swiss documents use "ss", never "ß".

## Tools

Scripts in `scripts/` (Python 3 with `python-docx`; run with `python3 -I`). If the environment can't run Python, follow the same steps by hand using `references/syntax.md` and say that the automatic validation was skipped.

| Script | Purpose |
|---|---|
| `inspect_docx.py --screen f.docx` | Data-protection screen. Prints counts of risky data types, never the values |
| `inspect_docx.py --dump f.docx` | Numbered paragraphs plus candidates for variable parts |
| `templatize.py in.docx spec.json out.docx [--flatten-dropdowns]` | Applies edits across Word runs, flattens dropdowns, reports misses, validates |
| `build_template.py spec.json out.docx [--base letterhead.docx]` | Builds a template from scratch, validates |
| `validate_template.py f.docx --inventory` | Checks syntax and upload risks, lists what Personio fills or asks for |

References: `references/syntax.md` (every construct with rules and sources), `references/system-placeholders.md` (predefined names and the wording they replace), `references/patterns.md` (proven patterns, custom attributes, common defects).

## Step 1: Data-protection gate (always first)

A template holds structure and wording, not people.

1. If a document was provided, run `inspect_docx.py --screen` and judge the document type yourself.
2. If it contains real personal data linkable to a person (private names, addresses, birth dates, social security or ID numbers, bank or salary data, health data), do not process it. Say which category was found, ask for an anonymised version (real values replaced by dummies or blanks), and point to the company's data protection policy and contact if real data was exposed. If credentials appear, tell the user to rotate them. Stop there.
3. Obviously fictional sample values ("Max Mustermann", "Muster AG") and documents that are already templates pass.
4. Data minimisation: flag identifiers the template doesn't need (e.g. a full birth date in a letter that never uses it).

When the gate passes, one sentence is enough.

## Use case A: convert an existing document

1. **Screen** (Step 1), then `inspect_docx.py --dump`.
2. **Classify every variable part**, in this order of preference:
   - **predefined placeholder** (`{{first_name}}`, `{{hire_date|j. F Y}}`), filled automatically (see `system-placeholders.md`)
   - **gender variable** `||male|female|diverse|undefined||` for salutations, pronouns and gendered titles
   - **text block** `[[Name[Option: text][Option: text]]]` when the wording varies by case
   - **free placeholder** `{{Free Name}}` when content is typed in at creation and no attribute exists
   - **custom attribute placeholder** only if the user confirms the exact attribute name (see `patterns.md`)
   - signature lines become `@@Designation@@`
   Constant text stays constant (company name and address, legal boilerplate).
3. **Write the spec** (documented in the `templatize.py` header) and apply it to a copy. Every `find` must match; the script exits 1 on misses, so fix the spec. Prefer specific, anchored `find` strings over short words (replacing "Herr" blindly breaks "Herrmann"). For **forms** with empty value cells use `cell` ops with the table, row and column from `--dump`. **Dropdown content controls** freeze at their preselected value: always use `--flatten-dropdowns`, or replace them with a placeholder or text block. Use `"placeholder_style"` in the spec when inserted values come out in mixed fonts.
4. **Validate** (built in). Fix all errors. For each warning, fix it or explain in the hand-off why it stays.
5. **Check the layout** by rendering to PDF if a converter is available (e.g. LibreOffice headless). Check only formatting, room for signatures and intact tables.
6. **Deliver** as `<Document name>_Personio_Template.docx` with the hand-off below.

**Forms employees fill in:** a generated document is static; employees can e-sign but not type into it. Prefill what Personio knows, leave the rest blank, add signature placeholders, and say plainly that blanks must be filled before signing. Suggest collecting the data as profile attributes (employee self-service) in the long run.

## Use case B: build from scratch

1. **Pin down the minimum:** purpose and audience, language, which employee data appears, what varies by case, who signs. Ask at most one short question, only if the answer changes the template materially; otherwise list assumptions at the top.
2. **Draft the text.** For legal documents (contracts, amendments, terminations, references) don't invent clauses: use the company's approved wording or flag that legal review is needed, and respect the applicable employment law.
3. **Choose the base.** For letterhead documents, ask the user for a letterhead .docx and use `--base` (keeps logo, header, footer, fonts). Otherwise omit `--base`.
4. **Write the spec** for `build_template.py` (blocks: heading, paragraph, bullets, table, text_block, free_list, signature, page_break). Raw Personio syntax in paragraph text passes through.
5. **Validate and deliver** as in use case A.

## Use case C: repair or extend

Run `validate_template.py --inventory`, fix errors with `templatize.py` (or by hand when trivial), re-validate. For upload errors about delimiters see the troubleshooting list in `syntax.md`.

## Hand-off (keep it short)

- What was templatised, in plain words: which fields fill automatically, which are free text, which text blocks exist with which options, who signs.
- Assumptions, decisions, and every remaining warning with a one-line reason.
- Upload: Settings > Documents > Templates (needs permissions for documents and document settings), assign a category, **choose the document language** (month and weekday names follow it), upload. Generate one test document for an employee with a **complete profile** and check the preview. Later changes mean editing the original file and re-uploading; existing documents stay unchanged.
- If the upload fails: remove headers, footers, images and complex tables one at a time to find the cause, and re-check bracket types.

## Principles

- Personio fills only what it can parse and fails loudly or silently depending on the construct. That is why validation exists and why a spec op that matches nothing is an error.
- Placeholders must sit in **one Word run** with plain characters. Autocorrect and mixed formatting split them; the scripts write them in one piece and `--normalize` repairs old files.
- Predefined placeholders are English, lowercase, with underscores, whatever the template language. Custom attribute names must match the account exactly.
- Rephrase instead of using a gender variable where a sentence can avoid the pronoun. Give all four options when diverse or undefined employees can occur.
- Keep templates honest: no sample values, one spelling per signature designation, text blocks that read fluently whichever option is chosen.
