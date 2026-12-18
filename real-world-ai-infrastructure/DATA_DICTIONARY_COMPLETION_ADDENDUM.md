# Dataset inventory

- `datasets/companies.csv`: operator, model provider, cloud provider and partner roles.
- `datasets/facilities.csv`: facility/campus records and status; includes a clearly scoped national market context record.
- `datasets/resource_metrics.csv`: evidence-labelled numeric values, with source, date, unit, boundary and limitations.
- `datasets/ai_sectors.csv`: sector taxonomy; not a claim that every model serves every sector.
- `sources/sources.csv`: source register.

CSV policy: UTF-8 with BOM for Excel compatibility. Values are strings in the dashboard to preserve `UNDISCLOSED`, `1500+` and mixed evidence states. Do not coerce blanks to zero.
