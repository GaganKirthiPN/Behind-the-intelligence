$ErrorActionPreference = 'Stop'
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python scripts/validate_data.py
Write-Host "Setup complete. Run: streamlit run dashboard/app.py"
