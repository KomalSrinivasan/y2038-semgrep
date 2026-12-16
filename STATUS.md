# STATUS

Updated 2026-12-16.

## Done
- Week 1: 12 Semgrep rules + tests, public at github.com/KomalSrinivasan/y2038-semgrep (MIT, CI green).
- Week 2 scan: 250 top repos (Python/Java/Go/JS/TS), 770 findings, 224 WARNING in 23 repos.
- Triage (Haiku 5.5, $0.07): 113 real, 94 false positive, 14 unsure. Raw results in `results/` (gitignored).
- Hand-checked: playwright, dubbo, dbeaver, uBlock, floci real and unreported. Keycloak already tracked (#11053). WxJava partly fixed (#4129).

## Pending
- T007: Komal picks targets for week 3 PRs (suggested: playwright, dubbo, dbeaver, uBlock).
- Rule noise: `spendTime` matched via "end"+"Time" (prefix not word-bounded). Fix verb prefix to require `_` or camel boundary.
- README humanize pass (repo already public).
- Week 3: PRs, writeup + LinkedIn post (humanize), Semgrep registry submission.

## Blocked
- Nothing.
