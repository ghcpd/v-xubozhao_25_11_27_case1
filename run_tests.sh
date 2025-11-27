#!/usr/bin/env bash
set -euo pipefail

VENV_DIR=${VENV_DIR:-.venv}

# shellcheck disable=SC1090
if [ -f "$VENV_DIR/bin/activate" ]; then
  source "$VENV_DIR/bin/activate"
fi

pytest -q --disable-warnings --maxfail=1

RESULT=$?
if [ $RESULT -eq 0 ]; then
  echo "[tests] ✅ All tests passed"
else
  echo "[tests] ❌ Tests failed"
fi
exit $RESULT
