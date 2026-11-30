![HR Agent Skills by Andy Lein](assets/social-preview.png)

# HR Agent Skills by Andy Lein

[![License: MIT](https://img.shields.io/badge/License-MIT-265b8b.svg)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/format-Agent%20Skills-3175b3.svg)](https://agentskills.io)
[![Locales](https://img.shields.io/badge/locales-CH%20%7C%20DE%20%7C%20AT%20%7C%20EN-4a8fcd.svg)](shared/locales.md)

Agent skills for recruiters, HR teams and candidates, built with a candidate experience lens. By a practitioner, not a prompt farm.

Most HR skills on GitHub are generic, US-centric and written by developers. This collection is built by **Andy Lein**: 13+ years in tech recruiting, over a decade at Google, now Head of People & Culture and founder of [Lein – Candidate Experience](https://lein-candidateexperience.ch) in Switzerland.

Every skill is **locale-aware**: it checks the country and language first and applies the right law, spelling and conventions (Switzerland, Germany, Austria, international).

## Skills

### For recruiters and HR

| Skill | What it does | Status |
|---|---|---|
| [candidate-experience-audit](skills/candidate-experience-audit) | Scores your hiring process from the candidate's view, returns the top 3 fixes | ✅ v0.1 |
| [candidate-communication](skills/candidate-communication) | Confirmations, invitations, offers, and rejections with a real reason at every stage | ✅ v0.1 |
| [job-ad-writer](skills/job-ad-writer) | Honest, inclusive, legally compliant job ads | ✅ v0.1 |
| structured-interview-kit | Questions, scorecards and rubrics for structured interviews | 🔜 |
| recruiting-privacy-check | GDPR / revDSG check for your application process | 🔜 |
| [employment-reference](skills/employment-reference) | Decode and draft German, Swiss and Austrian employment references (Arbeitszeugnis), with built-in legal checklist | ✅ v0.1 |
| [internal-comms-expert](skills/internal-comms-expert) | Drafts and stress-tests internal comms against 9 employee personas and your own company values (asks for values, vision and mission on first use) | ✅ v0.1 |
| [interviewer-coach](skills/interviewer-coach) | Reviews interview transcripts and writes a developmental coaching report for the interviewer (STAR, depth follow-up, competency-based questions) | ✅ v0.1 |
| [okr-kr-crafting](skills/okr-kr-crafting) | Turns retro outcomes into Key Results in a problem-solution format with verifiable Definitions of Done | ✅ v0.1 |
| [birthday-wishes](skills/birthday-wishes) | Personal, specific birthday messages for colleagues, never mentioning age, with an optional animated GIF | ✅ v0.1 |

### Tool-specific skills

Skills built for one HR system, for teams that use it. Common in the DACH region.

| Skill | What it does | Status |
|---|---|---|
| [personio-document-template](skills/personio-document-template) | Turns Word documents into Personio document templates (placeholders, gender variables, text blocks, e-signature fields), builds new ones and repairs templates that fail on upload. Includes local validation scripts | ✅ v0.1 |

Personio is a trademark of its owner. This collection is not affiliated with or endorsed by Personio.

### For candidates

| Skill | What it does | Status |
|---|---|---|
| resume-review | Reviews and tailors a resume against 10 best practices | 🔜 |
| interview-prep | Behavioral and role-related interview preparation | 🔜 |
| offer-negotiation | Understand and negotiate a job offer | 🔜 |
| first-90-days | 30-60-90 day plan for a new role | 🔜 |

## Works with any AI assistant

The skills follow the open [Agent Skills](https://agentskills.io) standard (`SKILL.md`), so the same folder works in Claude, OpenAI Codex, GitHub Copilot, Gemini CLI, Cursor and many more. For chat tools that can't load skill folders, every skill also ships as a single file in [`dist/`](dist).

| Where you work | How to install |
|---|---|
| Any agent with the skills CLI | `npx skills add Haysar/hr-agent-skills` |
| Claude Code | Copy a skill folder to `~/.claude/skills/`, or paste the GitHub link and ask it to install the skill |
| Claude app | Zip the skill folder and upload it under Settings → Capabilities → Skills |
| OpenAI Codex | Copy to `~/.codex/skills/` |
| GitHub Copilot (VS Code) | Copy to `.github/skills/` in your repo or `~/.copilot/skills/` |
| Gemini CLI | Copy to `~/.gemini/skills/` |
| ChatGPT Custom GPT, Gemini Gem, Microsoft 365 Copilot agent | Upload `dist/<skill>.md` as knowledge, set instructions to: *Follow the skill in `<skill>.md` for every request.* |
| Any other chatbot | Paste `dist/<skill>.md` at the start of the chat |

## How the skills are built

- One folder per skill, with a `SKILL.md` and optional `references/`
- Each skill is self-contained and works on its own
- Every skill starts with a locale check (`references/locales.md`, master copy in [`shared/`](shared/locales.md))
- Skills that write for people run a natural writing check before returning text (`references/natural-writing.md`), so drafts don't sound like a chatbot
- Instructions in plain Markdown with no vendor-specific tools, so every assistant can follow them
- Some skills include optional helper scripts in `scripts/` (e.g. the birthday GIF). They run locally, need no internet, and every skill works without them
- Legal hints are hints, not legal advice. Skills that touch legal documents label every output as a draft or interpretation

## Contributing

Issues and pull requests are welcome, especially country profiles beyond DACH. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Training

Want your interviewers to get better at structured, competency-based interviews? The `interviewer-coach` skill is a good start. For hands-on training, see Andy's courses at [lein-candidateexperience.ch](https://lein-candidateexperience.ch/en/kurse).

## Disclaimer

These skills support HR work. They don't replace human judgment, and they are not legal advice. Employment law differs by country and changes over time. Anything with legal weight, such as rejections, employment references or offers, must be checked and signed off by a responsible person at the employer, and by legal counsel where needed. Skills that touch legal documents label every output as a draft or an interpretation.

## Credits

- The natural writing check used by `candidate-communication`, `job-ad-writer`, `internal-comms-expert` and `birthday-wishes` ([`shared/natural-writing.md`](shared/natural-writing.md)) is adapted from [Humanizer](https://github.com/blader/humanizer) by blader (MIT License), which builds on Wikipedia's "Signs of AI writing" guide.

## Changelog

See [CHANGELOG.md](CHANGELOG.md).

## Contact

Andy Lein, [Lein – Candidate Experience](https://lein-candidateexperience.ch/en), Switzerland. Questions, ideas or a skill you'd like to see: [open an issue](https://github.com/Haysar/hr-agent-skills/issues/new/choose).

## License

MIT. Use it, fork it, improve it. A mention is appreciated.
