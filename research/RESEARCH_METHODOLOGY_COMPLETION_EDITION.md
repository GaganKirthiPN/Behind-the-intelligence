# Research methodology and data dictionary

## Core entities
- **Company:** legal/operating entity, parent, investor, cloud provider, AI model provider or infrastructure partner.
- **Facility:** named campus/building/site. Store campus-level data separately from building-level data.
- **Metric:** one measured or announced quantity with one source and one measurement boundary.
- **Source:** exact document/page URL, publisher, publication date, source type, access date and supported claims.
- **Relationship:** explicitly evidenced connection between companies, facilities, models, cloud providers and contractors.
- **AI application:** service/model and its sector use; do not assume a model is hosted at a named site.

## Facility status vocabulary
`operational`, `commissioning`, `under_construction`, `announced`, `proposed`, `paused`, `retired`, `unknown`.

## Evidence status vocabulary
`CONFIRMED`, `ESTIMATED`, `PROJECTED`, `UNVERIFIED`, `UNDISCLOSED`, `NOT_APPLICABLE`.

## Metric boundaries
Record whether a value refers to `site`, `building`, `campus`, `company_portfolio`, `national_market`, `programme`, `single_query`, `IT_load`, `facility_input`, `water_withdrawal`, `water_consumption`, `on_site_water`, `indirect_water` or another explicitly stated boundary.

## Required provenance for numeric values
`metric_id, entity_id, metric_name, value, unit, period_start, period_end, measurement_boundary, evidence_status, source_id, source_publication_date, limitations`.

If any required provenance field is unavailable, do not promote the value to CONFIRMED.

## Important distinctions
- MW is power/capacity; MWh and TWh are energy over time.
- IT load is not the same as total facility input power.
- PUE = total facility energy / IT equipment energy, for a defined reporting period and boundary.
- WUE must retain its source definition (e.g. litres per kWh of IT energy); do not compare unlike definitions.
- Water withdrawal is not water consumption.
- Annual company-wide water figures cannot be allocated to a particular campus without an allocation method and supporting evidence.
- Announced future capacity is not current operational capacity.
- GPU count, rack count, transformer ratings, UPS autonomy and generator ratings remain undisclosed unless a source states them.

## India-first coverage policy
Prioritise India sites and national policy/regulatory sources, then add global reference campuses. “Global view” means all countries currently represented in the dataset, not comprehensive global coverage.

## Citation practice
Use direct official reports, regulatory filings, environmental permits, government releases and operator technical pages first. Use independent research and credible journalism to identify leads, but retain `UNVERIFIED` until primary corroboration. Store a source record for every populated metric.
