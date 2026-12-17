#!/usr/bin/env bash
set -euo pipefail
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python scripts/validate_data.py
printf '\nSetup complete. Run: streamlit run dashboard/app.py\n'
