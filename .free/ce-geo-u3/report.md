# ce-geo-u3: free-model run

- Book: `books/civil/ce-geo/ce-geo-u3.html`
- Status: ok
- Model calls so far: 31 (147,199 tokens in, 345,884 out), 8.3 minutes

## Checker

```
ce-geo-u3.html: 8 chapters, 15021 words, 9 figures, 165 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [high] Section 3 and Quiz Q7: The text says Westergaard 'spreads less' and then says it gives a smaller stress on the axis and a larger stress far out. That is backwards: smaller on the axis and larger far out means a more uniform, more spread distribution. A student will learn the wrong physical picture.
- ch 1 [high] Exam traps, first bullet: It calls σ_z = Q/z² 'only the on-axis value'. The on-axis value is 0.4775 Q/z², not Q/z². The sentence mixes dropping the bracket with dropping the 3/(2π) factor.
- ch 1 [low] Section 2, Quiz Q2, Worked example 1 steps 2 and 5, Exam traps first bullet: The notation '3/2π' is ambiguous and as written equals 1.5π, not 0.4775. Several exponents also appear without superscripts, such as '(...)5/2' and '1.252.5'.
- ch 1 [low] Section 2, after the table: 'σ_z falls as 1/z², so doubling the depth divides the stress by four' is true on the axis or at fixed r/z, not for a fixed horizontal offset r. At r = 1 m, doubling z from 2 m to 4 m changes r/z, so the stress does not fall by four.
- ch 1 [low] Quiz Q8: At z = 0 the formula is singular only at the load point (r = 0). For r > 0 the limit is zero. The answer says 1/z² makes σ_z infinite without that qualification.
- ch 2 [low] Worked example 1 (steps 3 and 6) and quiz Q4: The element counts are far from what the chart would actually give, so the chart answer contradicts the Boussinesq stress the same chapter teaches. For the 2 m × 3 m footing at z = 3 m, Boussinesq gives about 0.245q = 24.5 kPa (count ≈ 49, not 42). For the 2 m square footing at z = 2 m, Boussinesq gives about 0.336q = 33.6 kPa (count ≈ 67, not 55). A student who cross-checks with the point-load/rectangle formula will get a mismatch and lose trust in the chart. Also, presenting 21 kPa against 20 kPa suggests the 2:1 method is accurate to 5%, when the true difference here is about 20%.
- ch 2 [low] Exam traps, last bullet: The sentence is garbled: 'Using the equivalent point-load method above the footing too shallow' does not parse, and the student cannot tell what mistake is being described.
- ch 2 [low] Section 1, last paragraph: The significant-depth statement is given for 'a footing of width B' in general, but 1.5B to 2B is the range for a square or rectangular footing. A strip footing carries stress much deeper: the 0.2q contour lies at roughly 3B below the base. The stress level that defines the depth (10% or 20% of q) is also not stated.
- ch 3 [high] Figure in Section 4: The plotted light-Proctor points at w = 18% and 21% (γd = 1.82 and 1.74 g/cm³) and the plotted modified-Proctor points at w = 15% and 17% (γd = 1.95 and 1.88 g/cm³) lie above the zero air voids line for G = 2.70 (1.817, 1.723, 1.922 and 1.851 g/cm³ at those water contents). That is physically impossible and contradicts the text and the figure's own aria that both curves stay below the ZAV line.
- ch 3 [low] Section 2, last sentence: "At OMC the soil is stiff enough to resist the rammer but wet enough for particles to slide" is confusing and can be read as saying resistance to the rammer is greatest at OMC. Dry of optimum the soil is stiff and resists packing; at OMC water lubricates the contacts so grains slide.
- ch 3 [low] Section 4, OMC paragraph: "OMC is not a fixed soil property. It changes with ... soil type ..." is contradictory: OMC obviously depends on soil type. The intended point is that OMC is not a unique value for one soil, because the test method changes it.
- ch 3 [low] Section 1, γd definition: "γd is dry unit weight (kN/m³, or g/cm³ when γw = 1.00 g/cm³)" is misleading: g/cm³ is a density unit and does not depend on choosing γw = 1.00 g/cm³. The formula γd = γ/(1 + w) gives the same unit as γ.
- ch 4 [low] Worked example 1, step 6: The correction is arbitrary: 'add water toward OMC and run two more passes'. The number of passes is fixed from the control strip, not guessed, and the example never says how far below the target the field point is in density terms.
- ch 4 [low] Worked example 1, step 6 and answer: Water content difference is quoted as '-2 percentage points' and then as '2% dry of OMC'. Mixing % and percentage points can confuse a student reading quickly.
- ch 4 [low] Section 3, air voids check: The air voids limit is stated but no way to compute air voids is given, so the student cannot use the check. It also needs the specific gravity of solids, which is not mentioned.
- ch 5 [high] Quiz Q7: The question asks for the change in time when drainage goes from single (top only) to double (top and bottom). The answer says the time becomes (6/3)² = 4 times longer, but double drainage shortens the path from 6 m to 3 m, so the time becomes one quarter, i.e. 4 times shorter — the answer reverses the direction of the change.
- ch 5 [low] Figure (plot spec, series points): The plotted U at T_v = 1.5 is given as 97.8%, but the Terzaghi series solution for uniform initial excess pore pressure gives U ≈ 98.0% there (residual 0.0200). The neighbouring points (93.1% at 1.0, 99.4% at 2.0) are correct, so this one point is slightly off and makes the curve dip below its true value.
- ch 6 [high] Worked example 1, step 3 and the answer line: The conversion of av to m²/kN is off by a factor of 10. 0.18/100 = 0.0018 kPa⁻¹, and since 1 kPa⁻¹ = 1 m²/kN, this is 1.8×10⁻³ m²/kN, not 1.8×10⁻⁴ m²/kN.
- ch 6 [low] Figure: The loading series is described as a 'steep straight virgin line', but its first segment is not on the line: between log σ′ = 2.0 and 2.301 the slope is (1.10 − 0.92)/0.301 ≈ 0.60, while the rest of the series gives Cc = 0.797. The point (2.0, 1.10) sits about 0.06 below the straight line through the other three loading points.
- ch 6 [low] Worked example 1, answer line: 'One cubic metre settles 0.857 mm' is loose wording: settlement depends on layer thickness, not on a volume of soil.
- ch 7 [high] Section 1, under-consolidated bullet: "A rising water table that cut the effective stress" is backwards. A rising water table lowers σ′_0, which pushes σ′_0 below σ′_c and makes the clay more over-consolidated, never under-consolidated. The stated condition σ′_0 > σ′_c cannot be produced this way, and the sentence contradicts the OCR definition given just below it.
- ch 7 [high] Worked example 1, problem statement and step 4: The stresses do not match the stated geometry. If the 6 m clay layer starts at the ground surface, mid-depth is 3 m and σ′_0 = 120 kPa requires an effective unit weight of 40 kN/m³; a saturated clay has γ′ ≈ 8–10 kN/m³ (γ_sat ≈ 18–20 kN/m³). If instead the layer top is 6 m down, mid-depth is 9 m and 120 kPa still needs γ′ = 13.3 kN/m³. The word "so" in "The water table is at the surface, so … σ′_0 = 120 kPa" hides this, and H = 6 m is then used as the layer thickness, so the geometry is ambiguous as well.
- ch 7 [low] Section 3 formula and worked example steps 3–4: "Δe is the change in void ratio" is loose: the formula gives the reduction in void ratio (e falls, e.g. 0.90 → 0.889). A student who treats Δe as an increase will subtract the settlement or use the wrong sign.
- ch 7 [low] Worked example 1, step 5 and answer: C_c = 0.30 appears for the first time in step 5 but is not given in the problem statement, and part (c) asks what would change without the new settlement being worked out, so the reader cannot check the claim "a much larger settlement".
- ch 7 [low] Exam traps, last bullet: "A field OCR must come from the field curve" is unclear; there is no field e–log σ′ curve in the chapter, and the point being made is about sample disturbance making lab σ′_c too high.
- ch 7 [low] Section 1, definition of σ′_c: "The largest effective stress it has carried and then been unloaded from" fits only over-consolidated clays. A normally consolidated clay has σ′_c = σ′_0 and was never unloaded, which contradicts the normally consolidated bullet two lines later.
- ch 8 [high] Exam traps: The trap '245 mm at 8 years is not 245 mm at 100 years' states a settlement of 245 mm at 8 years. The worked example and figure give about 118–122 mm at 8–8.4 years, so 245 mm at 8 years is wrong and may mislead a student into thinking 245 mm occurs at 8 years.
- ch 8 [low] Section 2: The text says to quote '245 mm at 100 years', but the figure and the U–Tv values give 244 mm at 100 years (U = 0.9975). 245 mm is the ultimate settlement as t → ∞.
- ch 8 [low] Figure: The caption says 221 mm at 36.2 years, but the plotted point is at 36 years. The 90% time is 36.2 years.
- ch 8 [low] Figure: The plotted points at 20 years (181 mm) and 60 years (236 mm) are slightly off the U–Tv curve for cv = 1.5 m²/year and H = 8 m. The curve gives about 182 mm at 20 years and 239 mm at 60 years.
- ch 8 [low] Worked example 1: 'the last 40%' is ambiguous. The solution takes it as the time from 50% to 90% consolidation, but 'last 40%' could be read as from 60% to 100%, which would take infinite time.
- ch 8 [low] Section 1: 'the time match' is not defined. A student may not know what it means.
- ch 8 [low] Section 2 and Section 3: Cross-references '(see 3.5)' and 'Unit 7, Pile Foundations and Ground Improvement' are plain text. The format requires links to other chapters.
