# Quickstart: Y2038 Rule Pack

```bash
uv tool install semgrep                      # once
semgrep --validate --config rules/           # expect: no errors
semgrep --test rules/                        # expect: all tests pass
semgrep --config rules/ /path/to/your/repo   # scan
```
