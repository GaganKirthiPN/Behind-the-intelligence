# India Data-Centre Electrical Infrastructure Intelligence

**Project:** Behind the Intelligence  
**Research priority:** India first, global comparison second  
**Scope:** Utility grid to GPU rack, including power procurement, resilience, protection, commissioning and operations.

> Research rule: do not infer a facility's electrical topology, voltage, transformer rating, redundancy level or utility connection from its location or capacity. Record only disclosed facts. Use `UNDISCLOSED` where evidence is absent.

## 1. Why electrical infrastructure is a first-order constraint

AI facilities are not simply buildings containing servers. Their useful compute capacity depends on reliable, power-quality-compliant electricity delivered at the right voltage, transformed, protected, conditioned and distributed to high-density IT loads. A building can be physically complete while waiting for grid augmentation, substation equipment, protection approvals or energisation.

India's 2026 NITI Aayog Data Centre Evaluation Framework asks states to assess full campus demand and phased ramp-up, sanctioned MW, year-wise energisation, DISCOM/STU upgrades, load-flow studies, feeder constraints, voltage sag, power factor, N-1/N-2 contingency, transformer loading and independent upstream sources for dual feeds. It also calls for modelled and guaranteed operating PUE assumptions.

Source: https://www.niti.gov.in/sites/default/files/2026-11/Data-Centre-Evaluation-Framework-to-Help-States-Plan-for-Sustainable-Growth.pdf

## 2. End-to-end power path

Typical conceptual path (actual arrangements vary by site):

1. **Generation and procurement:** grid electricity, renewable PPAs, green open access, captive generation, storage and contractual supply.
2. **Transmission:** interstate or intrastate transmission network, substations and upstream network constraints.
3. **Utility connection:** DISCOM / STU / CTU connection agreement, sanctioned demand, connection voltage, metering, protection and energisation.
4. **Campus receiving station:** incoming line or cable, HV switchyard, bus arrangement, protection, control and revenue metering.
5. **Power transformation:** power transformers step voltage down to campus MV distribution.
6. **MV distribution:** MV switchgear, bus couplers, ring/radial feeders, protection relays and cable routes.
7. **LV distribution:** distribution transformers, LV switchboards, busduct and final distribution.
8. **Power continuity:** UPS, static bypass, batteries / energy storage, generator plant and transfer equipment.
9. **IT distribution:** PDU, remote power panel, busway, rack PDU and server power supplies.
10. **Monitoring:** utility meters, PQ analysers, relay event records, BMS, EPMS, DCIM and operational dashboards.

### Conceptual one-line diagram

`Grid / renewable supply -> utility substation -> campus HV switchyard -> power transformer -> MV switchgear -> LV transformer / switchboard -> UPS + battery -> PDU / busway -> rack PDU -> server PSU -> GPU / CPU / network`

Backup path (topology-dependent):

`DG generator plant -> synchronising / paralleling switchgear -> ATS or STS / critical bus -> designated critical loads`

Do not represent a conceptual diagram as the as-built single-line diagram of a named facility.

## 3. India power-readiness study

For every proposed or operating campus, collect the following separately for each development phase:

- Requested load, sanctioned load, contracted demand and actual maximum demand.
- IT critical load (MW) versus total facility input (MW or MVA).
- Connection point and voltage level (11/33/66/132/220/400 kV only when sourced).
- DISCOM, STU, CTU, SLDC and other responsible entities.
- Upstream substation name, transformer loading and available firm capacity.
- Dedicated feeder / line / cable, route length and ownership boundary.
- Load-flow and short-circuit study status; voltage profile and power factor.
- N-1 and N-2 contingency assumptions; independent source confirmation for dual feeds.
- Substation, transformer, line, bay and protection-system augmentation.
- Application, approval, equipment delivery, construction, testing and energisation milestones.
- Cost responsibility for customer-exclusive and shared network upgrades.
- Hourly or time-block renewable matching, open-access approvals, banking, wheeling and transmission charges.
- Net grid draw after only verified renewable and usable storage contributions.

**Important:** NITI's framework is a state planning/evaluation framework. Do not describe every recommendation in it as a universally binding statutory requirement.

## 4. Key electrical systems and engineering questions

