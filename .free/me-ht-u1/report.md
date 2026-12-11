# me-ht-u1: free-model run

- Book: `books/mech/me-ht/me-ht-u1.html`
- Status: ok
- Model calls so far: 25 (100,050 tokens in, 202,929 out), 4.1 minutes

## Checker

```
me-ht-u1.html: 8 chapters, 13884 words, 9 figures, 152 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [low] Section 3, first paragraph of the numeric set-up: "Use the figure numbers" is confusing: it reads as if the student must use figure or equation numbers, when the intent is to give the data values for the figure and the worked example.
- ch 1 [low] Figure, edge labels from the radiation node: The radiation arrow runs from the surface to a node labelled "Air 30°C", and the aria text says both modes go "to the same air". This suggests air is the medium for the radiation, which contradicts the chapter's own point that radiation needs no medium and exchanges with the surroundings (here at air temperature).
- ch 1 [low] Quiz Q5: Two loose statements. Forced convection does not simply "replace" natural convection; both act together (mixed convection) and forced usually dominates. Also, once the fan runs the surface temperature usually falls, so radiation does not stay "roughly unchanged" — it drops a little.
- ch 2 [high] Section 3, first paragraph ("Metals are highest, insulators are lowest, liquids sit between, and gases are very low"): The stated ordering is wrong and will mislead students. Gases have the lowest k of all ordinary classes (still air about 0.026 W/m·K), so solid insulators like foam and wood are not "lowest". Ordinary solid insulators such as wood (about 0.15 W/m·K) are also lower than liquid water (about 0.6 W/m·K), so "liquids sit between metals and insulators" is not right either.
- ch 2 [low] Section 2, formula k(T) = k₀(1 + βT): The temperature scale for T and the meaning of k₀ are not fixed. Earlier T is defined in K, and a linear law with T in kelvin makes k₀ the conductivity at 0 K, which has no physical meaning. Textbook tables of β assume a Celsius reference.
- ch 2 [low] Quiz Q1: The question asks to define each symbol, but the answer defines only q″ₓ, k and dT/dx. T and x are missing.
- ch 3 [low] Section 3, interface condition bullet: Writing k₁ ∂T/∂n = k₂ ∂T/∂n uses one symbol ∂T/∂n for both sides. Read literally it gives k₁ = k₂, which is false; each solid has its own temperature gradient at the interface.
- ch 3 [low] Section 1: The compact vector form of the general equation is not shown. Many syllabi ask for it directly and students meet it in the next chapter on fins and in CFD.
- ch 4 [high] Beyond, last paragraph: It says 'Multiplying Q by the surface area at each radius gives the local flux'. Flux is heat rate divided by area, not multiplied. A student following this gets q larger at the outer radius instead of smaller.
- ch 4 [high] Exam traps, first bullet: The diameter trap is explained wrongly. In ln(r₂/r₁) the ratio is the same whether radii or diameters are used, since D₂/D₁ = r₂/r₁. Using diameters never makes the ratio 'come out close to 1' and never makes Q explode.
- ch 4 [low] Worked example 2, step 1 and step 3: A_lm is stated as 0.4534 m². The correct value is 2π × 1 × 0.05/0.6931 = 0.4532 m². With 0.4532 the check gives 18129 W exactly, so the 'small gap' the step 3 comment blames on rounding is actually caused by this rounding slip in A_lm.
- ch 4 [low] Figure caption: 'Temperature across the 1 m pipe wall' reads as a wall 1 m thick, which conflicts with the plotted range of r = 0.05 m to 0.10 m.
- ch 4 [low] Quiz Q7 answer: Calling Q → ∞ at r₂ → r₁ 'unphysical' is a confusing framing. It is the correct idealised limit of the formula: the resistance goes to zero, exactly as the plane wall gives Q → ∞ when L → 0. The formula is not failing.
- ch 5 [low] Lead: The sentence 'Each layer and each fluid film resists heat in proportion to its thickness and inversely to its area and conductivity' is true only for a plane wall. For a cylindrical shell the resistance grows with ln(r₂/r₁), and for a spherical shell with (1/r₁ − 1/r₂); a fluid film has no thickness at all.
- ch 5 [low] Lead and Section 2: 'In steady one-dimensional flow the same heat rate passes through every part' is a series-only statement, but the chapter also covers parallel paths (Section 2, exam traps) where q splits and only ΔT is shared. A student reading the lead first may carry the wrong rule into the parallel case.
- ch 6 [high] Section 2, last bullet of the step list: The step says to subtract ΔTc from the hot-side temperature to get the hot face of the joint and add ΔTc to the cold-side temperature to get the cold face. This is wrong: ΔTc is the difference between the two joint faces, so subtracting it from the hot end gives a temperature below the actual hot face, and adding it to the cold end gives a temperature above the actual cold face. With the book's own numbers (ends 100°C and 0°C, qR1 = qR2 = 30 K, ΔTc = 40 K) the faces are 70°C and 30°C, but this step gives 60°C and 40°C. It also contradicts the bookkeeping check later in the same section, which correctly uses Tleft − qR1 and Tright + qR2.
- ch 7 [high] Section 1, bullet list (last bullet): The comparison symbol has dropped out: 'The maximum heat loss occurs at rc when ri c.' is not a sentence and states no condition. A student cannot tell whether the rule needs ri < rc or ri > rc.
- ch 7 [high] Section 2, paragraph after the formula box: Two comparisons are broken: 'If ri c, Q rises as r goes from ri to rc and falls after rc. The critical thickness is rc − ri, and it is positive only when ri c.' The inequality sign is missing in both places, so the rule is unreadable.
- ch 7 [high] Section 3, first bullet: Broken comparison: 'If ri c, adding insulation up to rc raises heat loss.' The condition is missing its inequality sign.
- ch 7 [high] Exam traps, second trap: Broken comparison repeats the error: 'The thickness is rc − ri, and it is positive only when ri c.' The trap as printed teaches nothing.
- ch 7 [high] Exam traps, last trap: Broken comparison: 'Using ln(r/ri) when r i' — the sign and the second symbol are lost. Also a student reading it literally would not know which side is invalid.
- ch 8 [low] Section 3, the 6 : 3 : 2 comparison: The sentence says 'For equal R, q̇ and k' but a plane wall has no radius R; its length scale is the half-thickness L. A student cannot tell what is being held equal for the wall.
- ch 8 [low] Quiz Q6: The 'No' is correct for the formula exactly as written (x from the mid-plane of a 2L wall with both faces at T_s), but the answer does not mention that the same parabolic form reappears if x is measured from the insulated face and L is replaced by the full wall thickness. A student may conclude the parabola form itself fails.
