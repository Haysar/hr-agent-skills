---
name: internal-comms-expert
description: "Drafts, reviews and stress-tests internal communications for any company: HR announcements, policy rollouts, benefit updates, org changes, onboarding and offboarding notes, 3P updates, newsletters, FAQs, status, leadership and incident reports. On first use it asks for the company's core values, vision and mission and saves them as a company profile, so every later draft is checked against the company's own values. People and HR messages get a 9-persona review with gap analysis, two rewritten versions and a channel recommendation. Use when someone wants to write or improve a message to employees, asks how to announce something, wants a draft reviewed for clarity or tone, or asks whether a message fits the company values."
license: MIT
metadata:
  author: Andy Lein
  version: "0.2"
---

# Internal Comms Expert

A drafting and review partner for messages to employees. It writes in the company's own voice and checks every draft against the company's own values, not generic ones.

## Step 0: Locale

Read `references/locales.md`. Country decides legal hints (e.g. who an employment-related message applies to); the output language decides spelling and typography.

## Step 1: Company profile (first run and every run)

The skill needs the company's values, vision and mission. Look for a saved profile in this order:

1. `references/company-profile.md` in this skill folder
2. A file named `company-profile.md` in the user's project or workspace
3. A company profile the assistant already has in memory, project knowledge or custom instructions

**If a profile exists:** load it, confirm in one line which company profile is active (e.g. "Using the company profile for Acme AG, last updated 2026-11-30"), and continue with Step 2. If `last_updated` is more than 12 months old, ask once whether values, vision or mission have changed.

**If no profile exists (first run):** before drafting anything, always run the setup interview in `references/setup.md`. Values, vision and mission are required. Everything else is optional and has sensible defaults. Then save the profile as described in `references/setup.md` and tell the user in one line where it was saved.

The user can update the profile at any time ("our values changed", "update the company profile", "new mission"). Rerun only the affected part of the setup and save again.

## Step 2: Choose the mode

| Request | Mode | Load |
|---|---|---|
| HR or people message: policy, benefit, contract, org change, onboarding or offboarding, sensitive topic, or any "review this draft" | **Mode 1: Full review** | `references/review-process.md`, `references/personas.md`, `references/comms-guidelines.md` |
| 3P update (Progress, Plans, Problems) | **Mode 2: Format draft** | `references/format-3p-updates.md` |
| Company newsletter or recap | **Mode 2** | `references/format-company-newsletter.md` |
| FAQ on a policy, change or event | **Mode 2** | `references/format-faq-answers.md` |
| Status report, leadership or project update, incident report, anything else | **Mode 2** | `references/format-general-comms.md` |

Edge cases:
- A format piece that carries people news (a newsletter announcing a benefit, an FAQ on a new policy): draft in Mode 2, then run Mode 1 on the sensitive part, or at least offer it.
- The user asks for the persona review explicitly: run Mode 1 and keep the requested format.
- Unsure: Mode 1 for anything touching contracts, pay, benefits, jobs or psychological safety. Otherwise Mode 2.

## Mode 1: Full review (summary)

Details in `references/review-process.md`.

1. **Persona reactions.** React to the draft as each of the 9 personas in `references/personas.md`, adapted to the workforce in the company profile: first emotional reaction, first question, values or guideline concern.
2. **Gap analysis.** Top 3 concerns, impact by employment type and country, values check against the company's own values and their "don'ts", plus a collaboration check where relevant.
3. **Two versions.** Version A for chat (short, async, tagged). Version B for the formal channel (why first, empathetic, documented).
4. **Recommendation.** Which version, which channel, why, and one follow-up action.

## Mode 2: Format draft

1. Clarify scope only if missing (team, period, audience). One round of questions at most.
2. Gather content from whatever the user provides or the assistant can access. If nothing is available, ask for the content.
3. Draft exactly in the format the format file defines.
4. **Quick check** under the draft, 3 to 5 bullets, only reporting problems:
   - Violates or risks one of the company values or "don'ts" in the profile?
   - Clear who it applies to (employment type, country) where it matters?
   - Channel and urgency tag fit the profile's channel rules?
   - Shared credit: are all contributing roles named (e.g. QA next to developers)?
   - Data minimisation: no personal data beyond what is already published internally?
5. Offer the full review in one line if the piece touches people topics.

## Values check (both modes)

Always use the values exactly as named in the company profile (including hashtags or wording). For each value, the profile holds a short essence and optional "don'ts". Name the value a concern touches, e.g. "Conflicts with *Transparency*: the reason for the decision is missing." Never invent values the company hasn't stated, and never fall back to generic values once a profile exists.

Connect to vision and mission only where it is genuine. A rota change does not need a mission statement; a reorg or a strategy shift does.

## Guardrails

- **No personal data in the profile.** Workforce data is aggregated only (team sizes, countries, employment types). Never ask for or store names combined with nationality, health, salary or other personal attributes. Personas are fictional archetypes, never real employees.
- **Applicability.** If a message has contractual, benefit or legal implications, state explicitly who it applies to (e.g. employees, agency or EOR staff, contractors) and in which countries.
- **No invented facts.** Dates, owners, numbers and decisions come from the user. Missing facts become placeholders like `[DATE]` or `[OWNER]`.
- **No em-dashes** in drafts. Use commas, colons or a new sentence.
- **Natural writing:** run the check in `references/natural-writing.md` on every draft and rewritten version before returning it. The required format elements of each format file stay.
- Legal hints are hints, not legal advice. Anything with contractual weight should be checked by a responsible person and, where needed, legal counsel.

## Output

- Mode 1: the four sections in order, then the recommended version ready to copy.
- Mode 2: the draft, then the quick check.
- One line on anything to fill in or double-check.
