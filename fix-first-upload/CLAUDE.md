# fix-first: product team house rules

Practice project for the Claude Code hands-on lab. All data is synthetic: no real filers, customers, products or figures.

## The situation
- Release 26.4 of our tax-filing app shipped on **Tue Mar 3, 2026**.
- "Since the release" or "this week" means the post window: **Tue Mar 3 - Mon Mar 9, 2026**. "Before the release" means the pre window: **Tue Feb 24 - Mon Mar 2, 2026**. Read them that way, whatever today's date is.
- Roadmap review: **Thu Mar 12, 2026**. Capacity: one sprint = **3 eng-weeks**.

## What the data means
- `data/feedback_daily.csv`: support tickets and app reviews per day, theme and platform (`window` = pre or post). `one_star` applies to reviews only.
- `data/usage_by_issue.csv`: product analytics per issue, window and platform. `filers_hit` ran into it; `filers_stopped` quit and didn't return within 7 days; `filers_finished` filed anyway; `median_delay_hours` is the extra time it took them.
- `data/backlog.csv`: the candidate fix for each issue, its effort in eng-weeks and the owning team. `feedback_theme` links an issue to its theme in the feedback data.
- `data/photo_step_daily.csv`: daily completion of the W-2 photo step on iOS and Android.
- `data/ticket_samples.csv`: 240 sample tickets with their text. Some include customer contact details.

## How we prioritize (the rubric)
priority = affected filers x severity / eng-weeks
- Affected filers come from usage data, never from ticket or review counts. Use `filers_hit` in the post window, except for severity 3, where affected = `filers_stopped` (post) minus `filers_stopped` (pre), all platforms together.
- Severity: **3** blocks filing (`filers_stopped` rose by more than 1,000 from the pre window); **2** delays filing (otherwise, if `median_delay_hours` is 24 or more); **1** annoyance (everything else).
- Ties: the smaller fix goes first.

## Conventions
- Numbers first. Every number names the file it came from.
- `data/` is read-only. Working files go in `analysis/`; anything shared goes in `reports/`.
- Never copy customer names, emails or phone numbers into anything shared. Paraphrase, or quote 12 words at most with details masked.
- Show results visually when you can: a chart or a one-page HTML view.
