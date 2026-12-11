# ce-geo-u4: free-model run

- Book: `books/civil/ce-geo/ce-geo-u4.html`
- Status: ok
- Model calls so far: 21 (72,556 tokens in, 195,146 out), 4.5 minutes

## Checker

```
ce-geo-u4.html: 7 chapters, 13161 words, 8 figures, 140 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [low] Section 1, shear stress formula: The formula τ = (σ₁ − σ₃)/2 sin 2θ returns a signed number, but the chapter never says which sense of shear on the plane counts as positive. A student who gets τ = −43.3 kPa for some plane cannot say which way the shear acts.
- ch 1 [low] Section 2 and Figure: The text says the stress point travels once around the circle as θ goes from 0° to 180°, and the circle is the set of all (σ, τ) pairs. But the figure plots only τ ≥ 0 (five points, upper half, and only five points joined by straight lines, so it looks like a polygon). A student may conclude that τ is never negative and that the circle is closed at the bottom.
- ch 1 [low] Section 2, pole example: The direction of the 'line at 30°' is not specified. It only works if the line is drawn 30° to the σ axis, the σ axis is taken parallel to the major principal plane, and the line goes through (175, 43.3) towards (100, 0). Drawn in the other direction, the line misses the circle.
- ch 1 [low] Quiz Q5, answer: The answer is headed 'effective normal and shear stress' and gives τ = 43.3 kPa without saying that pore pressure does not change shear stress. A reader can think the shear stress was recomputed with σ′₁ and σ′₃ or that an 'effective shear stress' is a different quantity.
- ch 1 [low] Section 3, effective circle: 'The effective stress circle has the same radius R' is stated without saying why. It holds only because pore water pressure is isotropic and has no shear component, so the same u is subtracted from σ₁ and σ₃.
- ch 2 [low] Section 1, The failure line: 'The failure state is the largest circle that just touches the failure line' is ambiguous — a student may read 'largest circle' as a global maximum rather than 'the circle for this element, grown until it touches'.
- ch 2 [low] Section 3, Total stress or effective stress?: 'In a drained test, water flows and excess pore pressure is zero, so total and effective stresses are close' — they are equal only when u = 0; with a back pressure they differ by that pore pressure, and 'close' suggests an approximation where none exists.
- ch 2 [low] Quiz Q6 answer: 'Pore pressure carries part of the normal stress, so the total-stress friction angle φu is zero' is not a valid reason — pore pressure exists in many soils that still show a sloping total-stress envelope. The correct reason is that measured undrained strength of saturated clay is essentially independent of confining pressure.
- ch 2 [low] Quiz Q4 answer: The question asks which of the two circles is possible at equilibrium, but the answer never states it plainly; it only describes what each circle means.
- ch 3 [low] Section 1: The normal-stress formula uses N in newtons (so σ comes out in Pa) while the shear-stress formula uses T in kN (so τ comes out in kPa). A student who follows both literally will get σ in pascals but τ in kilopascals from the same section.
- ch 3 [low] Section 1 versus Figure: The procedure tells the student to repeat the test at three or more normal stresses, but the figure and its notes use only two (σ = 100 kPa and 200 kPa) and the line is fitted through two points.
- ch 3 [low] Quiz Q1: The answer says the test 'measures shear force T and sample area A'. The area is a known dimension of the box, measured before the test, not something the test measures.
- ch 4 [low] Section 3: The sentence 'A loose sand or normally consolidated clay often rises to a plateau or keeps hardening' is only reliable for drained tests. In an undrained test, normally consolidated clay usually shows a peak and then softens because pore pressure rises during shear.
- ch 5 [high] Exam traps, third bullet (mm-to-m conversion): The stated factor is wrong. If D and H are left in millimetres, D² grows by 10⁶ and the bracket (H/2 + D/6) grows by 10³, so the denominator grows by 10⁹ and the computed cu comes out 10⁹ times too small, not 10⁶ times. Check with D = 75, H = 150 in mm: the bracket becomes 1.546 × 10⁶ mm³ against 1.546 × 10⁻³ m³.
- ch 5 [low] Section 1, paragraph on Mohr-Coulomb geometry: 'The Mohr circle at failure passes through σ3 = 0 and touches this line at σ1 = qu' reads as if the point of tangency is at σ = σ1. The circle actually ends at σ = qu; it touches τ = cu at its top point, where σ = qu/2. A student can misdraw the tangency.
- ch 5 [low] Section 1, first paragraph: 'otherwise it bulges before the test starts' is vague; a sample that cannot stand unsupported slumps or cannot even be trimmed to a cylinder, it does not bulge before loading.
- ch 5 [low] Section 1, procedure step 3 and the formula box: qu = P/A uses the initial area. At failure the specimen is shorter and fatter, so the true area is larger and the initial area overestimates qu. On soft clays the strain at peak load is large enough for this to matter.
- ch 5 [low] Lead versus Section 3: The lead says both tests give cu of soft clay quickly, but Section 3 restricts the UCS to clay that stands alone, 'usually stiff to very stiff'. The reader meets a small contradiction about which soil the UCS suits.
- ch 6 [high] Quiz Q7: The question contradicts itself. Undrained strength is the deviator stress at failure; if two samples have the same cell pressure and the same deviator stress at failure, their undrained strengths are equal by definition. The answer then says the sample with larger A has 'lower undrained strength', which cannot follow from the stem. What actually differs is the pore pressure, the effective stress at failure and the effective stress path (and hence φ′).
- ch 6 [low] Quiz Q5: 'Axial stress is raised by 500 kPa' can be read either as Δσ1 = 500 kPa or as Δσd = 500 kPa. Only the first reading gives the stated answer of 290 kPa, but the stem does not say which.
- ch 6 [low] Figure: The figure quotes Δu = 200 kPa from Δσ3 = 100 kPa and Δσd = 200 kPa without giving the B and A used, so a student cannot check the number; node d also writes Δσ′ = Δσ − Δu with Δσ left undefined.
- ch 7 [low] Section 2: "pore pressure carries the confining change" is vague and a student may read it as pore pressure resisting the cell pressure. The point is that a change in cell pressure produces an equal change in pore pressure, so effective stress does not change.
- ch 7 [low] Section 3: "Some syllabi call this liquefaction potential" is misleading. The factor of safety is one measure used to judge liquefaction potential; liquefaction potential itself is usually reported as a qualitative rating (low, moderate, high) or as an index, not as FS.
- ch 7 [low] Section 1 and Quiz Q1: The critical void ratio is presented as a single number for a sand, but the critical state void ratio depends on the effective confining pressure: it falls as confinement rises, giving a critical state line, not one fixed value. The same section also calls the end state "residual" for sand; residual strength is a large-displacement term normally used for clays and slip surfaces.
- ch 7 [low] Worked example 1: rd = 1.0 is the value at the ground surface. At 6 m depth rd is typically about 0.95 to 0.97, so a student may memorise rd = 1.0 as a general value for depth. The stress reduction factor must be matched to the depth of the layer.
