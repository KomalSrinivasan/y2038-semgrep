# Feature Specification: Y2038 Rule Pack

**Feature Branch**: `001-y2038-rule-pack`

**Created**: 2026-12-16

**Status**: Draft

**Input**: User description: "Week 1: Semgrep rule pack that finds Year 2038 (32-bit timestamp) bugs in Python, Java, Go, JS/TS, SQL and protobuf, each rule with a test file."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Scan a codebase for 2038 bugs (Priority: P1)

A developer points the rule pack at their repo and gets a list of places where a timestamp
is squeezed into 32 bits, each with file, line, why it breaks and how to fix it.

**Why this priority**: This is the product. Everything else builds on it.

**Independent Test**: Run the pack against the bundled test files; every known bug is reported
and every known-safe line is not.

**Acceptance Scenarios**:

1. **Given** Python code calling `struct.pack("i", time.time())`, **When** the pack runs, **Then** a finding names the 2038 limit and suggests `"q"`.
2. **Given** Java code `(int) (System.currentTimeMillis() / 1000)`, **When** the pack runs, **Then** a finding is reported.
3. **Given** a SQL `CREATE TABLE` with a `TIMESTAMP` column, **When** the pack runs, **Then** a finding suggests `DATETIME` or `BIGINT`.
4. **Given** `int(time.time())` in Python (unbounded int), **When** the pack runs, **Then** no finding is reported.

---

### User Story 2 - Trust the results (Priority: P2)

A maintainer receiving a report must see few false alarms, or they ignore the tool.

**Why this priority**: Precision decides whether week 2 scan results are credible.

**Independent Test**: Each rule's test file contains safe look-alike lines marked `ok:` that must not fire.

**Acceptance Scenarios**:

1. **Given** a 32-bit cast of a non-time value (e.g. a loop counter), **When** the pack runs, **Then** no finding.

---

### Edge Cases

- Millisecond timestamps in 32 bits overflow in 1970 (24.8 days), so they are flagged the same way.
- Unsigned 32-bit (`uint32`) lasts until 2106: flagged as INFO, not WARNING.
- Timestamp held in a variable named generically (`x`) is missed by design (precision over recall).

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The pack MUST detect 32-bit packing/casting of time values in Python, Java, Go and JS/TS.
- **FR-002**: The pack MUST detect SQL `TIMESTAMP` and `INT` epoch-named columns in DDL.
- **FR-003**: The pack MUST detect protobuf `int32`/`sint32`/`sfixed32` fields with time-like names.
- **FR-004**: Every finding MUST state the 2038-01-19 03:14:07 UTC limit and the 64-bit fix.
- **FR-005**: Every rule MUST have tests covering at least one true positive and one safe look-alike.
- **FR-006**: The pack MUST run with stock Semgrep and no other install.

### Key Entities

- **Rule**: id `y2038-<lang>-<what>`, language, pattern, message, severity.
- **Test case**: annotated source file next to its rule.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: At least 12 rules across 6 languages.
- **SC-002**: 100% of rule tests pass; 0 validation errors.
- **SC-003**: Every rule has at least 1 true-positive and 1 safe case.
- **SC-004**: A new user can scan a repo with one command from the README.

## Assumptions

- C/C++ excluded (covered by cppcheck y2038 addon and Clang y2k38-checker).
- Protobuf has no Semgrep parser, so protobuf rules use Semgrep's generic/regex mode.
- Week 2 (repo scan, LLM triage) and week 3 (PRs, post) are separate features.
