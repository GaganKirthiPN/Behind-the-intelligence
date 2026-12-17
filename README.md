# BEHIND THE INTELLIGENCE
## The Complete Physical Infrastructure of Artificial Intelligence

**From land, water and electricity to semiconductor chips, data centres, AI computing and humanity.**

A source-traceable research and engineering project connecting AI companies, physical campuses, utilities, electrical infrastructure, cooling, compute hardware, workforce, AI services and end-use sectors.

### Core question
If the AI industry disappeared tomorrow, what physical infrastructure, resources, engineering disciplines, supply chains and human workforce would be required to rebuild it from the ground up?

### Scope
1. Land, site selection, planning, permits and civil construction
2. Grid connection, generation, transmission, substations and distribution
3. Electrical systems: transformers, switchgear, protection, UPS, batteries, generators, ATS/STS, PDUs, grounding, power quality and commissioning
4. Cooling, heat rejection, water sourcing, treatment, reuse and discharge
5. Semiconductor fabrication, packaging, accelerators, CPUs, memory and storage
6. Servers, racks, networking, fibre and optical interconnects
7. Data pipelines, storage, training, inference, models and cloud platforms
8. Workforce, construction trades, operations, maintenance and safety
9. Environmental impact, circularity, refurbishment and end-of-life
10. AI applications across industry sectors

### Evidence status
| Status | Meaning |
|---|---|
| `CONFIRMED` | Directly stated in a primary source or official filing |
| `ESTIMATED` | Independently calculated; method and inputs documented |
| `PROJECTED` | Announced future target or forecast |
| `UNDISCLOSED` | No reliable public figure located |
| `NOT_APPLICABLE` | Field does not apply |

**A blank value is not zero.** Every metric needs a unit, reporting period, measurement boundary, source, publication date and evidence status. Keep campus capacity separate from facility power and IT load. Keep water withdrawal separate from consumption, and onsite water separate from indirect water used in electricity generation.

### Starter case studies
- **OpenAI / Stargate — Abilene, Texas:** OpenAI describes closed-loop cooling and an initial fill per building. Its 10 GW figure is an aggregate US programme target/claim, not Abilene's individual capacity.
- **Microsoft / Fairwater — Mount Pleasant, Wisconsin:** Microsoft reports 315 acres, three buildings and 1.2 million square feet of combined building area, plus construction quantities.
- **Meta / Hyperion — Richland Parish, Louisiana:** Meta and funds managed by Blue Owl Capital announced a joint venture to develop and own the campus; Meta provides construction and property management services.
- **Amazon Web Services:** company-wide PUE/WUE and water metrics must be tracked separately from individual facility records.

### Run the dashboard
```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run dashboard/app.py
```

### Repository map
```text
behind-the-intelligence/
├── research/
├── real-world-ai-infrastructure/
│   ├── datasets/
│   └── sources/
├── electrical-engineering/
├── hardware/
├── software/
├── dashboard/
├── experiments/
├── reports/
└── scripts/
```

### Research workflow
1. Identify the legal/operating entity and its role.
2. Identify the physical campus and exact facility boundary.
3. Capture a claim only from a traceable source.
4. Record value, unit, date, period, scope, status and source.
5. Verify whether the number is site-specific, company-wide, projected or independently estimated.
6. Preserve the original source wording and interpretation.
7. Log changes instead of silently overwriting historical values.

### Important limitations
This is a continuously maintained public-source tracker, not live telemetry. Most facility-level resource data is undisclosed or reported annually. Company-wide sustainability metrics must not be assigned to individual campuses. A model/cloud-provider relationship does not prove which facility served a workload.

### Ownership and attribution
Copyright © 2026 Gagan Kirthi P N. All Rights Reserved.

Original project structure, analysis, code and authored documentation are the author's work. Third-party names, logos, company disclosures, standards, research and datasets remain the property of their respective owners and are included with attribution. No third-party material is claimed as original. No license is granted to reuse the author's original work.
