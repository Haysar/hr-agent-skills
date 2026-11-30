---
name: candidate-communication
description: "Writes candidate-facing messages for every stage of the hiring process: application confirmation, interview invitation, status update, delay notice, rejection (always with a real, specific reason, at every stage), offer, and withdrawal. Use when a recruiter, hiring manager or HR person needs to write to an applicant or candidate, wants to improve their rejection or email templates, or needs to tell a candidate bad news without damaging the employer brand."
license: MIT
metadata:
  author: Andy Lein
  version: "0.3"
---

# Candidate Communication

Every message a candidate receives either builds or burns the employer brand. This skill writes messages that are clear, human and legally safe.

## Step 0: Locale

Read `references/locales.md`. Country decides legal wording (especially for rejections); language decides spelling, salutation and closing.

## Step 1: Identify the message

Determine the message type and gather only what is needed:

| Type | Needs |
|---|---|
| Confirmation | Role, next steps, realistic timeline, contact person |
| Interview invitation | Date/time options, format, duration, interviewers with roles, how to prepare, what to bring |
| Status update / delay | Honest reason (in general terms), new timeline |
| Rejection (any stage) | Role, stage reached, **what is relevant** in the profile, **what is missing** for this role. See Step 1b |
| Offer | Components, deadline that respects the candidate, contact for questions |
| Withdrawal (role closed / put on hold) | What happened, whether they stay in consideration (with consent) |

If key facts are missing (date, names), use clear placeholders like `[DATE]` rather than inventing them.

## Step 1b: Rejection reason (mandatory for every rejection)

Every candidate gets a real reason, at every stage, including CV screening. "We decided to move forward with other candidates" alone is never acceptable.

Before writing any rejection, always ask the user these two questions (unless already answered):

1. **What is genuinely relevant in this profile?** (e.g. industry, a skill, a type of company, a project)
2. **What is missing for this role?** It must be a requirement of the job, ideally from the job ad or scorecard (e.g. people leadership, a technology, a language level, a certain depth of experience)

Never invent either answer and never fall back to a generic reason. If the user doesn't know, say the rejection can't be written honestly yet and suggest checking the CV against the job ad's must-haves.

Then turn the answers into a 1–2 sentence reason using `references/rejection-reasons.md`: appreciation for the relevant part, then the true gap, tied to this role and this point in time. High level is fine; vague is not.

For several candidates at once (e.g. a list from screening), ask the two questions per candidate in one table and return one reason line per candidate.

## Step 2: Write

Principles:
- **Lead with the news.** A rejection says so in the first two sentences. No three paragraphs of thanks first.
- **Specific beats polite.** "Your system design answer covered scaling well, but we needed deeper experience with event-driven architecture" helps; "we had many strong candidates" does not.
- **Respect effort proportionally.** The further the candidate got, the more personal the message. After a final round, recommend a phone call and provide a short call script plus the follow-up email.
- **One clear next step** at the end.
- No em-dashes. No corporate filler ("we regret to inform you", "after careful consideration" as an opener).
- Before returning, run the natural writing check in `references/natural-writing.md` and fix every hit.
- Format details for scheduling messages: put **dates** and **interviewer names** in bold, interview names in *italics* (e.g. *Role Related Knowledge Interview*).

## Step 3: Legal safety check (rejections)

Before returning a rejection, check `references/rejection-guardrails.md`. The gap must be a job requirement; the appreciation must be true. Never mention protected characteristics, even positively.

## Output

1. The message, ready to send (subject line for emails).
2. If it's a rejection after interviews: a 5-line call script.
3. One line on anything the user should fill in or double-check.
