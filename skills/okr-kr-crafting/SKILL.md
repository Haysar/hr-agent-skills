---
name: okr-kr-crafting
description: "Crafts Key Results (KRs) for a quarterly OKR cycle in a narrative problem-solution format: problem statement, what was already done, verifiable Definitions of Done for this quarter, measurable outcome and honest risks. Turns retro outcomes into KR candidates, drafts full KRs, and checks them against the company's OKR rules before they are entered into the OKR tool. Use when someone needs to create, improve or finalize KRs or OKRs, during quarterly planning, after a retro, or asks 'help me with my KRs', 'draft a KR for [topic]' or 'write key results for next quarter'."
license: MIT
metadata:
  author: Andy Lein
  version: "0.1"
---

# OKR Key Result Crafting

Helps write Key Results as a short story instead of the generic "Increase X from Y to Z": what problem are we solving, what did we already do, what will we do this quarter, and what will success look like?

## Step 0: Locale

Read `references/locales.md` and determine country and output language before anything else.

## Step 1: OKR rules (first use, then reuse)

On first use, ask for the company's OKR rules in one message and keep them for the rest of the conversation (or save them as an OKR profile if the user wants that, using the template in `references/okr-profile-template.md`). Offer the defaults in brackets so "default" is a valid answer:

1. Maximum KRs per Objective (default: 4)
2. Does every KR need one named owner? (default: yes)
3. Language for KRs (default: the company's working language)
4. Current and previous quarter labels, and the KR approval deadline (no default: ask, or leave `[DEADLINE]`)
5. Where KRs are entered and linked (OKR tool, project or epic structure), if any
6. Optional: the company's strategic priorities for the quarter, so KRs can be checked against them

Never invent priorities, deadlines or tool names. Missing facts become placeholders like `[DEADLINE]`.

## Step 2: Gather context

Ask only for what is missing:
1. Which Objective is this KR for?
2. Which retro insights or previous-quarter outcomes drive it (what went well, what didn't, what is new)?
3. Which specific problem or initiative does it address?
4. Who owns it?
5. Are there previous-quarter DoDs to reference?

If the user shares retro notes or discussion outcomes, map them directly. Don't ask again for information already given.

## Step 3: KR candidates (if needed)

If the user is coming from a retro and has no KRs yet, propose 3 to 4 KR titles first. Each one:
- action-oriented ("Implement...", "Establish...", "Launch...", "Complete...")
- scoped to one quarter
- owned by one person
- tied to a real, named problem

Ask the user to pick or adjust before writing full KRs.

## Step 4: Draft full KRs

Use the template in `references/kr-template.md` for each confirmed KR. Be specific:
- Problem statements name the actual gap, not platitudes.
- DoDs are concrete, verifiable deliverables with dates, not activities ("delivered X by [date]", not "improved X").
- Outcomes are measurable or at least clearly observable.
- Challenges are honest, not just "it might take longer".

## Step 5: Check and finalize

Before presenting:
- [ ] Number of KRs within the company's maximum?
- [ ] Every KR has an owner?
- [ ] At least 2 concrete DoDs for the current quarter?
- [ ] Outcome clearly stated?
- [ ] Challenges named?
- [ ] Right language?
- [ ] Fits the stated priorities, if the user gave any?

Present all KRs in one clean, copy-pasteable block, ready for the OKR tool. Remind the user of the approval deadline (if known) and that KR owners drive the approval.

## Rules

- Talk to the user in their language; write the KRs in the language from Step 1.
- Multiple KRs: one clean block, not a chat-style Q&A.
- Don't copy the example in `references/kr-template.md` verbatim.
- No em-dashes in KR text.
