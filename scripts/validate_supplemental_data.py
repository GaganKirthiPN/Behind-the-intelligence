from pathlib import Path
import pandas as pd
import sys

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "real-world-ai-infrastructure"
FILES = {
    "companies": BASE / "datasets/companies.csv",
    "facilities": BASE / "datasets/facilities.csv",
    "metrics": BASE / "datasets/resource_metrics.csv",
    "sectors": BASE / "datasets/ai_sectors.csv",
    "sources": BASE / "sources/sources.csv",
    "india_facilities": BASE / "datasets/india_facility_supplement.csv",
    "india_metrics": BASE / "datasets/india_market_metrics_supplement.csv",
    "india_sources": BASE / "sources/india_global_source_additions.csv",
}

errors = []
frames = {}

for key, path in FILES.items():
    if not path.exists():
        errors.append(f"Missing file: {path.relative_to(ROOT)}")
        continue
    try:
        frames[key] = pd.read_csv(
            path, dtype=str, keep_default_na=False, encoding="utf-8-sig"
        )
        print(f"PASS {key}: {len(frames[key])} rows")
    except Exception as exc:
        errors.append(f"Could not read {path}: {exc}")

def require_columns(key, columns):
    if key not in frames:
        return
    missing = [c for c in columns if c not in frames[key].columns]
    if missing:
        errors.append(f"{key}: missing columns {missing}")

require_columns("companies", ["company_id", "company_name"])
require_columns("facilities", ["facility_id", "facility_name"])
require_columns("metrics", [
    "metric_id", "entity_id", "metric_name", "value", "unit",
    "measurement_boundary", "evidence_status", "source_id", "limitations"
])
require_columns("sources", [
    "source_id", "publisher", "title", "publication_date", "url"
])
require_columns("sectors", ["sector_id", "sector_name", "example_applications"])
require_columns("india_facilities", ["facility_id", "facility_name", "country"])
require_columns("india_metrics", [
    "record_id", "metric_name", "value", "unit",
    "evidence_status", "source_id"
])
require_columns("india_sources", ["source_id", "publisher", "title", "url"])

def check_unique(key, column):
    if key in frames and column in frames[key]:
        duplicates = frames[key][column]
        duplicates = duplicates[duplicates.ne("") & duplicates.duplicated()]
        if not duplicates.empty:
            errors.append(f"{key}: duplicate {column} values")

check_unique("companies", "company_id")
check_unique("facilities", "facility_id")
check_unique("metrics", "metric_id")
check_unique("sources", "source_id")
check_unique("sectors", "sector_id")
check_unique("india_facilities", "facility_id")
check_unique("india_metrics", "record_id")
check_unique("india_sources", "source_id")

# Check existing metric records against the original source register.
if "metrics" in frames and "sources" in frames:
    m, s = frames["metrics"], frames["sources"]
    if "source_id" in m and "source_id" in s:
        known = set(s["source_id"])
        missing = sorted(set(m["source_id"]) - known - {""})
        if missing:
            errors.append(f"Original metrics reference unknown sources: {missing}")

    # Publication date is correctly obtained from sources.csv by source_id.
    if "source_id" in m and "publication_date" in s:
        dated = m.merge(
            s[["source_id", "publication_date"]],
            on="source_id", how="left"
        )
        unresolved = dated[
            dated["publication_date"].eq("") |
            dated["publication_date"].isna()
        ]
        print(f"INFO original metrics without source publication date: {len(unresolved)}")

# Check supplemental India records against their own supplemental source register.
if "india_metrics" in frames and "india_sources" in frames:
    im, ins = frames["india_metrics"], frames["india_sources"]
    if "source_id" in im and "source_id" in ins:
        known = set(ins["source_id"])
        missing = sorted(set(im["source_id"]) - known - {""})
        if missing:
            errors.append(f"India metrics reference unknown supplemental sources: {missing}")

# Evidence status validation, preserving the project's terminology.
allowed = {
    "CONFIRMED", "ESTIMATED", "PROJECTED",
    "UNVERIFIED", "UNDISCLOSED", "NOT_APPLICABLE"
}
for key in ["metrics", "india_metrics"]:
    if key in frames and "evidence_status" in frames[key]:
        observed = set(frames[key]["evidence_status"]) - {""}
        unexpected = observed - allowed
        if unexpected:
            errors.append(f"{key}: unexpected evidence statuses {sorted(unexpected)}")

if errors:
    print("\nVALIDATION FAILED")
    for error in errors:
        print("ERROR:", error)
    sys.exit(1)

print("\nVALIDATION PASSED")
print("All required files, schemas, identifiers and source relationships checked.")
