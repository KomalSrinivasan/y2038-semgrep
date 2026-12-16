# y2038-semgrep

Semgrep rules that find Year 2038 bugs: timestamps squeezed into 32-bit integers, which overflow at **2038-01-19 03:14:07 UTC**.

Covers Python, Java, Go, JavaScript/TypeScript, SQL and protobuf. For C/C++ use the [cppcheck y2038 addon](https://sources.debian.org/src/cppcheck/2.20.0-2/addons/doc/y2038.md).

## Usage

```bash
uv tool install semgrep        # or: pip install semgrep / brew install semgrep
semgrep --config rules/ /path/to/your/repo
```

## Rules

| Rule | Severity | Flags |
|---|---|---|
| `y2038-python-struct-pack` | WARNING | `struct.pack("<i", time.time())` and friends |
| `y2038-python-int32-ctor` | WARNING | `np.int32(...)`, `.astype("int32")`, `ctypes.c_int32(...)` on time values |
| `y2038-java-int-cast-epoch` | WARNING | `(int) (System.currentTimeMillis() / 1000)`, `(int) instant.getEpochSecond()` |
| `y2038-java-int-time-field` | WARNING | `int createdAt;` |
| `y2038-go-int32-unix` | WARNING | `int32(t.Unix())` |
| `y2038-go-int32-time-field` | WARNING | struct field `ExpiresAt int32` |
| `y2038-js-bitwise-truncate` | WARNING | `(Date.now() / 1000) \| 0`, `~~(...)` |
| `y2038-js-write-int32` | WARNING | `buf.writeInt32BE(timestamp)`, `view.setInt32(0, ts)` |
| `y2038-sql-int-epoch-column` | WARNING | `created_at INT` (`INTEGER` skipped: 64-bit on SQLite) |
| `y2038-sql-mysql-timestamp` | INFO | MySQL `TIMESTAMP` columns (safe on PostgreSQL) |
| `y2038-proto-int32-time-field` | WARNING | `int32 created_at = 1;` |
| `y2038-proto-uint32-time-field` | INFO | `uint32 sent_at = 1;` (2106 limit) |

Rules fire only when the value looks like a time (time API call, or names like `created_at`, `expiresAt`, `timestamp`). They miss generic names on purpose, so false alarms stay low.

## Development

```bash
semgrep --validate --config rules/
semgrep --test rules/
```

Each rule `rules/<lang>/<id>.yaml` has a test file next to it with `ruleid:` (must fire) and `ok:` (must not fire) comments.

## License

MIT
