# y2038-semgrep

[![checks](https://github.com/KomalSrinivasan/y2038-semgrep/actions/workflows/test.yml/badge.svg)](https://github.com/KomalSrinivasan/y2038-semgrep/actions/workflows/test.yml) [![release](https://img.shields.io/github/v/release/KomalSrinivasan/y2038-semgrep)](https://github.com/KomalSrinivasan/y2038-semgrep/releases) [![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/KomalSrinivasan/y2038-semgrep/badge)](https://scorecard.dev/viewer/?uri=github.com/KomalSrinivasan/y2038-semgrep) [![license](https://img.shields.io/badge/license-MIT-blue)](LICENSE) [![Marketplace](https://img.shields.io/badge/Marketplace-y2038--semgrep-blue?logo=github)](https://github.com/marketplace/actions/y2038-semgrep)

Semgrep rules that catch Year 2038 bugs: Unix timestamps stored in a signed 32-bit integer. That integer runs out at **2038-01-19 03:14:07 UTC** and the next second reads as December 1901.

The C/C++ side of this is already covered by the [cppcheck y2038 addon](https://sources.debian.org/src/cppcheck/2.20.0-2/addons/doc/y2038.md). These rules cover the languages most code is written in now: Python, Java, Go, JavaScript/TypeScript, SQL, protobuf, GraphQL and Elasticsearch/OpenSearch mappings.

You don't have to wait until 2038 to be hit. Anything that computes a date past January 2038 today (a 15-year loan, a long warranty, a far-off cert expiry) already overflows.

## Usage

```bash
uv tool install semgrep        # or: pip install semgrep / brew install semgrep
semgrep --config rules/ /path/to/your/repo
```

## GitHub Action

Also on the [GitHub Marketplace](https://github.com/marketplace/actions/y2038-semgrep).

```yaml
- uses: actions/checkout@v5
- uses: KomalSrinivasan/y2038-semgrep@v0
  with:
    path: .              # what to scan
    fail: "true"         # fail the job on findings
    include-info: "false"
    sarif-file: ""       # e.g. y2038.sarif, then upload with github/codeql-action/upload-sarif
```

## pre-commit

```yaml
repos:
  - repo: https://github.com/KomalSrinivasan/y2038-semgrep
    rev: v0.3.0
    hooks:
      - id: y2038
```

Uses `semgrep` if it is installed, otherwise runs a pinned copy through `uvx`.

## Bugs found so far

Found one yourself? See the bug hunt in [CONTRIBUTING.md](CONTRIBUTING.md) and get your name in this table.

I ran these rules over the 500 most-starred Python, Java, Go, JS and TS repos on GitHub. The first fixes:

| Project | What breaks after 2038 | Report | Status | Found by |
|---|---|---|---|---|
| seaweedfs/seaweedfs | A mount taking over another can't replace its subscription | [#13988](https://github.com/seaweedfs/seaweedfs/issues/13988) | Fixed upstream in [#13995](https://github.com/seaweedfs/seaweedfs/pull/13995) | @KomalSrinivasan |
| microsoft/playwright | Pushing a file to an Android device throws | [#44806](https://github.com/microsoft/playwright/pull/44806) | Cookie and timer cases fixed in [#44809](https://github.com/microsoft/playwright/pull/44809); Android path still open | @KomalSrinivasan |
| apache/dubbo | REST `int` arguments built from a `Date` wrap negative | [#16736](https://github.com/apache/dubbo/pull/16736) | Open | @KomalSrinivasan |
| dbeaver/dbeaver | Dates written to integer columns become 1901 | [#43491](https://github.com/dbeaver/dbeaver/pull/43491) | Merged | @KomalSrinivasan |
| gorhill/uBlock | A throttle can stall for good | [#3975](https://github.com/gorhill/uBlock/pull/3975) | Open | @KomalSrinivasan |

## Rules

| Rule | Severity | Flags |
|---|---|---|
| `y2038-python-struct-pack` | WARNING | `struct.pack("<i", time.time())` and other signed 32-bit formats |
| `y2038-python-int32-ctor` | WARNING | `np.int32(...)`, `.astype("int32")`, `ctypes.c_int32(...)` on time values |
| `y2038-java-int-cast-epoch` | WARNING | `(int) (System.currentTimeMillis() / 1000)`, `(int) instant.getEpochSecond()` |
| `y2038-java-int-time-field` | WARNING | class fields like `int createdAt;` |
| `y2038-go-int32-unix` | WARNING | `int32(t.Unix())` |
| `y2038-go-int32-time-field` | WARNING | struct fields like `ExpiresAt int32` |
| `y2038-js-bitwise-truncate` | WARNING | `(Date.now() / 1000) \| 0`, `~~(...)` |
| `y2038-js-write-int32` | WARNING | `buf.writeInt32BE(timestamp)`, `view.setInt32(0, ts)` |
| `y2038-js-read-int32` | WARNING | `new Date(buf.readInt32LE(0) * 1000)`, `createdAt = view.getInt32(0)` |
| `y2038-sql-int-epoch-column` | WARNING | `created_at INT` (`INTEGER` is skipped, it's 64-bit on SQLite) |
| `y2038-sql-mysql-timestamp` | INFO | MySQL `TIMESTAMP` columns (fine on PostgreSQL) |
| `y2038-graphql-int-time-field` | WARNING | `createdAt: Int` (GraphQL `Int` is 32-bit by spec) |
| `y2038-elasticsearch-integer-time-field` | WARNING | `"created_at": {"type": "integer"}` inside `mappings` in a JSON file |
| `y2038-proto-int32-time-field` | WARNING | `int32 created_at = 1;` |
| `y2038-proto-uint32-time-field` | INFO | `uint32 sent_at = 1;` (lasts until 2106) |

The rules only fire when the value looks like a time: a time API call, or a name like `created_at`, `expiresAt` or `timestamp`. A timestamp hiding in a variable called `x` gets missed on purpose. I'd rather miss a few than bury real bugs in noise.

Some hits are fine by design: file formats and protocols that fix a field at 32 bits (PE headers, RTP, DNS RRSIG), seeds built from the clock, and durations. Expect to skim the results.

## Development

```bash
semgrep --validate --config rules/
semgrep --test rules/
```

Each rule `rules/<lang>/<id>.yaml` has a test file next to it. `ruleid:` lines must fire and `ok:` lines must not.

`scan/` holds the scripts I used for the repo scan: `scan.py` clones and scans the top repos one at a time, and `triage.py` sorts hits into real and false positive before I check them by hand.

Contributions welcome, see [CONTRIBUTING.md](CONTRIBUTING.md). Roadmap: [project board](https://github.com/users/KomalSrinivasan/projects/3).

## License

MIT
