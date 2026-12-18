# Behind the Intelligence — One-hour completion sprint

**Purpose:** deliver a coherent, reproducible research platform and engineering framework in one focused session.  
**Prepared:** 18 December 2026  
**Research posture:** public-source, evidence-labelled, India-first, global comparison.

## 1. What this project is

Behind the Intelligence documents the physical systems that make AI services possible: land and construction, electricity, water, cooling, chips, servers, networking, software/model services, people, operations, environmental impact and end-of-life.

It is a public-source research tracker, not a live telemetry platform. The database must never imply access to private facility telemetry.

## 2. Evidence rules

- `CONFIRMED`: explicitly stated in a primary company, government, regulatory or standards source.
- `ESTIMATED`: calculated independently with a disclosed method and input sources.
- `PROJECTED`: announced future target or planned capacity, not operational.
- `UNVERIFIED`: a secondary-source claim awaiting primary corroboration.
- `UNDISCLOSED`: the source set does not publish the requested value.
- `NOT_APPLICABLE`: field genuinely does not apply.
- Blank values are not zero.
- Preserve source publication date, reporting period, unit, measurement boundary, geographic scope and limitations.
- Do not conflate IT load, facility input power, contracted utility capacity, announced campus capacity or national market capacity.
- Do not conflate water withdrawal, water consumption, on-site water, indirect water and replenishment.
- Never assign a cloud provider's total footprint to a single AI model without evidence.
- Keep operating, commissioned, under-construction, announced and proposed status separate.
- A company-wide sustainability metric is not a facility-level measurement.

## 3. One-hour execution plan

| Time | Deliverable | Completion test |
|---|---|---|
| 0–10 min | Verify repository, branch and dashboard | `git status`, app starts |
| 10–20 min | Add research methodology and market baseline | Markdown reviewed |
| 20–35 min | Add evidence-labelled datasets and source register | CSV validation passes |
| 35–45 min | Add EEE infrastructure and commissioning framework | EEE docs and templates present |
| 45–55 min | Run validation, review dashboard, fix only blockers | validation script exits 0 |
| 55–60 min | Commit, push, verify GitHub | clean tree and remote commit |

## 4. What counts as a completed first release

The first release is complete when:
1. Repository has a coherent README, methodology, source register and data dictionary.
2. India-first facility and national market records are separated from global examples.
3. Every populated numeric metric has a source, date, unit, boundary and evidence status.
4. Unknown values are explicitly `UNDISCLOSED` or blank with an explanation.
5. EEE scope covers grid through rack, protection, backup, commissioning, maintenance and safe IoT monitoring.
6. Dashboard runs from documented instructions.
7. Validation script and data quality report pass.
8. GitHub commit and release notes are recorded.

It is not honest to claim the entire global AI infrastructure industry has been exhaustively measured in one hour. This release is a sound, expandable research baseline.