| System | Data to collect | Engineering questions |
|---|---|---|
| Grid connection | sanctioned MW, voltage, feeder, connection point | Is capacity firm at every ramp milestone? |
| HV switchyard | AIS/GIS, bus scheme, breaker ratings | What is the fault level and isolation philosophy? |
| Transformers | MVA, ratio, impedance, vector group, cooling, losses | What is the loading and N-1 margin? |
| MV switchgear | rated voltage/current, short-time withstand, breaker type | Is protection selective and arc-flash risk managed? |
| Protection | relay make/model, functions, settings, CT/PT ratios | Are coordination and end-to-end tests documented? |
| LV distribution | board rating, busduct, cable and bus-coupler topology | Are fault withstand and discrimination adequate? |
| UPS | topology, kVA/kW, efficiency, redundancy, autonomy | What load is protected and for how long? |
| Batteries | chemistry, kWh, usable energy, BMS, fire protection | What is end-of-life usable autonomy? |
| Generators | rating, fuel, emissions, runtime, paralleling | Can the plant carry the defined critical load? |
| ATS/STS | transfer scheme, timing, bypass | Which loads tolerate interruption? |
| PDU / rack power | kW per rack, voltage, phase, redundancy | Are rack density and branch circuits within limits? |
| Power quality | harmonics, flicker, transients, PF, unbalance | What is measured at PCC and IT distribution? |
| Earthing | earth grid, bonding, touch/step limits | Are safety and EMC requirements satisfied? |
| Monitoring | meter hierarchy, EPMS/BMS/DCIM integration | Can energy and alarms be reconciled by boundary? |

## 5. Reliability and redundancy terminology

Record the exact design and operating evidence. Do not assume that a marketing phrase such as "high availability" means a certified Uptime Tier.

- **N:** capacity required to support the defined load.
- **N+1:** one additional component beyond the required capacity.
- **2N:** two independent systems, each capable of supporting the defined load.
- **2N+1:** two full systems plus an additional component (definition and scope must be stated).
- **N-1 contingency:** system remains within specified operating limits after the loss of one relevant element.
- **N-2 contingency:** system remains within specified limits after the loss of two relevant elements, where studied.

Component redundancy is not automatically end-to-end path redundancy. Trace upstream utility, switchyard, transformers, MV/LV buses, UPS, controls, cooling and fuel dependencies.

## 6. Core calculations

Three-phase apparent power:

`S(kVA) = √3 × V_LL(kV) × I_line(A) × 1000`

Three-phase real power:

`P(kW) = √3 × V_LL(kV) × I_line(A) × PF`

Energy:

`E(kWh) = P(kW) × operating time(h)`

Facility energy relationship:

`PUE = total data-centre facility energy / IT equipment energy`

Therefore:

`Facility energy = IT energy × PUE`

UPS autonomy (simplified estimate):

`runtime(h) = usable battery energy(kWh) × conversion efficiency / critical load(kW)`

These equations are screening tools, not design calculations. Detailed studies must include ambient derating, harmonics, transient loads, motor starting, battery discharge curves, ageing, cable derating, fault contribution, protection coordination and manufacturer data.

## 7. Testing and commissioning evidence matrix

For each test, store test procedure, instrument make/model/serial number, calibration validity, test voltage/current, ambient conditions, acceptance criteria, measured result, witness, date, punch points and signed report.

- Transformer: winding resistance, ratio, vector group, insulation/power factor, oil tests where applicable, magnetic balance and functional checks.
- Switchgear: insulation resistance, contact resistance, breaker timing, primary injection, secondary injection, interlocks and trip circuit supervision.
- CT/PT: ratio, polarity, burden and excitation tests as applicable.
- Protection: settings review, secondary injection, trip matrix, end-to-end communication and event records.
- Cables: continuity, phasing, insulation and sheath tests as applicable to cable type and voltage.
- Earthing: earth-grid resistance/impedance and continuity/bonding checks.
- UPS: static and dynamic load tests, bypass, battery discharge/autonomy, alarms and redundancy transfer.
- DG: load-bank test, synchronisation, step loading, protection and fuel-system checks.
- Integrated systems test: utility failure, generator start, transfer, UPS ride-through, restoration and cooling coordination.

Use approved procedures, appropriately rated instruments and qualified personnel. This is a research framework, not an instruction to perform live electrical work.

## 8. Applicable India regulatory and standards research

Always verify current editions, applicability, amendments and state-specific requirements with the authority having jurisdiction.

