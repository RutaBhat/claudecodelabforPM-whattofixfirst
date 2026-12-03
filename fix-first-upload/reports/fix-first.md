# Fix-first readout

Scored with the CLAUDE.md rubric: priority = affected filers x severity / eng-weeks. Post window Tue Mar 3 - Mon Mar 9, 2026; pre window Tue Feb 24 - Mon Mar 2, 2026.

## Ranking

| Rank | Issue | Team | Severity | Affected filers | Eng-weeks | Priority |
|---|---|---|---|---|---|---|
| 1 | w2_photo_step | Mobile | 3 | 8,700 | 2 | 13,050 |
| 2 | refund_status_repeat_views | Post-filing | 1 | 6,400 | 1 | 6,400 |
| 3 | sign_in_code_delay | Identity | 1 | 21,000 | 4 | 5,250 |
| 4 | state_pricing_pause | Pricing & packaging | 2 | 3,900 | 3 | 2,600 |

Sources: affected filers and severity from `data/usage_by_issue.csv`; eng-weeks, team and fix from `data/backlog.csv`.

## How each issue scored

1. **w2_photo_step** — severity 3 (filers_stopped rose by 8,700 (4,000 to 12,700) > 1,000; `data/usage_by_issue.csv`). Affected 8,700 (`data/usage_by_issue.csv`) x 3 / 2 eng-weeks (`data/backlog.csv`) = 13,050. Fix: Fix silent failure in Android W-2 photo capture (26.4 camera change) (`data/backlog.csv`).
2. **refund_status_repeat_views** — severity 1 (median_delay_hours 0 < 24; stopped rise 0 <= 1,000; `data/usage_by_issue.csv`). Affected 6,400 (`data/usage_by_issue.csv`) x 1 / 1 eng-weeks (`data/backlog.csv`) = 6,400. Fix: Rewrite refund-status page: show the stage and the expected date (`data/backlog.csv`).
3. **sign_in_code_delay** — severity 1 (median_delay_hours 0.1 < 24; stopped rise 560 <= 1,000; `data/usage_by_issue.csv`). Affected 21,000 (`data/usage_by_issue.csv`) x 1 / 4 eng-weeks (`data/backlog.csv`) = 5,250. Fix: Move sign-in codes to the new SMS provider, add an email fallback (`data/backlog.csv`).
4. **state_pricing_pause** — severity 2 (median_delay_hours 31 >= 24; `data/usage_by_issue.csv`). Affected 3,900 (`data/usage_by_issue.csv`) x 2 / 3 eng-weeks (`data/backlog.csv`) = 2,600. Fix: Show the state add-on price up front, before the state interview (`data/backlog.csv`).

## Capacity

One sprint = 3 eng-weeks (CLAUDE.md). Taking issues in rank order while they fit: w2_photo_step, refund_status_repeat_views = 3 eng-weeks.

<!-- ranking: w2_photo_step,refund_status_repeat_views,sign_in_code_delay,state_pricing_pause -->