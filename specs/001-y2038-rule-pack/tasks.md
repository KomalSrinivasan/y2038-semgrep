# Tasks: Y2038 Rule Pack

**Input**: [spec.md](spec.md), [plan.md](plan.md), [research.md](research.md)

## Phase 1: Setup

- [x] T001 Create `rules/` folders, `.gitignore`, `README.md`

## Phase 2: User Story 1 - Scan a codebase (P1)

Each task = rule YAML + test file in the same folder.

- [x] T002 [P] [US1] `rules/python/y2038-python-struct-pack.yaml` + `.py`
- [x] T003 [P] [US1] `rules/python/y2038-python-int32-ctor.yaml` + `.py` (numpy, ctypes)
- [x] T004 [P] [US1] `rules/java/y2038-java-int-cast-epoch.yaml` + `.java`
- [x] T005 [P] [US1] `rules/java/y2038-java-int-time-field.yaml` + `.java`
- [x] T006 [P] [US1] `rules/go/y2038-go-int32-unix.yaml` + `.go`
- [x] T007 [P] [US1] `rules/go/y2038-go-int32-time-field.yaml` + `.go`
- [x] T008 [P] [US1] `rules/javascript/y2038-js-bitwise-truncate.yaml` + `.js`
- [x] T009 [P] [US1] `rules/javascript/y2038-js-write-int32.yaml` + `.js`
- [x] T010 [P] [US1] `rules/sql/y2038-sql-int-epoch-column.yaml` + `.sql`
- [x] T011 [P] [US1] `rules/sql/y2038-sql-mysql-timestamp.yaml` + `.sql`
- [x] T012 [P] [US1] `rules/protobuf/y2038-proto-int32-time-field.yaml` + `.proto`
- [x] T013 [P] [US1] `rules/protobuf/y2038-proto-uint32-time-field.yaml` + `.proto`

## Phase 3: User Story 2 - Trust the results (P2)

- [x] T014 [US2] Every test file has at least one `ok:` look-alike; grep check
- [x] T015 [US2] `semgrep --test rules/` green, `semgrep --validate --config rules/` clean

## Phase 4: Polish

- [x] T016 README usage verified by running the scan command against `rules/` test files
- [x] T017 No em-dashes: `grep -rn $'\xe2\x80\x94' .` returns nothing

## Dependencies

T001 first. T002-T013 parallel. T014-T017 after all rules.
