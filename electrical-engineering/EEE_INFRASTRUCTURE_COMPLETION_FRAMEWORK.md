# EEE infrastructure framework for AI data centres

## Power path
Grid / transmission interface → utility receiving substation → power transformers → MV switchgear → LV transformers / switchboards → UPS and energy storage → STS / ATS where applicable → PDU / busway → rack power distribution → server PSUs.

## Systems to investigate
1. Grid connection: utility, voltage, sanctioned demand, feeder redundancy, grid availability, connection date.
2. Substation: AIS/GIS, bus arrangement, transformer count, MVA rating, impedance, vector group, cooling class, protection.
3. MV distribution: rated voltage/current, short-circuit rating, breaker technology, bus coupler, relay functions, interlocks.
4. LV distribution: voltage, switchboard topology, ACB/MCCB ratings, selectivity, fault levels, earthing arrangement.
5. UPS: online/double-conversion or other topology, modularity, N+1/2N design, kW/kVA, efficiency curve, battery autonomy.
6. Batteries: chemistry, capacity, DC voltage, BMS, thermal runaway detection, fire protection and replacement plan.
7. Generators: prime/standby rating, fuel, emissions, synchronisation, load bank testing, fuel autonomy and maintenance.
8. ATS/STS: transfer logic, transition time, bypass, interlocks and test records.
9. Rack power: PDU, busway, branch circuits, metering, rack density and dual-corded load.
10. Power quality: harmonics, THD, power factor, voltage dips/swells, transients, frequency, imbalance and event logging.
11. Protection and safety: coordination, relay settings, arc-flash study, grounding, bonding, lightning protection and statutory inspections.
12. Commissioning: FAT, SAT, insulation resistance, winding resistance, transformer ratio/vector group, oil tests where applicable, breaker timing/contact resistance, relay secondary injection, primary injection, UPS autonomy, generator load bank, integrated systems testing.
13. Operations: preventive/predictive maintenance, thermography, battery impedance, oil DGA, breaker mechanism, relay testing, failure mode analysis and incident reporting.
14. Sustainability: PUE, renewable PPAs, onsite solar/storage, demand response, waste heat and lifecycle equipment replacement.

## India-specific research checklist
For each facility, seek operator disclosures, state electricity utility/SLDC documents, CEA/CERC/SERC publications, environmental clearances, fire approvals, building permits, tender documents and credible technical case studies. Capture voltage and ratings only when explicitly published.

## Safe ESP32 / IoT digital-twin demonstrator
Build a low-voltage isolated demonstrator, not a live connection to data-centre switchgear:
- ESP32 reads low-voltage DC voltage/current sensors or isolated sensor outputs.
- Simulate feeder, transformer, UPS, battery and rack-load states.
- Publish timestamped telemetry to a local dashboard / MQTT broker.
- Include alarm thresholds, sensor calibration, missing-data state, event log and watchdog.
- Do not connect hobby electronics directly to mains or medium/high-voltage equipment.
- Do not represent simulated readings as real facility telemetry.

## Suggested test matrix
- Visual inspection and nameplate verification
- Insulation resistance / PI where applicable
- Transformer turns ratio and winding resistance
- Breaker timing, contact resistance and functional trip
- Protection relay secondary injection
- CT/PT polarity, ratio and burden checks
- UPS transfer, bypass, autonomy and load test
- Battery string voltage, impedance and alarm checks
- DG start, synchronisation and load-bank test
- ATS/STS transfer and interlock test
- Power quality baseline and harmonic survey
- Integrated systems test under normal, failover and recovery scenarios

All test procedures must follow manufacturer instructions, approved method statements, applicable Indian regulations and relevant IEC/IEEE standards. This framework is not a substitute for an authorised engineer's design or commissioning procedure.
