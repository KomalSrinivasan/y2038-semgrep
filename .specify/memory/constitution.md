# y2038-semgrep Constitution

## Core Principles

### I. Semgrep Is the Engine
Every check MUST be a Semgrep YAML rule. No custom scanner, parser or AST walker.
Rationale: Semgrep already parses every target language; our value is the patterns.

### II. Every Rule Has a Test
Each rule file MUST ship a sibling test file with at least one `ruleid:` (true positive)
and one `ok:` (false positive guard) annotation. `semgrep --test rules/` MUST pass before commit.

### III. Precision Over Recall
A rule MUST only fire when the value is plausibly a timestamp (time API call, or a name
like `ts`, `epoch`, `expires`, `created_at`). A noisy rule gets narrowed or deleted.
Rationale: false positives kill trust in a scanner faster than misses.

### IV. Lazy by Default (ponytail)
Fewest files, no abstractions, no scaffolding for later. Stdlib and native tools first.
Scripts are single-file Python with no new dependencies unless a rung of the ladder fails.

### V. Scope Is Non-C
C/C++ is out of scope; cppcheck's y2038 addon and the Clang y2k38-checker cover it.
Targets: Python, Java, Go, JavaScript/TypeScript, SQL, protobuf.

## Constraints

- Rule IDs follow `y2038-<lang>-<what>` and severity `WARNING` unless data loss is certain (`ERROR`).
- Every rule message names the 2038-01-19 03:14:07 UTC limit and the fix (64-bit type).
- No em-dashes in any file.
- Paid LLM triage runs (week 2) MUST have a hard cost cap in code and be logged in the credits ledger.

## Development Workflow

- Spec-kit flow: specify, plan, tasks, implement.
- Done means: `semgrep --test rules/` green and `semgrep --validate --config rules/` clean.
- Conventional Commits; Komal is sole author.

## Governance

This constitution overrides other practices in this repo. Amendments edit this file,
bump the version (semver) and note why in the commit message.

**Version**: 1.0.0 | **Ratified**: 2026-12-16 | **Last Amended**: 2026-12-16
