# Feature Specification: Repo Scan and Triage

**Feature Branch**: `002-repo-scan`

**Created**: 2026-12-16

**Status**: Draft

**Input**: User description: "Week 2: scan top GitHub repos per language with the rule pack, triage hits with an LLM under a hard cost cap, produce a list of confirmed bugs."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Scan popular repos (Priority: P1)

Komal runs one command and gets every rule hit across the most-starred repos per language, with code context saved so the repos need not stay on disk.

**Independent Test**: Run with 2 repos per language; findings file has rows with repo, path, line, rule and context.

**Acceptance Scenarios**:

1. **Given** a repo list, **When** the scan is interrupted and rerun, **Then** already-scanned repos are skipped.
2. **Given** a repo larger than the size limit, **When** scanning, **Then** it is skipped and logged.

### User Story 2 - Triage hits (Priority: P1)

Each WARNING hit gets a verdict (real, false positive, unsure) with a one-line reason, so Komal only reviews likely bugs by hand.

**Independent Test**: Triage a handful of findings; each gets a verdict; total spend is printed and never exceeds the cap.

### User Story 3 - Summary (Priority: P2)

A summary table: repos scanned, hits per rule, verdict counts, list of "real" findings with links.

### Edge Cases

- Disk is nearly full (12 GB free): one repo on disk at a time.
- Model returns invalid JSON: verdict "unsure", raw text kept.
- Cap reached mid-run: stop cleanly, rerun resumes.

## Requirements *(mandatory)*

- **FR-001**: Scan MUST be resumable and keep at most one clone on disk.
- **FR-002**: Each finding MUST store repo, commit, path, line, rule, severity and about 30 lines of context.
- **FR-003**: Triage MUST stop before spend exceeds the configured cap (default USD 3).
- **FR-004**: Triage MUST skip INFO findings.
- **FR-005**: Raw results MUST stay out of git until findings are reported to maintainers.

## Success Criteria *(mandatory)*

- **SC-001**: At least 200 repos scanned across 5 languages.
- **SC-002**: 100% of WARNING findings get a verdict, or the run stops at the cap.
- **SC-003**: Spend logged in the credits ledger and under the cap.
- **SC-004**: At least 10 findings confirmed real by hand review (target, not gate).

## Assumptions

- Languages searched: Python, Java, Go, JavaScript, TypeScript. SQL and protobuf files are found inside those repos.
- Model: Claude Haiku 5.5 at low effort ($0.10 / $0.50 per MTok).
