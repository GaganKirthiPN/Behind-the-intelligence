# Electrical engineering behind AI infrastructure

This is a core engineering chapter, not a side topic. The India-first research track examines Indian grid conditions, utility interfaces, electrical standards and commissioning practice, then compares them with global deployments.

## End-to-end electrical path

Grid / renewable generation / contracted supply -> transmission -> utility substation and grid interconnection -> campus HV/MV switchyard -> power transformers -> MV switchgear and protection -> MV/LV distribution transformers -> LV switchboards and busduct -> UPS and energy storage -> PDUs / RPPs / busway -> rack power shelves / server PSUs -> GPU, CPU, memory and network loads.

Backup path: generator plant -> generator paralleling/synchronisation switchgear -> ATS/STS or static transfer arrangement -> critical distribution. Actual topology varies by facility and must be verified from design documents.

## India-first electrical research

Investigate state and utility-specific grid connection arrangements, transmission availability, voltage levels, substation augmentation, power procurement, open access and renewable energy integration. Track the responsible utility, transmission licensee, campus owner and electrical EPC separately. A public campus announcement does not establish its single-line diagram, transformer ratings or fault levels.

India-focused topics include:
- State transmission and distribution interfaces and utility approvals
- Grid reliability, dual-feed arrangements and dedicated substations where publicly documented
- Renewable procurement, captive generation, open access and storage
- Central Electricity Authority regulations and applicable Indian Standards / IEC adoptions
- Electrical safety, statutory inspection and local DISCOM / STU / CTU requirements
- Diesel generator emissions, fuel logistics and backup runtime disclosures

## Systems to investigate

- Grid connection capacity, voltage level, fault level and utility upgrades
- Transformers: rating, impedance, vector group, cooling, losses and condition monitoring
- Switchgear: AIS/GIS, breaker ratings, arc-flash mitigation and interlocking
- Protection: overcurrent, earth fault, differential, distance, busbar and transformer protection
- UPS: topology, kVA/kW, efficiency curve, redundancy, bypass and autonomy
- Batteries: chemistry, usable energy, C-rate, BMS, fire protection and lifecycle
- Generators: rating, fuel storage, emissions, synchronisation and load-bank testing
- ATS/STS, busduct, PDUs, RPPs and rack-level power
- Earthing, lightning protection, harmonic mitigation and power quality
- Metering: incomer, transformer, UPS, PDU and rack boundaries
- Commissioning: insulation resistance, contact resistance, primary/secondary injection, relay tests, CT/PT tests, transformer tests, thermography and integrated systems tests
- Operations: preventive maintenance, failure modes, MTTR, MTBF, spares and incident response

## Core calculations

Three-phase apparent power: `S(kVA) = sqrt(3) x V_LL(kV) x I_line(A)`

Real power: `P(kW) = sqrt(3) x V_LL(kV) x I_line(A) x PF`

Energy: `E(kWh) = P(kW) x time(h)`

Idealised UPS autonomy: `runtime(h) = usable battery energy(kWh) x discharge efficiency / critical load(kW)`

Facility energy: `Facility energy = IT energy x PUE`

These are introductory equations. Engineering design requires diversity, derating, harmonics, transient response, protection coordination, ambient conditions, code compliance and manufacturer data.

## ESP32 / IoT digital-twin demonstrator

Build a safe low-voltage mock data-centre power chain using an ESP32, isolated voltage/current sensing, temperature sensors, fused DC distribution and a dashboard for voltage, current, power, energy estimate, temperature, alarms and event logs. Simulate utility failure, generator start, transfer and UPS discharge.

**Never connect hobby electronics directly to mains or live switchgear.** Use isolated, appropriately rated sensors and supervised laboratory practices.

## Standards to research

IEC 60076 (transformers); IEC 62271 (HV switchgear); IEC 61439 (LV assemblies); IEC 60255 (protection relays); IEC 60364 (LV installations); IEEE 3000 series; NFPA 70 / 70E / 110 where adopted; relevant Indian Electricity Rules, CEA regulations and applicable IS standards. Verify current editions and local applicability before making compliance claims.
