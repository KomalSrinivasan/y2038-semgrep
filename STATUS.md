# STATUS

Updated 2026-12-16.

## Done
- Week 1: 12 Semgrep rules + tests, public at github.com/KomalSrinivasan/y2038-semgrep (MIT, CI green).
- Week 2 scan: 250 top repos (Python/Java/Go/JS/TS), 770 findings, 224 WARNING in 23 repos.
- Triage (Haiku 5.5, $0.07): 113 real, 94 false positive, 14 unsure. Raw results in `results/` (gitignored).
- Hand-checked: playwright, dubbo, dbeaver, uBlock, floci real and unreported. Keycloak already tracked (#11053). WxJava partly fixed (#4129).

- Week 3 PRs opened 2026-12-16 (all from KomalSrinivasan, forks hold the branches):
  - microsoft/playwright issue #44805, PR #44806 (sign Microsoft CLA when the bot asks)
  - apache/dubbo PR #16736
  - dbeaver/dbeaver issue #43490, PR #43491
  - gorhill/uBlock PR #3975

  - semgrep/semgrep-rules PR #4287 (8 rules into the registry; sign Semgrep CLA when asked; registry copy under Semgrep Rules License, own repo stays MIT)
- Drafts ready (gitignored, in results/): writeup.md, linkedin-post.md, registry-pr.md.

- Repo setup (2026-12-16): issue forms, PR template, CONTRIBUTING, CODE_OF_CONDUCT, SECURITY, CODEOWNERS, CI (rules/python/style), dependabot, 12 labels, Discussions, private vuln reporting, main protected (admin bypass), project board https://github.com/users/KomalSrinivasan/projects/3, issues #3 to #9, release v0.1.0.

## Pending
- Work the board: issues #3 to #21 (top picks: #10 GitHub Action, #11 pre-commit, #3 putInt).
- Security (2026-12-16): CodeQL default setup, secret scanning + push protection, Dependabot alerts + security updates, OpenSSF Scorecard (6/10 at start; rises with age and CodeQL history), all actions pinned to SHAs, cubic kept as the only AI reviewer.
- Optional (Komal): register at bestpractices.dev for the CII badge.
- Watch the 5 PRs: CLA bots, review comments, CI.
- When the first PR merges: fill the [UPDATE WHEN MERGED] line, publish writeup on komalvardhan.com (canonical) + Medium cross-post, then the LinkedIn post linking it.
- Scan round 2 done (500 repos total, $0.033 triage). seaweedfs issue opened: https://github.com/seaweedfs/seaweedfs/issues/13988 (offer int64 PR if maintainers agree).
- Rule tweak later: skip int cast written via ByteBuffer.putInt (unsigned-safe until 2106, thingsboard case).
- (done) spendTime noise fixed with word-boundary prefix.
- (done) README rewritten.
- Week 3: PRs, writeup + LinkedIn post (humanize), Semgrep registry submission.

## Blocked
- Nothing.
