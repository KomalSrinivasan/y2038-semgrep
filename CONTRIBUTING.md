# Contributing

Thanks for helping. The most useful contributions, in order:

1. **False positives.** A rule fired on safe code. Open an issue with the snippet, or send a PR that adds it as an `ok:` case and narrows the rule.
2. **Missed bugs.** Real 32-bit timestamp code that no rule catches. Same idea, as a `ruleid:` case.
3. **New languages.** Kotlin, C#, Rust, Swift and Avro schemas are all open.

## How rules are laid out

```
rules/<lang>/y2038-<lang>-<what>.yaml   # the rule
rules/<lang>/y2038-<lang>-<what>.<ext>  # its test file, same name
```

In the test file, put `// ruleid: <id>` (or `#` for Python and SQL) on the line above code that must be flagged, and `// ok: <id>` above code that must not be.

## Before you open a PR

```bash
semgrep --validate --config rules/
semgrep --test rules/
uvx ruff check scan/
```

CI runs the same checks on every PR.

## Ground rules

- Precision over recall. If a rule gets noisy, narrow it or drop it. A timestamp hiding in a variable called `x` can be missed.
- Every message names the limit (2038-01-19 03:14:07 UTC) and the fix.
- Keep it small. One rule per file, no helper scripts unless a rule can't be written without one.

By contributing you agree your work is released under the MIT license.
