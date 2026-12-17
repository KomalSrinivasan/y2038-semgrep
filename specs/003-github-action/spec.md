# Feature Specification: GitHub Action

**Created**: 2026-12-17 | **Status**: Done | **Issue**: #10

## User story (P1)

A maintainer adds `uses: KomalSrinivasan/y2038-semgrep@v0` to a workflow and the job fails when Year 2038 bugs are found.

**Acceptance**:
1. Clean code: job passes.
2. Code with known bugs and `fail: "true"`: job fails.
3. `sarif-file` set: a SARIF report with the findings is written.
4. INFO rules are off unless `include-info: "true"`.

## Requirements

- FR-001: Composite action, no Docker, no extra dependencies beyond Semgrep.
- FR-002: Inputs reach the shell only through env vars (no script injection).
- FR-003: Semgrep version pinned.

## Success criteria

- CI job `action` exercises acceptance 1 and 3 on every push.
