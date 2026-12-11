# me-ht-u4: free-model run

- Book: `books/mech/me-ht/me-ht-u4.html`
- Status: ok
- Model calls so far: 25 (102,601 tokens in, 242,026 out), 3.9 minutes

## Checker

```
me-ht-u4.html: 9 chapters, 16639 words, 10 figures, 181 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [high] Figure (spec points and caption/aria): The plotted data has no Leidenfrost minimum. q″ keeps falling past the CHF peak (30 K, 1100 kW/m²) all the way to (100, 60) and (300, 20), so the curve never reaches a minimum and never rises again in film boiling. Section 1 says the Leidenfrost point is the minimum q″ where film boiling begins, and that film-boiling q″ rises slowly with ΔT_e. The figure contradicts the text and the standard saturated-water curve, where the minimum heat flux is roughly 20 kW/m² near ΔT_e ≈ 100 K and the film-boiling branch then climbs.
- ch 1 [low] Lead and Section 2 (constants): The lead says Rohsenow's correlation needs 'one surface constant', but the equation needs two empirical inputs, C_sf and the exponent n. A student may think only C_sf must be looked up.
- ch 2 [high] Section 3, definition of quality: The sentence that defines the meaning of x has lost its inequality signs: it reads 'Then x  1 is superheated vapour.' The subcooled (x < 0) and two-phase (0 < x < 1) cases have vanished, so a student cannot tell what x means at the ends of the range.
- ch 2 [low] Figure spec, node 'vap': The outlet node is noted 'x = 1' while Section 3 says single-phase vapour is x > 1. A reader may think the tube exit is always at exactly x = 1.
- ch 2 [low] Lead paragraph: 'the local enthalpy, written as quality x' suggests quality and enthalpy are the same quantity; quality is a normalised enthalpy and must be defined before it is used.
- ch 3 [high] Section 2, paragraph after the horizontal-tube formula: The reason given for the smaller constant is physically wrong and contradicts the rest of the chapter. A thinner film means less thermal resistance and a higher coefficient, so 'the film is thinner on a tube of small diameter' cannot explain why the constant 0.729 is smaller than 0.943. The constant differs because the film thickness varies around the tube circumference and the local coefficient is averaged over that circumference, not because the film is thin.
- ch 3 [low] Section 3, film Reynolds number formula: Γ = mdot/(πD) is the definition for a vertical tube, where the condensate drains uniformly round the whole perimeter. For a horizontal tube the condensate runs off at the bottom, so the flow per unit width is not simply total condensate divided by πD; a student may apply this blindly to the horizontal-tube case of Section 2.
- ch 3 [low] Section 3, limits of the Nusselt result: The wording suggests the plain Nusselt laminar result holds, uncorrected, up to Re_f ≈ 1800. Strictly, the smooth-laminar solution applies only for Re_f below about 30; between roughly 30 and 1800 the film is wavy and the measured coefficient is up to about 20 per cent higher than the Nusselt value.
- ch 3 [low] Quiz Q8: The question asks for three assumptions but the model answer lists five, which confuses a student counting marks in the exam.
- ch 4 [high] Figure (temperature against length spec): The counter-flow cold series is plotted backwards. It runs from 20 °C at x = 0 to 70 °C at x = 1, so the figure shows hot (90 °C) and cold (20 °C) both entering at the same end, which is parallel flow, not counter flow. In counter flow the cold stream enters at x = 1 at 20 °C and leaves at x = 0 at 70 °C. As drawn, the two lines also give a driving force of 70 K at both ends and 0 K in the middle, which contradicts the text (nearly uniform driving force) and the constant ΔT = 50 K that equal heat capacity rates must give.
- ch 4 [low] Section 2, sentence 'The two curves in the figure bend toward each other': The figure draws the parallel-flow lines as straight segments, so nothing bends. With equal heat capacity rates the two temperatures approach the common value exponentially, not linearly, and a student who trusts the drawing gets the wrong shape.
- ch 4 [low] Exam traps, second bullet: It reads as if the conditions Th1 > Tc2 and Th2 > Tc1 are special to counter flow. They are necessary for any arrangement: no exchanger of any type can have the cold stream hotter than the hot stream at the same point, so a design that breaks them is impossible in parallel flow too. The phrase 'the duty is impossible with those flow rates' is right in substance but a student may take away that only counter flow can be ruled out this way.
- ch 5 [low] Section 2: The instruction 'Write the resistance of each layer as an absolute resistance in K/W, then divide by the area that carries it' is ambiguous. Read literally, it tells students to divide each layer's absolute resistance by its own area, which gives the wrong units and does not lead to the formula shown just below.
- ch 5 [low] Quiz Q4: The answer says most of the resistance is '1/ho'. For a tube the outside film resistance is 1/(hoAo); if Ao differs from Ai, comparing 1/ho with 1/hi can mislead a student about which side dominates.
- ch 6 [high] Section 1, the differential derivation: The section says 'Take counter flow' but then writes the cold-stream change as dt = dq/C_c, which is the parallel-flow sign. In counter flow the cold stream runs opposite to the hot stream, so along the hot direction the cold temperature falls and dt = −dq/C_c. With the parallel-flow sign the gap change is d(ΔT) = −dq(1/C_h + 1/C_c), and the later substitution (1/C_h + 1/C_c) = (ΔT1 − ΔT2)/q only works for parallel flow. For the counter-flow pairing, (1/C_h + 1/C_c) = (T1 − T2)/q + (t2 − t1)/q = 90/q in the worked example, while (ΔT1 − ΔT2)/q = 10/q. A student who follows the section as written gets an LMTD that does not match the worked example.
- ch 6 [low] Exam traps (third bullet) and Quiz Q7: 'F = 1 only for pure counter flow' and 'mixed arrangements have F less than 1' are too absolute. F also equals 1 when one stream is isothermal (a condenser or an evaporator, R = 0 in the charts), and F tends to 1 as P tends to 0, whatever the arrangement.
- ch 6 [low] Section 2, definition of R: 'R is the hot-stream drop divided by the cold-stream rise, which is the ratio of the two capacity rates' does not say which way round. In fact R = (T1 − T2)/(t2 − t1) = C_c/C_h, the cold-to-hot capacity ratio, and chart reading depends on getting this right.
- ch 7 [low] Exam traps, item 3: It says forgetting to convert kJ/(kg·K) to J/(kg·K) makes C and NTU wrong by 1000. Working in kW/K throughout is perfectly correct; the error comes only from mixing kW/K for C with W/K for U A.
- ch 7 [low] Worked example 1, step 3: The number 4000 appears with no line showing that Cmin = 4.0 kW/K = 4000 W/K, while U A = 1500 W/K. A student may not see why the division is consistent.
- ch 7 [low] Section 2, parallel-flow formula note: "It is always lower than counter flow for the same NTU and Cr" is not exact at Cr = 0, where both arrangements give ε = 1 − exp(−NTU).
- ch 7 [low] Quiz Q2, answer: "It is the limit set before the exchanger runs" is vague and could confuse; the point is that q_max is fixed by the two inlet temperatures alone, which are known in a rating problem.
- ch 8 [low] Section 1, first bullet: 'A pass is one full traverse of the bundle' is loose for the shell side: the shell fluid crosses the bundle and moves along the shell axis, it does not traverse the bundle lengthwise. Only a tube pass is a lengthwise traverse of the tubes.
- ch 8 [low] Section 2, formula block: The symbols ΔT1 and ΔT2 (terminal differences of the LMTD) reuse subscripts 1 and 2 that just above meant inlet and outlet of the hot and cold streams (T1, T2, t1, t2). A student can read ΔT1 as 'inlet hot minus inlet cold'.
- ch 8 [low] Figure: The node chain runs Shell inlet → baffled shell side → Tube pass 1 → return header → Tube pass 2 → Outlets, so the arrows suggest the shell fluid flows on into the tubes, i.e. one single stream in series. The two fluids actually flow in parallel, separately.
- ch 9 [low] Section 2, feed-arrangement bullets: The forward-feed bullet reads 'simplest and common', which is incomplete grammar and hides the main drawback a student needs: the most concentrated liquor is in the coldest effect, so viscosity there is highest.
- ch 9 [low] Section 3, design check: 'pick ΔT_i for each effect ... confirm that the ΔT_i add up to the available total' reads as if ΔT_i can be chosen freely. With fixed areas the ΔT_i are set by the heat balances; only the areas (or a trial guess) are free.
- ch 9 [low] Figure: The diagram shows only steam and vapour paths. Forward feed is defined by the liquid path, and the figure never shows feed entering effect 1 or product leaving effect 3, so the label 'forward feed' is not supported by the picture.
- ch 9 [low] Section 1, formula and economy definition: m_s is defined in kg/s in the heat balance but in kg/h in the economy formula, and m_v is kg/s in one place and kg/h in the other. A student copying numbers between the two can mix the units.
- ch 9 [low] Quiz Q3: Q3 asks why 'forward feed' needs a lower pressure in each later effect. The reason has nothing to do with the feed arrangement; every multiple-effect train with any feed arrangement needs the pressure cascade.
