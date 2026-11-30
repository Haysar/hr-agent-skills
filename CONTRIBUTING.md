# Contributing

Thanks for helping make hiring better for candidates.

## Ideas and bugs
Open an issue. Describe the situation (country, role type, what went wrong or what's missing).

## New country profiles
Edit `shared/locales.md` and copy the change into each skill's `references/locales.md` (run `scripts/sync-shared.sh`). Add a source for every legal statement.

## Shared files
`shared/locales.md` goes into every skill. `shared/natural-writing.md` goes into every skill that writes text for people: mention `references/natural-writing.md` in the SKILL.md and run `scripts/sync-shared.sh`. Never edit the copies in `skills/*/references/`, only the files in `shared/`.

## New skills
- One folder in `skills/` with a `SKILL.md` (frontmatter: `name`, `description`)
- Start with "Step 0: Locale"
- Keep `SKILL.md` under ~150 lines; move detail into `references/`
- Use plain Markdown and no vendor-specific tool names, so the skill works in every assistant
- Run `python3 scripts/build-dist.py` to refresh the single-file builds
- Run `python3 scripts/validate.py` before you push. The same check runs automatically on every push and pull request
- Show one example input and output in the pull request

## Principles
- Candidate time is the main currency
- Evidence over opinion
- No invented numbers or benchmarks
- No em-dashes in user-facing drafts
