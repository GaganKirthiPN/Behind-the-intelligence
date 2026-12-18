# BEHIND THE INTELLIGENCE
### The Physical Infrastructure of Artificial Intelligence

<p align="center">
  <a href="https://behind-the-intelligence.streamlit.app/"><img src="https://img.shields.io/badge/Live_Dashboard-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Live dashboard"></a>
  <a href="https://doi.org/10.5281/zenodo.25395537"><img src="https://zenodo.org/badge/DOI/10.5281/zenodo.25395537.svg" alt="Zenodo DOI"></a>
  <a href="https://github.com/GaganKirthiPN/Behind-the-intelligence/releases/tag/v0.1.1"><img src="https://img.shields.io/badge/Release-v0.1.1-2ea44f?style=for-the-badge&logo=github" alt="Release v0.1.1"></a>
  <a href="https://orcid.org/0009-0001-1305-859X"><img src="https://img.shields.io/badge/ORCID-0009--0001--1305--859X-A6CE39?style=for-the-badge&logo=orcid&logoColor=white" alt="ORCID"></a>
</p>

<p align="center"><b>An India-first, source-traceable research and engineering platform connecting the physical infrastructure behind AI.</b></p>

<p align="center">
  <a href="https://behind-the-intelligence.streamlit.app/">Live dashboard</a> ·
  <a href="https://doi.org/10.5281/zenodo.25395537">Cite the release</a> ·
  <a href="https://orcid.org/0009-0001-1305-859X">ORCID</a>
</p>

---

## Project overview

Artificial intelligence depends on a large physical and industrial ecosystem. This project investigates that ecosystem from the ground up: land and construction, electricity and electrical distribution, cooling and water, semiconductors, computing hardware, networking, operations, workforce and environmental impact.

The project begins with India and expands to global examples. It is a continuously maintained public-source research tracker, not live data-centre telemetry.

**Research question:** What physical infrastructure, resources, engineering disciplines, supply chains and people are required to build, operate and sustain modern AI systems?

## Current research snapshot

| Indicator | Current baseline |
|---|---:|
| Companies represented | 14 |
| Facilities represented | 12 |
| India facility records in main tracker | 9 |
| Resource metric records | 25 |
| Sources in main source register | 15 |
| Sector taxonomy entries | 18 |

Counts describe the repository baseline at release v0.1.1 and may change as records are verified and expanded. Geographic coverage is limited to countries represented in the current dataset; it is not a complete global census. India supplement records are maintained separately from the original tracker.

## Live research dashboard

<p align="center">
  <a href="https://behind-the-intelligence.streamlit.app/"><img src="https://img.shields.io/badge/OPEN_LIVE_DASHBOARD-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Open dashboard"></a>
</p>

The Streamlit application currently provides:
- India-first and represented-global facility views.
- Country and project-status filters.
- Resource metrics with evidence classifications and source traceability.
- Company and partner information.
- AI services and sector taxonomy.
- Source register and electrical engineering research sections.

The dashboard is a research snapshot. It does not provide live telemetry. Blank or undisclosed values must not be interpreted as zero.

## Research scope

| Infrastructure layer | Topics investigated |
|---|---|
| Land and construction | Site selection, land, permits, civil works and campus development |
| Electricity and grid | Generation, transmission, grid connection, substations and distribution |
| Electrical engineering | Transformers, switchgear, protection, UPS, batteries, generators, ATS/STS, PDUs, grounding, power quality, testing and commissioning |
| Cooling and water | Cooling architectures, heat rejection, water sourcing, treatment, reuse and discharge |
| Semiconductor ecosystem | Fabrication, packaging, accelerators, CPUs, memory and storage |
| Data-centre hardware | Servers, racks, power distribution, networking, fibre and optical interconnects |
| Compute and software | Data pipelines, training, inference, models, cloud platforms and AI services |
| People and operations | Design, construction, operations, maintenance, safety and workforce |
| Environment and lifecycle | Energy, water, emissions, circularity, refurbishment and end-of-life |
| Applications | AI adoption across industrial and societal sectors |

## Evidence and research integrity

| Evidence status | Meaning |
|---|---|
| CONFIRMED | Directly supported by an identified primary source or official disclosure |
| ESTIMATED | Independently calculated; method and inputs should be documented |
| PROJECTED | Announced future target, plan or forecast |
| UNDISCLOSED | No reliable public value identified |
| NOT_APPLICABLE | The field does not apply |

