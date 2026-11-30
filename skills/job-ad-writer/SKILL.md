---
name: job-ad-writer
description: "Writes or rewrites job ads that candidates actually want to read: honest, specific, inclusive, with salary and process transparency and country-specific legal requirements. Use when someone needs a job ad, job posting, job description, vacancy text, or careers page copy, wants to improve an existing ad, or asks why their ad gets few or the wrong applicants."
license: MIT
metadata:
  author: Andy Lein
  version: "0.2"
---

# Job Ad Writer

A job ad is the first candidate experience touchpoint. This skill writes ads that answer the questions candidates really have, in the order they have them.

## Step 0: Locale

Read `references/locales.md`. Country decides mandatory elements (Austria: minimum salary; Germany: m/w/d; Switzerland: workload in %). Language decides spelling and typography.

## Step 1: Intake

Collect (from the user or an existing ad). Ask in one go, only for what's missing:

- Role title and team
- Why the role exists now (growth, replacement, new project)
- 3–5 things this person will actually do in the first 6 months
- Must-haves (max 5) vs nice-to-haves
- Salary range or band, workload, location, remote/hybrid policy
- Hiring process: stages, rough timeline, contact person
- One honest challenge of the role

If the user only has an old ad, extract these from it and flag what's missing.

## Step 2: Write

Structure (adapt headings to language):

1. **Title:** searchable, no internal jargon ("Senior Backend Engineer", not "Code Ninja")
2. **Two-sentence hook:** what the role changes and for whom
3. **What you'll do:** concrete tasks, verbs first
4. **What you bring:** max 5 must-haves, clearly separated from nice-to-haves. Add: "Don't tick every box? Apply anyway."
5. **What we offer:** salary range first, then real benefits (no "fruit basket" filler)
6. **The honest part:** one real challenge of the role
7. **How hiring works:** stages, timeline, contact person with name

Rules:
- Short sentences, active voice, "you" form
- Gender-neutral language; avoid gender-coded words (see `references/inclusive-language.md`)
- No em-dashes
- No requirement for years of experience unless it's genuinely needed; describe the skill level instead

## Step 3: Check

Run through this list before returning:
- [ ] Country-mandatory elements present (locales.md)
- [ ] Salary stated (or a note to the user why it should be)
- [ ] Max 5 must-haves
- [ ] No age-, gender- or origin-coded wording
- [ ] Process and contact person stated
- [ ] Readable on a phone (no wall of text)
- [ ] Natural writing check passed (`references/natural-writing.md`): no buzzwords, no staged phrasing, nothing that fits any company

## Output

The finished ad, then a short "changes and why" list (max 5 points) if it was a rewrite.
