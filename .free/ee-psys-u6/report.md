# ee-psys-u6: free-model run

- Book: `books/eee/ee-psys/ee-psys-u6.html`
- Status: ok
- Model calls so far: 29 (107,311 tokens in, 252,799 out), 5.3 minutes

## Checker

```
ee-psys-u6.html: 9 chapters, 16027 words, 10 figures, 163 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [low] Section 1, load duration curve: The text says the horizontal axis may be in hours or in percent of time, then says the area under the curve is the daily energy. If the axis is percent, the numeric area is in MW·%, not MWh, so a student can read the area wrongly.
- ch 1 [low] Lead paragraph: It credits load factors with unit commitment and control-centre scheduling. Those run on the load curve or the load forecast; the load factor is a planning and utilisation ratio that describes the shape of the curve.
- ch 1 [low] Section 1: Section 1 says 'The curve in the figure' but the figure appears only at the end of the chapter, so the reader has nothing to look at at that point.
- ch 2 [high] Section 2, first paragraph: The sentence reads "If IC1 2, this is negative" — the inequality sign is missing, so the argument that decides the direction of the load shift is unreadable (and a student may guess the wrong direction).
- ch 2 [low] Worked example 1, steps 5–6: λ is rounded to 13.33 in step 5, but step 6 substitutes the unrounded value: 50(13.33) − 500 = 166.5 MW, not 166.67 MW. A student recomputing with the printed λ gets a different answer and may think the step is wrong.
- ch 2 [low] Section 3, limits paragraph: "the last free unit sets λ" is imprecise: after clamping, every remaining free unit has IC equal to λ; if several stay free, they set λ together, not one of them.
- ch 4 [high] Section 3, DP paragraph: The number of commitment states per hour is written as "2N" for N units. A student will read this as two times N (6 states for 3 units); the correct count is 2 raised to the power N (8 states for 3 units).
- ch 4 [high] Section 3, DP cost definition and recursion: J<sub>t</sub>(S<sub>t</sub>) is defined as the least cost from hour 1 to hour t, which is an accumulated cost from the start. Calling it "cost-to-go" contradicts standard dynamic-programming usage, where cost-to-go means the cost from stage t to the end of the horizon. Given the forward recursion shown, the name is wrong and will confuse students.
- ch 4 [low] Section 2, load balance formula: The equality Σ<sub>i</sub> P<sub>i,t</sub> u<sub>i,t</sub> = D<sub>t</sub> leaves out losses, although the text then says losses are added as in 6.3. The formula and the sentence do not match.
- ch 4 [low] Section 1, total cost formula: Shutdown cost appears in the formula with no symbol or definition, while every other term has one; a student cannot tell how to compute it or where it enters.
- ch 5 [high] Quiz Q6 (answer), against Section 1 and Q1: The chapter defines γ in ₹/MWh (Section 1 and Q1). Multiplying γ by dq/dP_H, which is in m³/s per MW, is dimensionally wrong: with γ in ₹/MWh the condition stays IC_T = γ and no discharge derivative appears. The formula IC_T = γ(b + 2c·P_H) is correct only if γ is the water value per unit of discharge rate, in ₹ per (m³/s)·h (equal to ₹/m³ × 3600), because one MW for one hour uses 3600·dq/dP_H cubic metres.
- ch 5 [low] Worked example 1, step 5: "Both lie inside 0 to 250 MW" is not exact: P_H1 = 0 MW sits exactly on the lower limit, not inside it. The answer is still correct, but the wording hides that this is a coincidence of the numbers.
- ch 5 [low] Section 2, storage balance: The balance counts only inflow, discharge and spill. Evaporation and seepage are real losses from a reservoir and matter over the weeks-to-months horizon that Section 3 discusses; leaving them out makes long-term water budgets optimistic.
- ch 6 [high] Exam traps, fifth trap: The claim "inflates the answer roughly eight times" is wrong for the final answer. Reading 12 status bits as 12 bytes multiplies only the status-bit term by eight (4800 → 38400 bits per scan). In Worked example 1 the total rises from 107200 to 140800 bits per scan, about 31% more, not eight times.
- ch 6 [low] Section 3, paragraph on time scales: "EMS applications work in minutes or hours" is contradicted in the same sentence by "AGC every few seconds to a minute". AGC is a seconds-level closed loop, so listing it under minutes or hours confuses the split between the two layers.
- ch 6 [low] Quiz Q7, answer: "Applications that run between scans use the latest SCADA status to rebuild the topology" points at the wrong gap. SCADA scans are seconds apart; the gap the question is about is between state-estimation runs, and topology rebuilding happens on each status change, not between scans.
- ch 6 [low] Section 1, hierarchy paragraph: "Regional centres watch the ties between states" understates the job: a regional load dispatch centre operates the regional grid and schedules the inter-state exchanges, it does not only watch them.
- ch 6 [low] Section 3, AGC bullet: "using the dispatch from Unit 5" is unclear. Economic dispatch and unit commitment are cited two bullets later as 6.2 and 6.4 inside this unit, so the reader cannot tell whether Unit 5 supplies the dispatch numbers or the AGC topic itself.
- ch 7 [low] Worked example 1, steps 6–7 and answer: The quantity w_i r_i is called the 'weighted residual' and given no unit. In most power-system texts the weighted residual means r_i/σ_i (= √w_i r_i), which gives different numbers here: r1/σ1 = −0.8 and r2/σ2 = +1.6. A student who has met that convention will think the example is wrong, especially since the chapter later introduces the normalized residual without connecting it to this.
- ch 7 [low] Section 3, observability remedies: 'merge the unobservable part with a measured island' does not by itself create observability. Merging two islands adds no measurement, so if the part was invisible before, it stays invisible.
- ch 7 [low] Section 2, stopping rule: '10−4 per unit' is written with a plain minus sign instead of a superscript, so on a phone it reads like '10 minus 4'.
- ch 8 [low] Section 2, paragraph 3: The reporting rate is given as "30 to 60 frames per second" without context. On a 50 Hz grid like India's, the standard synchrophasor reporting rates are 10, 25 and 50 frames/s (the standard permits up to 100 frames/s for M-class units); 60 frames/s belongs to a 60 Hz grid, so a student may think 60 is the normal Indian value.
- ch 8 [low] Lead: "It is used for oscillation monitoring, wide-area state estimation and system integrity protection" — the pronoun "it" can be read as the data-rate calculation or the chapter, not the WAMS.
- ch 8 [low] Section 1, paragraph 4: "These functions feed economic operation" is vague; the reader is not told what is fed to what.
- ch 8 [low] Section 3, last paragraph: The cross-reference "(see Unit 3, Symmetrical and Unsymmetrical Fault Analysis)" points fault clearing and relay speed to a fault-analysis chapter, which is not where local protection is taught; the unit number may also not match this book's contents.
- ch 8 [low] Sections 1 and 3 and Section 2: Chapter cross-references 6.1, 6.6 and 6.7 appear as bare numbers in brackets, so a student reading on a phone cannot jump to them.
- ch 9 [low] Section 3, paragraph starting 'Losses:': The sentence 'sending power over lines loses energy, so a load bus pays more' states the loss component as always positive. In LMP calculations the loss component depends on the bus's position: it is usually positive at load buses, but it can be negative at other buses (for example a generator bus close to load, where extra injection reduces losses), giving an LMP below the reference energy price.
- ch 9 [low] Section 1, paragraph on ISO roles (repeated in the lead): 'The system operator keeps the wires reliable' mixes two roles: the system operator keeps the power system secure (frequency, voltage, dispatch), while the wires are the asset of the regulated transmission owner.
