# Locale rules (shared reference)

Every skill in this repo starts with a locale check. This file is the master copy; each skill ships its own copy in `references/locales.md` so it works when installed on its own.

## Step 0: Determine the locale

Before producing any output, determine:

1. **Country of the role / employer** (decides law, conventions, salary norms)
2. **Output language** (decides spelling, typography, tone)

Sources, in order of priority:
1. What the user says explicitly
2. The material provided (job ad, company address, currency, phone prefix, domain like `.ch`, `.de`, `.at`)
3. If still unclear and the answer changes the output: ask one short question. Otherwise default to English (international) and say so in one line.

Country and language can differ (e.g. an English job ad for a role in Zurich). Apply the country's legal and cultural rules and the language's spelling rules.

## Country profiles

### Switzerland (CH)
- German spelling: **never use "ß", always "ss"** (Strasse, Grüsse, gross)
- Quotation marks: «Guillemets» (German and French)
- Currency: CHF, thousands separator apostrophe: CHF 120'000
- Greeting/closing (German): "Hoi/Hallo/Guten Tag [Name]" ... "Freundliche Grüsse" / "Beste Grüsse"
- Workload is stated as a percentage: 80–100%
- Data protection: revised Federal Act on Data Protection (revDSG / nDSG, in force since 1 Sept 2023)
- Employment certificates (Arbeitszeugnis) are a legal entitlement (Art. 330a OR)
- Multilingual country: check whether German, French or Italian applies (canton)

### Germany (DE)
- German spelling with "ß" (Straße, Grüße, groß)
- Quotation marks: „Gänsefüßchen"
- Currency: EUR, thousands separator dot: 65.000 EUR
- Gender-inclusive job titles expected: (m/w/d)
- Data protection: GDPR (DSGVO) + BDSG; AGG (General Equal Treatment Act) for job ads and rejections
- Employment certificates: entitlement under § 109 GewO

### Austria (AT)
- German spelling with "ß"; Austrian terms (Jänner instead of Januar)
- Quotation marks: „Gänsefüßchen"
- Currency: EUR
- **Job ads must state the minimum salary** under the applicable collective agreement and willingness to overpay (§ 9 GlBG)
- Gender-inclusive titles: (m/w/d)
- Data protection: GDPR + DSG

### International / English default
- US or UK spelling: follow the user's material; if none, UK spelling for European roles, US spelling for US roles
- Don't assume US law (at-will employment, EEO statements) for non-US roles

## Keyboard and typography notes
- Swiss German keyboard users often type "ss" anyway, and umlauts may arrive as "ae/oe/ue". Restore umlauts in output unless the user writes for a system that cannot handle them.
- Don't use em-dashes in user-facing drafts (emails, posts, messages). Use commas, periods or a simple hyphen instead.
