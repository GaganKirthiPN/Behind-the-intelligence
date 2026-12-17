from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "real-world-ai-infrastructure" / "datasets"
required = {
 "companies.csv": ["company_id","company_name","roles"],
 "facilities.csv": ["facility_id","facility_name","country","evidence_status","source_id"],
 "resource_metrics.csv": ["metric_id","entity_id","metric_name","value","unit","evidence_status","source_id"],
}
for name, cols in required.items():
    df = pd.read_csv(DATA/name, keep_default_na=False)
    missing = [c for c in cols if c not in df.columns]
    if missing or df.empty:
        raise SystemExit(f"{name}: invalid schema or empty data; missing={missing}")
print("CSV structure validation passed.")
