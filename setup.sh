#!/usr/bin/env bash
set -euo pipefail

# Setup script: creates a python venv and installs dependencies in requirements.txt
# Usage: ./setup.sh

# 1. Create virtualenv
python -m venv .venv

# 2. Activate
# POSIX
if [ -f ".venv/bin/activate" ]; then
  # shellcheck source=/dev/null
  source .venv/bin/activate
else
  echo "No POSIX venv activate script found. On Windows, run: .\.venv\Scripts\Activate.ps1 or .\\.venv\\Scripts\\activate" >&2
fi

# 3. Upgrade pip and install requirements
python -m pip install --upgrade pip setuptools wheel
python -m pip install -r requirements.txt

echo "Setup complete. Activate the venv with 'source .venv/bin/activate' (UNIX) or '.\\.venv\\Scripts\\Activate.ps1' (PowerShell)." 
