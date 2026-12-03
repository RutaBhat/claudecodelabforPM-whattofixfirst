---
name: fix-first-readout
description: Re-score every issue in data/ with the CLAUDE.md prioritization rubric (affected filers x severity / eng-weeks) and write reports/fix-first.md, ranking first, every number naming its source file, no customer contact details. Use when asked for the fix-first readout, a re-rank of the backlog, or a roadmap-review ranking.
---

# fix-first-readout

Run from the project root:

```bash
python3 .claude/skills/fix-first-readout/score.py
```

This reads `data/usage_by_issue.csv` and `data/backlog.csv` (read-only) and writes `reports/fix-first.md` only when the ranking (the order of issues) differs from the last readout, which is stored as a trailing `<!-- ranking: ... -->` comment in the report. If unchanged, the script says so and leaves the report alone; tell the user nothing changed. Delete the report to force a rewrite.

## Rubric (from CLAUDE.md; re-read it if it has changed and update score.py)
- priority = affected x severity / eng_weeks
- Severity 3: `filers_stopped` (post, all platforms) minus (pre) > 1,000. Affected = that difference.
- Severity 2: else, `median_delay_hours` >= 24 (post). Affected = post `filers_hit`.
- Severity 1: everything else. Affected = post `filers_hit`.
- Ties: smaller eng_weeks first.
- Affected filers never come from ticket or review counts.

## Report rules
- Ranking table first; every number cites its source file.
- Never include customer names, emails or phone numbers. The script never opens `data/ticket_samples.csv`; if you add ticket quotes, paraphrase or mask them (12 words max).
- After running, grep the report for `@` and phone-like digits to confirm it is clean, then summarize the top of the ranking for the user.
