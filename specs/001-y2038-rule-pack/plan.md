# Implementation Plan: Y2038 Rule Pack

**Branch**: `001-y2038-rule-pack` | **Date**: 2026-12-16 | **Spec**: [spec.md](spec.md)

## Summary

Semgrep YAML rules, one file per rule, each with a same-named annotated test file. No code.

## Technical Context

**Language/Version**: Semgrep 1.189 rule YAML
**Primary Dependencies**: semgrep (only)
**Storage**: N/A
**Testing**: `semgrep --test rules/` and `semgrep --validate --config rules/`
**Target Platform**: any machine with Semgrep
**Project Type**: rule pack (single project)
**Performance Goals**: scans a 100k-line repo in under a minute (Semgrep default)
**Constraints**: precision over recall; no em-dashes
**Scale/Scope**: about 12 rules, 6 languages

## Constitution Check

| Principle | Status |
|---|---|
| I. Semgrep is the engine | PASS, YAML only |
| II. Every rule has a test | PASS, enforced by tasks |
| III. Precision over recall | PASS, time-API or time-name gating per rule |
| IV. Lazy by default | PASS, no scripts this feature |
| V. Scope is non-C | PASS |

Post-design re-check: PASS.

## Project Structure

```text
rules/
  python/  java/  go/  javascript/  sql/  protobuf/
    y2038-<lang>-<what>.yaml
    y2038-<lang>-<what>.<ext>     # test file, same basename
README.md
```

Skipped: data-model.md (entities are in spec), contracts/ (rule YAML is the contract).
