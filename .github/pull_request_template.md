## What this changes

<!-- One or two lines. Link the issue if there is one: Fixes #123 -->

## Checklist

- [ ] Each new or changed rule has a test file next to it with at least one `ruleid:` and one `ok:` line
- [ ] `semgrep --test rules/` passes
- [ ] `semgrep --validate --config rules/` passes
- [ ] Rule message names the 2038-01-19 03:14:07 UTC limit and the 64-bit fix
- [ ] No em dashes
