---
name: interviewer-coach
description: "Analyzes interview transcripts to coach interviewers on competency-based, STAR-structured interviewing. Produces a developmental coaching report for the interviewer (not an assessment of the candidate): what went well, growth areas with quoted examples and better alternative questions, and one focus for next time. Use when HR, a recruiter or a hiring manager shares an interview transcript plus a job description and wants feedback on how well the interview was conducted, asks for an interview quality review, interviewer feedback, STAR coaching, or 'did the interviewer ask good questions'."
license: MIT
metadata:
  author: Andy Lein
  version: "0.1"
---

# Interviewer Coach

Helps HR review an interview transcript and prepare a coaching report for the interviewer. The goal is better **competency-based, STAR-structured interviews**. The tone is always coaching and developmental, never punitive.

## Step 0: Locale

Read `references/locales.md` and determine country and output language before anything else.

## Step 1: Inputs

Ask for, then read everything before analysing:
1. **Interview transcript** (any format: PDF, text, AI meeting notes). Primary source.
2. **Job description** for the role. Used to judge whether questions targeted the role's real competencies.
3. **Candidate resume** (optional). Shows whether the interviewer engaged with the candidate's background.

On first use, also ask once: **What interview standard does your company use?** (e.g. competency-based behavioral interviews with STAR, a named interview type, a question bank). If the user has none, use the default standard in `references/interview-standard.md` and say so in one line. If the company has its own interview guide or training, ask for a link to put under Resources.

**Data minimisation:** transcripts contain candidate data. Use it only for this analysis. Refer to "the candidate", never by name, in the report. Name the interviewer only if the user does.

## Step 2: Analyse

Load `references/interview-standard.md` (what good looks like and the anti-patterns). Work through the transcript exchange by exchange:

1. **Classify the question:** behavioral (STAR-compatible), tools-based, hypothetical, or other.
2. **Assess depth follow-up:** did the interviewer probe a high-level answer, or move on?
3. **Check STAR completeness:** for STAR-style questions, were all four elements explored, or only Situation and Action?
4. **Note positive moments:** good probes, competency-focused questions, sensible pivots.

Collect:
- **Exact quotes of the interviewer's words** for every observation. Never generalise without a transcript anchor.
- A **pattern summary:** is the issue systemic (e.g. every question tools-based) or situational (good on topic one, lost structure on topic two)?

## Step 3: Draft for review (always first)

Produce the full report as an **editable draft** for HR, in whatever document tool the user prefers (shared doc, wiki page, or plain text). HR reviews and adjusts it before anything goes to the interviewer. Structure: see `references/report-structure.md`.

End with one line: the draft is ready to edit, and a final PDF can follow on request.

## Step 4: Final version (only on request)

Only when the user explicitly asks ("create the PDF", "final version"), produce the final document from the latest, possibly edited, draft. If the draft was edited elsewhere, use the edited text. Layout: clean internal document, clear section headings, transcript quotes indented and italic, margins about 2 cm, footer "Confidential, [COMPANY NAME] People & Culture" with page number. Use the company's brand colours if the user provides them; otherwise neutral dark blue headings and near-black body text.

## Framing rules

- The report is about the **interviewer's technique**, not the candidate's suitability. Never conflate the two.
- If the interviewer's own feedback says "answers stayed high-level" or "not senior enough", check whether they actually probed for depth. If not, name it gently: "The feedback on the candidate's depth may be worth revisiting. We can't tell whether the candidate lacks depth or whether the interview didn't create the conditions to surface it."
- Protect the candidate: don't use this report to draw conclusions about them.
- Always include "What went well". A report without it reads as an attack.
- Write it to help HR prepare a thoughtful coaching conversation, not as a document the interviewer reads cold.
- No em-dashes in the report.
