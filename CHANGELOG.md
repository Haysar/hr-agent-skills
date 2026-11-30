# Changelog

All notable changes to this collection. Versions per skill are in each `SKILL.md` (`metadata.version`).

## 2026-11-30

### Changed
- **candidate-communication v0.2:** every rejection now gets a real, specific reason at every stage, including CV screening. The skill always asks what is relevant in the profile and what is missing for the role, then writes a 1–2 sentence reason ("relevant + gap" pattern, English and German). New batch mode for screening rounds. New reference file `rejection-reasons.md`.

### Added
- Automatic check on every push and pull request: valid skill frontmatter, identical locale rules in all skills, no em-dashes, `dist/` up to date
- First release (v0.1): `candidate-experience-audit`, `candidate-communication`, `job-ad-writer`, `employment-reference`
- Locale check in every skill (Switzerland, Germany, Austria, international)
- Single-file builds in `dist/` for ChatGPT, Gemini, Microsoft 365 Copilot and other chat tools