Research principles:
1. A blank or undisclosed value is not zero.
2. Do not mix announced, under-construction and operational capacity.
3. Keep IT load, facility power, campus design capacity and grid capacity distinct.
4. Distinguish water withdrawal from water consumption.
5. Do not assign company-wide sustainability metrics to a specific facility.
6. Preserve source wording, reporting period and measurement boundary.
7. Record uncertainty and limitations rather than filling gaps with assumptions.

## Electrical engineering focus

The EEE research module examines the electrical systems that make high-density computing possible:
- Utility grid interfaces, incoming supply and substations.
- Transformers, switchgear, busbars and distribution architecture.
- Protection, relays, CTs, PTs and coordination.
- UPS topologies, battery systems and energy storage.
- Diesel generators, fuel systems, ATS and STS.
- PDUs, rack power distribution, grounding and power quality.
- Electrical testing, commissioning, reliability and maintenance.
- Power demand, redundancy, efficiency and energy sourcing.

Facility-specific ratings are included only when supported by traceable evidence.

## Technology and tools

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,bash,powershell,streamlit,git,github,vscode,vercel&theme=light" alt="Python, Bash, PowerShell, Streamlit, Git, GitHub, Visual Studio Code and Vercel">
</p>

| Use | Tools / formats |
|---|---|
| Programming and scripting | Python, Bash and PowerShell |
| Dashboard and data workflow | Python, Streamlit and CSV |
| Development environment | Visual Studio Code, MSYS2 UCRT64 terminal and command-line tools |
| Version control and collaboration | Git and GitHub |
| Portfolio deployment | Vercel |
| Publication and preservation | Zenodo DOI |
| Researcher identity | ORCID |
| Documentation | Markdown |

## Repository structure

- `research/` — research methodology, roadmap and notes.
- `real-world-ai-infrastructure/datasets/` — company, facility, sector and metric datasets.
- `real-world-ai-infrastructure/sources/` — source register and verification log.
- `electrical-engineering/` — EEE infrastructure research and power-readiness material.
- `dashboard/` — Streamlit research dashboard.
- `scripts/` — validation and supporting scripts.
- `reports/` — release notes and project reports.

## Run locally

1. Clone this repository.
2. Create and activate a Python virtual environment.
3. Install dependencies from `requirements.txt`.
4. Run:

    `streamlit run dashboard/app.py`

The public dashboard is hosted separately on Streamlit Community Cloud.

## Publication and citation

The v0.1.1 release is archived on Zenodo and has a permanent DOI.

**DOI:** https://doi.org/10.5281/zenodo.25395537

**Suggested citation**

Gagan Kirthi P N. (2026). *Behind the Intelligence: The Physical Infrastructure of Artificial Intelligence* (v0.1.1) [Software]. Zenodo. https://doi.org/10.5281/zenodo.25395537

- GitHub release: https://github.com/GaganKirthiPN/Behind-the-intelligence/releases/tag/v0.1.1
- Live dashboard: https://behind-the-intelligence.streamlit.app/
- ORCID: https://orcid.org/0009-0001-1305-859X

This is a published research/software archive, not a peer-reviewed journal article or externally accredited qualification.

## Roadmap

- [x] Publish initial India-first research and software baseline.
- [x] Build interactive Streamlit dashboard.
- [x] Add structured datasets, source register and evidence validation.
- [x] Publish v0.1.1 to GitHub and archive it on Zenodo.
- [x] Connect the DOI to the creator's ORCID record.
- [ ] Expand India facility and infrastructure evidence coverage.
- [ ] Add facility geography and map-based exploration.
- [ ] Deepen electrical one-line architecture, protection and power-quality research.
- [ ] Expand cooling, water, energy and environmental datasets.
- [ ] Extend global coverage with consistent evidence standards.
- [ ] Invite independent technical review and document corrections.

## Contributing and corrections

Suggestions, source corrections and technical review are welcome through GitHub Issues. Include the exact claim, source URL, publication date, relevant facility or entity, measurement boundary and proposed correction. Distinguish primary evidence from estimates and commentary.

## Ownership and attribution

**Copyright © 2026 Gagan Kirthi P N. All Rights Reserved.**

Original project architecture, authored analysis, code and documentation are the author's work. Third-party company names, trademarks, logos, standards, publications and source materials remain the property of their respective owners. Their inclusion is for identification, research and attribution and does not imply endorsement.

No licence is granted here to reuse the author's original materials. Refer to the repository's applicable notices before reuse.

---

<p align="center"><b>Learn · Investigate · Measure · Verify · Document · Improve</b><br><sub>Maintained by Gagan Kirthi P N · Research baseline v0.1.1</sub></p>
