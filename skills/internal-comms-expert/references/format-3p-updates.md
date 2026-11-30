# Format: 3P update (Progress, Plans, Problems)

Tells leadership and colleagues what a team did, what it will do next and what slows it down. The reader knows the company but not the team's daily work and should be done in 30 to 60 seconds. That is why the format stays strict.

## Scope

- **Team:** confirm before writing. If not stated, ask.
- **Period:** usually one week. Progress and Problems cover the past week, Plans the next. Confirm if unclear.
- **Granularity scales with team size:** a single team reports "shipped X"; a company-wide 3P reports "closed quarterly planning" or "welcomed 3 new colleagues".

## Gather information

From whatever the user provides or the assistant can access: team chat updates, tasks moved to done, goal or OKR progress, decisions published, important non-recurring meetings. If nothing is available, ask the user what to cover.

## Format

Use exactly this, nothing more. Pick one emoji that fits the team and the week.

```
[emoji] [Team name] ([dates, e.g. 15-19 Sep 2026])
Progress: [1-3 sentences]
Plans: [1-3 sentences]
Problems: [1-3 sentences]
```

- 1 to 3 sentences per section, matter-of-fact.
- Numbers where they exist (tasks closed, goal progress, hires, response times).
- Problems names blockers, not people ("Waiting for vendor API access", not "X hasn't delivered").
- No real problems: write "No blockers this week." Don't invent one.

## Example

```
🚀 Checkout team (15-19 Sep 2026)
Progress: Released the new quote flow to all users; conversion up 4% vs. last week. Closed 18 of 22 sprint tasks.
Plans: Start the payment provider migration (Q4 goal 2.1) and finish the accessibility fixes from the last audit.
Problems: Staging is unstable after the infrastructure change and costs about 1h per day per developer; the platform team expects a fix by Wednesday.
```

## Quick check

- Readable in under 60 seconds?
- Numbers where possible?
- No blame language in Problems?
- Correct formatting for the target channel (e.g. `*bold*` in Slack)?
