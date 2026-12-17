#!/usr/bin/env bash
# Pre-commit hook: run the y2038 rules on the staged files pre-commit passes in.
set -euo pipefail
rules="$(cd "$(dirname "$0")/.." && pwd)/rules"
if command -v semgrep >/dev/null 2>&1; then
  sg=(semgrep)
elif command -v uvx >/dev/null 2>&1; then
  sg=(uvx --from semgrep==1.189.0 semgrep)
else
  echo "y2038-semgrep: install semgrep (pip install semgrep) or uv" >&2
  exit 1
fi
exec "${sg[@]}" --config "$rules" --error --quiet --metrics off --severity WARNING --severity ERROR "$@"
