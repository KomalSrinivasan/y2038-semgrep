# Research: Y2038 Rule Pack

- **Decision**: SQL and protobuf rules use `languages: [generic]` with `pattern-regex`.
  **Rationale**: Semgrep's SQL support is partial and protobuf has no parser; DDL and field lines are regular.
  **Alternatives**: sqlfluff plugin (new dependency, rejected).
- **Decision**: SQL `TIMESTAMP` is INFO, not WARNING.
  **Rationale**: Only MySQL (and MariaDB before 11.5) cap at 2038; Postgres `timestamp` is safe. A file does not say its dialect.
- **Decision**: unsigned 32-bit (`uint32`, `>>> 0`, `INT UNSIGNED`) is INFO.
  **Rationale**: overflows in 2106, not 2038. Still worth knowing, not worth a warning.
- **Decision**: Python `int(time.time())` is never flagged.
  **Rationale**: Python ints are unbounded; only fixed-width sinks (struct, numpy, ctypes) break.
- **Decision**: C/C++ excluded. **Rationale**: cppcheck y2038 addon, Clang y2k38-checker, PVS-Studio V795 exist.
- **Decision**: SQL `INTEGER` columns are not flagged; `INT`, `INT4`, `MEDIUMINT` are.
  **Rationale**: scanning local repos, all 307 `INTEGER` epoch hits were SQLite, where INTEGER is 64-bit.
  **Cost**: Postgres `integer` epoch columns are missed (precision over recall).
- **Known noise**: `y2038-sql-mysql-timestamp` (INFO) fires on Postgres files with bare column names. Dialect is not visible per file.
- **Decision**: Python struct rule flags signed `i`/`l` only. Unsigned `I`/`L` lasts until 2106 and is usually protocol-defined (RTP, DNS RRSIG, gzip mtime).
