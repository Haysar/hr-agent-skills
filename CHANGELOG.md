# Changelog

All notable changes to this collection. Versions per skill are in each `SKILL.md` (`metadata.version`).

## 2026-11-30

### Added
- **interviewer-coach v0.1:** reviews an interview transcript against the company's interview standard (default: competency-based interviews with STAR) and writes a developmental coaching report for the interviewer: what went well, growth areas with quoted examples and better questions, one focus for next time. Candidate data is minimised.
- **okr-kr-crafting v0.1:** drafts Key Results in a narrative problem-solution format with verifiable Definitions of Done, checks them against the company's OKR rules (asked on first use) and turns retro outcomes into KR candidates.
- **personio-document-template v0.1 (tool-specific):** converts Word documents into Personio document templates or builds them from scratch, with a data-protection check first and local scripts that validate placeholder syntax before upload. Listed in a new README section for tool-specific skills.
- **birthday-wishes v0.1:** writes specific, warm birthday messages for colleagues in a five-beat structure, never mentions age and never asks for dates of birth. Optional animated GIF via a local Python script. Asks everything in one message, and runs a natural writing check on every draft, adapted from Humanizer by blader (MIT).
- **internal-comms-expert v0.1:** company-neutral version of an internal communications agent. On first use it asks for the company's core values, vision and mission (plus optional aggregated workforce data, channels and conventions) and saves them as a company profile. HR and people messages get a 9-persona review, gap analysis against the company's own values, two rewritten versions and a channel recommendation. Format drafts for 3P updates, newsletters, FAQs, status, leadership and incident reports. Saved company profiles are git-ignored.
- Automatic check on every push and pull request: valid skill frontmatter, identical locale rules in all skills, no em-dashes, `dist/` up to date
- First release (v0.1): `candidate-experience-audit`, `candidate-communication`, `job-ad-writer`, `employment-reference`
- Locale check in every skill (Switzerland, Germany, Austria, international)
- Single-file builds in `dist/` for ChatGPT, Gemini, Microsoft 365 Copilot and other chat tools

### Changed
- **candidate-communication v0.2:** every rejection now gets a real, specific reason at every stage, including CV screening. The skill always asks what is relevant in the profile and what is missing for the role, then writes a 1–2 sentence reason ("relevant + gap" pattern, English and German). New batch mode for screening rounds. New reference file `rejection-reasons.md`.
