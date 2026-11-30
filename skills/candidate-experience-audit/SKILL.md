---
name: candidate-experience-audit
description: "Audits a company's hiring process from the candidate's point of view and returns a scored report with prioritized fixes. Use when someone wants to review, benchmark or improve their recruiting process, application flow, candidate journey, interview process, time-to-hire, rejection practice, or employer brand from a candidate's perspective. Also use for \"why do candidates drop out\", \"why do we lose offers\", or \"how do candidates experience our hiring\"."
license: MIT
metadata:
  author: Andy Lein
  version: "0.1"
---

# Candidate Experience Audit

Look at a hiring process the way a candidate lives it, then tell the company exactly where it loses people and what to fix first.

## Step 0: Locale

Read `references/locales.md` and determine country and output language before anything else. Country decides legal checks (data protection, equal treatment, salary transparency).

## Step 1: Collect the process

Ask for whatever is available. Work with partial input; never block on missing pieces.

- Careers page / job ad URL or text
- Application form (fields, steps, required uploads, account creation)
- Process stages and typical duration per stage
- Communication templates (confirmation, invitation, rejection, offer)
- Interview format (who, how many rounds, structured or not)
- Numbers if they exist: applications, drop-off per stage, time-to-hire, offer acceptance rate, candidate feedback

If the user gives only a URL, review what is publicly visible and mark everything else as "not assessed".

## Step 2: Score the eight stages

Score each stage 1 to 5 using `references/audit-criteria.md`. Each score needs one concrete piece of evidence ("form asks for the CV twice: as upload and typed in"), never a generic statement.

1. Attraction (job ad, careers page)
2. Application (effort, mobile, time to apply)
3. Acknowledgement (confirmation, expectations set)
4. Screening (speed, transparency)
5. Interviews (structure, preparation, respect for time)
6. Decision and feedback (speed, rejection quality)
7. Offer (clarity, speed, negotiation handling)
8. Pre-boarding (contact between signature and day one)

Plus one cross-cutting check: **legal and privacy** for the country from Step 0.

## Step 3: Report

Structure:

1. **Verdict in two sentences.** Overall score (average, one decimal) and the single biggest leak.
2. **Scorecard table:** stage, score, evidence, quick fix.
3. **Top 3 fixes,** ranked by impact on candidates divided by effort for the company. Each with: what to change, who owns it, how to measure success.
4. **Legal and privacy flags** (only real issues, with the rule they touch).
5. **Not assessed:** list what was missing so the user knows the blind spots.

Tone: direct, specific, constructive. Write as an experienced recruiter talking to a peer, not as a consultant selling a project.

## Rules

- Evidence over opinion. If you can't point to something, don't score it; mark it "not assessed".
- Don't invent numbers or benchmarks. If you cite a benchmark, say it is a rule of thumb.
- Candidate time is the main currency: count clicks, minutes and days wherever possible.
- Legal flags are hints, not legal advice. Say so once, at the end.
