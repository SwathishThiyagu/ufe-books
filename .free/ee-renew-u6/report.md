# ee-renew-u6: free-model run

- Book: `books/eee/ee-renew/ee-renew-u6.html`
- Status: ok
- Model calls so far: 23 (79,788 tokens in, 177,391 out), 5.8 minutes

## Checker

```
ee-renew-u6.html: 7 chapters, 12179 words, 8 figures, 135 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [low] Section 2 (Lead-acid battery): The opening paragraph promises the chapter covers 'the charging methods that keep both batteries alive', and lithium-ion charging (CC-CV) is given in Section 3, but the lead-acid section never says how a lead-acid battery is charged. Students get the discharge reaction and water loss but no charging voltage or method.
- ch 1 [low] Section 3 (Lithium-ion battery): The discharge cut-off is given as 'about 3.0 V' for both chemistries. That suits LiCoO₂, but LiFePO₄ cells are normally discharged to about 2.5 V; a student applying 3.0 V to an LFP pack would leave a large part of the capacity unused.
- ch 1 [low] Section 1 formula box and Section 4 table: The term 'energy density' is defined as E_b ÷ m in Wh/kg. Standard textbooks call Wh/kg the specific energy or gravimetric energy density, and reserve 'energy density' for energy per unit volume (Wh/L). The chapter never defines the volumetric quantity, so the terminology can confuse a student writing an exam answer.
- ch 1 [low] Section 4 table, molten-salt row: One row labelled 'Molten-salt' gives a single cell voltage of 2.0 V and 300-350 °C. The class is not uniform: sodium-sulfur is about 2.0 V and runs at 300-350 °C, while sodium-nickel-chloride (ZEBRA) is about 2.5-2.6 V. The single figure hides which battery is meant.
- ch 1 [low] Figure spec: The stack lists 'Current collectors: metal foils' as one layer at the end, after the negative electrode. Current collectors sit on both outer faces of the sandwich, and in lead-acid they are lead-alloy grids, not foils; the separator is also drawn after the electrolyte rather than between the two electrodes.
- ch 1 [low] Worked example 1, step 5 and answer: 'Lithium-ion is 4.625 times higher' is ambiguous: '4.625 times higher' can be read as 5.625 times as high. Precision to four figures also overstates the accuracy of the rounded inputs.
- ch 1 [low] Section 1, last sentence: 'For very fast, high-power storage see supercapacitors' points to another chapter but is written as plain text, so on a phone the reader cannot jump to it and the cross-reference format used elsewhere is broken.
- ch 2 [low] Figure spec: The Protection block (note: 'quench and fault') sits between the converter and the grid, on the AC side. Quench detection and energy dump act on the DC coil side, so a student can read the figure as quench protection acting on the grid side.
- ch 2 [low] Worked example 1: It calls a 48 V, 100 F unit 'a supercapacitor', while the text has just said a single cell is about 2.7 V. A student may conclude one cell can be rated 48 V.
- ch 2 [low] Section 1, formula line: 'Eusable' is written as plain text instead of a subscript, so it reads as a different symbol from the E in the same line.
- ch 2 [low] Section 3: 'see Chapter 6.1' is plain text, so on a phone the reader cannot jump to the battery chapter even though cross-chapter links are supported.
- ch 2 [low] Figure caption text: 'Protection then connects the short-duration storage to the grid' — protection does not connect anything; a breaker or contactor does, with protection supervising it.
- ch 3 [low] Section 1, the numerical example (m = 100 kg, r = 0.3 m, ω = 2000 rad/s): The example gives a rim speed of 600 m/s, and the very next paragraph says the rotor bursts when tip speed passes the material's limit. A student can read the example as a workable steel design, while steel rotors are limited to a few hundred metres per second; only composite rotors reach such tip speeds.
- ch 3 [low] Quiz Q7 answer: The answer lists evaporation among the losses counted in η, but Section 2 defines η as covering pump, turbine, motor-generator, transformer and pipe friction. Evaporation is a standing loss over the storage period, not part of the round-trip conversion efficiency.
- ch 3 [low] Figure, mechanical storage paths: The pumped-hydro path is drawn in both directions (grid to pump to upper, upper to turbine to grid), but the flywheel path is drawn only as flywheel to converter to grid. A student may think the flywheel has no charging path.
- ch 4 [high] Section 2 (technology bullets and the paragraph after them) and the figure caption: The chapter says a microturbine is the exception that is not inverter-based because it 'spins a synchronous generator directly'. This is wrong. A microturbine's generator turns at very high speed and makes high-frequency AC, which is rectified to DC and then inverted to 50 Hz, so a microturbine is an inverter-based source. The figure caption repeats the same error ('the microturbine spins a generator directly'), so a student would learn a false grid-interface fact.
- ch 4 [low] Figure caption and figure tree: The caption says 'The four DG families' but the tree shows three family nodes (Renewable, Thermal, Electrochemical) holding four technologies. Storage, listed in Section 2 as a DG technology, is missing from the figure, so the counts do not match.
- ch 4 [low] Section 3, the sentence after the two formulas: 'CF between 0.15 and 0.20, so 1 kW gives about 4 to 5 kWh a day' does not follow. At CF 0.15 the daily yield is 0.15 × 24 = 3.6 kWh per kW, not 4.
- ch 4 [low] Section 2, IEEE 1547 sentence: 'Must stay inside voltage and frequency windows ... and must ride through short disturbances' reads as a contradiction, because ride-through means staying connected while voltage or frequency is outside the normal window for a short time.
- ch 4 [low] Quiz Q7, answer: 'Voltage at the far end rises above the no-load value at light load' is confusing: the no-load value is not defined and is not the quantity that matters. The point is that reverse power flow raises the voltage at the DG point, possibly past the allowed upper limit.
- ch 5 [low] Section 1, voltage rise bullet (and Quiz Q7): The voltage rise is explained only through the feeder resistance term. A student then cannot see why the Q7 mitigation (absorbing reactive power) works, because reactive power acts through the feeder reactance. The two parts contradict each other in spirit.
- ch 5 [low] Worked example 1 and Quiz Q3: Both examples use an inertia constant H = 2 s for an island formed by an inverter. H = 2 s is a typical value for a synchronous generator; an inverter-dominated island has very little stored kinetic energy, so its effective H is far smaller and the real ROCOF is much larger than 2.5 Hz/s.
- ch 5 [low] Section 3, IEEE 1547 paragraph: Only the US standard is named. Indian grid-connected inverters are also governed by Indian regulations and by IEC 61727, and a reader may assume IEEE 1547 is the rule that applies on an Indian feeder.
- ch 6 [low] Figure spec, node 'conv': The node is labelled 'Bi-directional converter' but its note says 'AC to DC', which suggests power flows only one way. A student may read the note and think the converter cannot return power to the AC bus, contradicting the text.
- ch 7 [low] Section 2, data path paragraph: PLC (power line communication) is a communication medium/technology, not a protocol, so listing it beside Zigbee and cellular as 'protocol names' is imprecise.
- ch 7 [low] Section 2, after the formula: The formula uses Δt in hours but the intervals quoted just before are in minutes (15 or 30 minutes), so a student may substitute 15 instead of 0.25.
- ch 7 [low] Section 2, figure reference: The text calls it 'Figure 1' while the figure caption carries no number, which can confuse readers looking for the number.
