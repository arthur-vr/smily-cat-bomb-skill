#!/usr/bin/env bash
set -euo pipefail

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

if command -v python3 >/dev/null 2>&1; then
  PY=python3
elif command -v python >/dev/null 2>&1; then
  PY=python
else
  echo "error: python3 not found on PATH. Install Python 3 and retry." >&2
  exit 1
fi

"$PY" -m pip install --quiet --disable-pip-version-check Pillow >/dev/null 2>&1 || true

exec "$PY" "$DIR/bomb.py" "$@"