- Electricity Act, 2003.
- CEA (Measures relating to Safety and Electric Supply) Regulations, 2023.
- CEA Technical Standards for Connectivity to the Grid and applicable amendments.
- Indian Electricity Grid Code, 2023 and applicable amendments.
- State Grid Code, State Electricity Supply Code, tariff orders and open-access regulations.
- Electricity (Promoting Renewable Energy Through Green Energy Open Access) Rules, 2022 and amendments.
- Applicable BIS / IS adoptions and IEC standards.
- State Chief Electrical Inspector / Electrical Inspector requirements and approvals.

Standards families for technical mapping (not a substitute for checking current editions):
- IEC 60076 — Power transformers.
- IEC 62271 — High-voltage switchgear and controlgear.
- IEC 61439 — Low-voltage switchgear and controlgear assemblies.
- IEC 60255 — Measuring relays and protection equipment.
- IEC 60364 — Low-voltage electrical installations.
- IEC 62040 — Uninterruptible power systems.
- IEC 61000 — Electromagnetic compatibility and power quality.
- IEEE 1584 — Arc-flash hazard calculations (where adopted by project practice).
- NFPA 70, 70E and 110 where contractually / jurisdictionally applicable.

## 9. India data-centre power evidence already identified

| Evidence | What it supports | What it does not prove |
|---|---|---|
| NITI Aayog Data Centre Evaluation Framework (2026) | State planning for power readiness, grid studies, phased energisation, contingency, renewable matching and PUE | Actual electrical design or capacity of a specific campus |
| Northern Eastern Regional Power Committee minutes on data-centre feeders (2025) | Need for PMU/SCADA visibility, load patterns and power-quality measurement at relevant connection points | That every Indian data centre already has PMU telemetry |
| CEA regulations | Safety, connectivity and technical obligations within their stated scope | A single universal data-centre single-line diagram |
| Operator disclosures | Facility or portfolio capacities where explicitly stated | Transformer ratings, voltage, N-1 design or utility source unless separately disclosed |

Sources:
1. NITI Aayog, Data Centre Evaluation Framework to Help States Plan for Sustainable Growth (2026): https://www.niti.gov.in/sites/default/files/2026-11/Data-Centre-Evaluation-Framework-to-Help-States-Plan-for-Sustainable-Growth.pdf
2. Northern Eastern Regional Power Committee, 224th OCC meeting minutes (25 March 2025): https://nerpc.gov.in/wp-content/uploads/2025/04/MoM-of-224th-OCC-held-on-25.03.2025.pdf
3. CEA, Regulations and technical standards portal: https://cea.nic.in/regulations/?lang=en
4. CERC, Indian Electricity Grid Code Regulations, 2023: https://cercind.gov.in/regulations.html
5. Ministry of Power, Green Energy Open Access Rules: https://powermin.gov.in/

## 10. Data quality rules

- Keep IT load (MW) separate from facility input (MW/MVA).
- Keep installed, sanctioned, contracted, commissioned and actual demand separate.
- Keep MW (power) separate from MWh/GWh/TWh (energy).
- Keep campus, city portfolio, company portfolio and national aggregates separate.
- Keep firm grid supply separate from renewable contract capacity and actual renewable energy delivered.
- Keep UPS nameplate rating separate from protected IT load.
- Keep battery nameplate energy separate from usable energy and measured autonomy.
- Keep design redundancy separate from demonstrated operating resilience.
- Use `UNDISCLOSED`, `NOT_VERIFIED`, `NOT_APPLICABLE` and `NOT_PUBLISHED` explicitly. Blank is not zero.
- Every numeric value requires source, date, boundary, unit and evidence status.

## 11. Practical EEE demonstrator

Build a safe low-voltage digital twin representing a data-centre critical-power path. An ESP32 can collect isolated low-voltage voltage/current sensor outputs, temperature and status inputs; a local dashboard can display kW estimate, kWh estimate, temperature, alarms and event history. Simulate utility failure, DG start, ATS transfer and UPS battery discharge with low-voltage switching and software state machines.

**Never connect an ESP32, hobby sensor board or breadboard directly to mains or live switchgear.** Use isolated, appropriately rated sensing modules, fused low-voltage supplies and supervised laboratory procedures.

The demonstrator is a functional teaching model, not a protection relay, certified meter, safety system or operational data-centre controller.
