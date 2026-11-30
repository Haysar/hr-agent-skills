# First-run setup: company profile

Run this the first time the skill is used, or when the user wants to update the profile. Keep it short and friendly: the user wants a message drafted, not a workshop.

If the user already pasted a draft, say in one line that you need the company's values once so the review fits their culture, then start.

## Round 1: required (always ask)

Ask these in one message. Let the user paste text, a link or a document instead of typing.

1. **Company name** and, if used, what employees call themselves (e.g. "Acmers").
2. **Core values.** For each value: its name exactly as used internally (including hashtags), and one sentence on what it means. If they have them, also what each value rules out ("don'ts").
3. **Vision.** Where the company wants to be in the long run (one or two sentences).
4. **Mission.** What the company does, for whom, and why (one or two sentences).

Rules:
- Use the user's wording. Don't polish, merge or rename values.
- If a value has no explanation, ask once for one sentence. If the user doesn't want to give one, save the name only and derive nothing.
- If the company has no defined values, vision or mission, say so plainly and offer two options: continue with a neutral baseline (the universal "don'ts" in `comms-guidelines.md`) and mark the profile as `values: not defined`, or pause while they define them. Never invent values for them.
- If the user pastes a long culture document, extract the values, vision and mission, show the extraction, and ask for a yes or corrections before saving.

## Round 2: optional (ask in one message, offer defaults)

Say that these improve the review and that "skip" uses the defaults.

| Topic | Ask for | Default if skipped |
|---|---|---|
| Size and workforce | Approximate headcount; aggregated split by team or function, countries, employment types (employees, EOR or agency staff, contractors) | Persona set as defined in `personas.md`, applicability hint always shown |
| Working language | Language for company-wide communication | Language of the user's request |
| Channels | Which tool is used for chat, documentation, tasks, formal HR announcements, email | Generic channel matrix in `comms-guidelines.md` |
| Conventions | Urgency tags, async message structure, response times | Defaults in `comms-guidelines.md` |
| Sensitive areas | Topics that currently need extra care (e.g. a reorg, a collaboration issue between two roles) | None |

Data rule: ask for **aggregated** numbers only. If the user starts pasting an employee list with names, stop them, explain that counts per team, country and employment type are enough, and don't store the list.

## Save the profile

Fill in `company-profile-template.md` and save it, trying these options in order:

1. **Write `references/company-profile.md`** into this skill folder, if the assistant can write files there.
2. **Write `company-profile.md`** into the user's project or workspace folder, if the assistant can write files there.
3. **Save it to the assistant's memory, project knowledge or custom instructions**, if available.
4. **Otherwise**, show the finished profile in one code block and tell the user how to keep it: save it as `references/company-profile.md` in the skill folder, or paste it at the start of the next conversation.

Then confirm in one line where it was saved and continue with the original request in the same reply.

## Updating

When the user says the values, vision, mission or workforce changed: show the current entry, ask for the new one, update only that part, set `last_updated` to today, and save it in the same place it was loaded from.
