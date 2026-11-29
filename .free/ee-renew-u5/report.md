# ee-renew-u5: free-model run

- Book: `books/eee/ee-renew/ee-renew-u5.html`
- Status: ok
- Model calls so far: 27 (97,140 tokens in, 203,187 out), 6.0 minutes

## Checker

```
ee-renew-u5.html: 6 chapters, 12270 words, 7 figures, 135 KB
OK
```

## For the reviewer

- chapter 5: the figure cannot be drawn: tree is too wide (5 leaves); use fewer leaves or shorter labels

## Reviewer notes (after any revision)

- ch 1 [high] Section 2, bullet 4: "The electrons flow through the external load from anode to cathode. This is the current." Calling the electron flow itself the current confuses a student, because standard current direction is opposite to electron flow; exam answers written from this sentence will get the direction wrong.
- ch 1 [low] Section 3, last paragraph: "Fuel-cell efficiency is therefore not 100%" gives the impression that only activation, ohmic and concentration losses limit efficiency. Even an ideal cell with no losses is limited by thermodynamics: part of the reaction enthalpy appears as heat, so the ideal efficiency is around 83% on the higher heating value of hydrogen.
- ch 1 [low] Exam traps, third bullet: The trap lists only oxide-ion cells as producing water at the anode. Alkaline cells with OH⁻ conduction also produce water at the anode and consume it at the cathode, so the rule given is incomplete.
- ch 1 [low] Quiz Q6, answer: A shorted cell gives 0 V, but it does not reverse. Cell reversal happens when a cell is fuel-starved and the rest of the stack drives current through it, so the answer mixes two different faults.
- ch 1 [low] Quiz Q7, answer: "Voltage is set by thermodynamics and by losses per unit area" is loose. The losses depend on current density (A per cm²), not on area, and for the same total current a larger cell runs at lower current density and therefore at a slightly higher voltage.
- ch 2 [low] Section 1, paragraph 2: The sentence 'Their ions move only below about 250°C' puts the limit on ion motion itself. Ionic conduction does not switch off at a fixed temperature; above about 220-250°C the polymer membrane dries out and the phosphoric acid degrades or leaches, so these electrolytes stop working because the material fails, not because the ions refuse to move.
- ch 2 [low] Exam traps, bullet 3: 'High temperature mainly gives useful high-grade heat' can be read as saying high-temperature cells never give better electrical efficiency. In practice an SOFC's electrical efficiency is usually higher than a PEMFC's, and the big extra gain comes when the high-grade heat drives a bottoming or combined cycle. The trap as worded teaches the opposite of that.
- ch 3 [low] Figure: The plotted 'actual' series (0 A/cm² → 1.0 V, 0.1 → 0.85, 0.5 → 0.70, 1.0 → 0.55) gets flatter, not steeper, after 0.5 A/cm², so the figure shows no concentration fall even though the caption and the aria text say there is a sharp concentration drop at high current. A student reading the graph sees only activation plus ohmic behaviour.
- ch 3 [low] Section 2: 'Raising hydrogen or oxygen pressure raises the cell voltage, because the correction term becomes less negative' is loosely worded. At standard conditions Q = 1 and the correction term is exactly zero; raising the pressure makes Q smaller than 1, so the term becomes positive, not merely 'less negative'.
- ch 3 [low] Section 1 and Worked example 1(b): Voltage efficiency is defined as V/E° with the standard value 1.228 V, but a cell at 0.5 A/cm² is not at 25 °C and 1 bar, so its reversible voltage E is not E°. Strictly, η_V = V/E at the operating temperature and pressures; using E° slightly overstates or understates the efficiency.
- ch 4 [low] Quiz Q1: The question asks for four balance-of-plant blocks, but the answer lists what reads as five items (fuel processor, air supply, thermal and water management, power conditioner, controls). A student cannot tell how many items are wanted.
- ch 4 [low] Section 3, advantages: 'A fuel cell responds quickly to load changes' is stated for all fuel cell plants. High-temperature SOFC plants are limited by thermal gradients and reformer dynamics and change load slowly; only low-temperature types such as PEMFC are fast.
- ch 5 [high] Section 3, last paragraph: The LHV/HHV comparison is inverted. For an electrolyzer, efficiency = energy out ÷ electricity in. Electricity in is fixed, and the HHV (142 MJ/kg) is larger than the LHV (120 MJ/kg), so the same plant shows a HIGHER efficiency on HHV, not a lower one. The gap is about 18% (142 ÷ 120 = 1.183), not 10-15%.
- ch 5 [high] Exam traps, item 2: The trap says the plant shows a higher efficiency on LHV. It is the other way round: LHV gives the lower efficiency, HHV the higher one.
- ch 5 [high] Quiz Q4 answer: The answer contradicts itself and the physics. It says the numerator is smaller on the HHV basis, but the HHV numerator (39.4 kWh/kg) is larger than the LHV numerator (33.3 kWh/kg), so the fraction rises, not drops.
- ch 5 [low] Figure: Section 2 teaches three fossil routes (SMR, partial oxidation, coal gasification), but the figure's fossil branch shows only SMR and coal gasification, so POX taught in the text has no place in the diagram.
- ch 6 [high] Section 2, metal hydrides: LaNi₅H₆ holds only about 1.4 wt% H₂ in the material itself (6 H atoms per LaNi₅ formula unit). The chapter says the system capacity is 1–2 wt%, which is higher than the material can hold. A system is always heavier than the material, so system capacity must be lower, not higher.
- ch 6 [low] Section 1, density problem: Liquid H₂ at 71 kg/m³ is about 14 times lighter than water (1000 kg/m³), not ten times. 'Roughly ten' understates the gap and a student may carry the wrong figure forward.
- ch 6 [low] Section 1 and Worked example 1: 0.0899 kg/m³ is the density of H₂ at 0 °C and 1 atm. At 0 °C and 1 bar the value is 0.0888 kg/m³. The chapter labels 0.0899 kg/m³ as '1 bar' in Section 1 and as 'STP' in the example, which mixes the two reference pressures.
- ch 6 [low] Section 2, van't Hoff relation: The entropy term ΔS is not tied to a direction. The equation ln(p/p₀) = ΔH/(RT) − ΔS/R is only consistent when both ΔH and ΔS are for hydride formation, where ΔH is negative and ΔS is negative because gas is consumed. A student who inserts a positive desorption enthalpy will get the wrong pressure trend.
- ch 6 [low] Beyond: 'Targets 6–10 wt% at system level' is above the usual system-level targets quoted for hydrogen storage, which sit around 5–7 wt% gravimetric.
