# Implementation Plan: Repo Scan and Triage

**Branch**: `002-repo-scan` | **Date**: 2026-12-16 | **Spec**: [spec.md](spec.md)

## Technical Context

**Language**: Python 3 stdlib (scan), plus `anthropic` SDK via `uv run --with anthropic` (triage, no install)
**Tools**: gh CLI (search, auth), git (shallow clone), semgrep
**Storage**: `results/*.jsonl` (gitignored)
**Constraints**: one clone on disk at a time; spend cap USD 3 by default; key from `ANTHROPIC_API_KEY`

## Constitution Check

I Semgrep engine: PASS (scan only shells out to semgrep). II tests: `triage.py --check` self-test. III precision: triage exists to measure it. IV lazy: two single-file scripts, no deps for scan. V non-C: PASS. Cost cap in code: PASS.

## Structure

```text
scan/scan.py     # search, clone, semgrep, save context, delete clone
scan/triage.py   # LLM verdicts with cost cap, prints summary
results/         # gitignored
```
