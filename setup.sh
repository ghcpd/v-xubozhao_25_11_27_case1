#!/usr/bin/env bash
# setup.sh — Create a virtualenv and install dependencies
set -euo pipefail

PYTHON=${PYTHON:-python3}
VENV_DIR=${VENV_DIR:-venv}
REQ_FILE=${REQ_FILE:-requirements.txt}

if ! command -v "$PYTHON" &> /dev/null; then
  echo "Python executable $PYTHON not found. Install Python 3.10+ and try again."
  exit 1
fi

# Create venv
$PYTHON -m venv "$VENV_DIR"
# Activate
source "$VENV_DIR/bin/activate"
# Upgrade pip and wheel
pip install --upgrade pip wheel setuptools
# Install pinned requirements
pip install -r "$REQ_FILE"

echo "Environment setup complete. Activate with: source $VENV_DIR/bin/activate" 
