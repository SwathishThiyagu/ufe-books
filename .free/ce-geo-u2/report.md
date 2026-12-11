# ce-geo-u2: free-model run

- Book: `books/civil/ce-geo/ce-geo-u2.html`
- Status: ok
- Model calls so far: 20 (71,349 tokens in, 171,159 out), 3.8 minutes

## Checker

```
ce-geo-u2.html: 7 chapters, 13121 words, 8 figures, 135 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [low] Exam traps, second bullet: The claim that total and effective stress are equal 'only above the water table in dry soil' contradicts the chapter's own worked example, where at 2 m depth (exactly at the water table) u = 0 and σ′ = σ = 32 kPa. The equality also holds in moist soil above the water table when capillary suction is ignored, as this chapter does.
- ch 1 [low] Quiz Q4 answer: The answer states the rise in total stress as (γsat − γdry)Δh without saying that this assumes the soil above the old water table was dry. If that soil was moist, the rise is (γsat − γmoist)Δh, which is smaller. The conclusion (σ′ decreases) stays valid either way, but the formula is presented as general.
- ch 2 [low] Section 2, capillary fringe paragraph: The paragraph first says the top of the fringe 'varies from pore to pore', then states flatly 'u = −γw hc at the top'. A student may read the second sentence as exact, and then be confused when a real fringe has a ragged top.
- ch 2 [low] Section 2, apparent cohesion: The chapter defines apparent cohesion as the extra effective stress from suction but never gives its magnitude, which many syllabi expect as a formula.
- ch 2 [low] Section 1, surface tension value: T = 0.073 N/m is quoted as 'for water at room temperature' without saying that surface tension falls as water gets warmer, so a student may assume the value is fixed.
- ch 3 [high] Quiz Q4: The answer says field k may be lower if the lab sample has trapped air. Trapped air blocks pores and lowers the lab k, so the field k would be higher than the lab value, not lower. The direction of that field-versus-lab reason is reversed.
- ch 3 [low] Section 2, Hazen's formula: The formula k = C D10² is given after defining D10 in mm and k in m/s, but C is not dimensionless. Its numerical value changes with the units used, so the formula as printed is ambiguous.
- ch 3 [low] Section 1, sentence on coefficient of permeability: 'It belongs to the soil and the pore fluid, not to the applied force' is ambiguous. k does change when applied stress changes void ratio; the quantity Darcy's law says k is independent of is the hydraulic gradient, not force.
- ch 4 [low] Section 1, first paragraph and procedure: Only the outlet level is said to be held constant. In a real constant head permeameter both the inlet (by an overflow tank) and the outlet levels must stay fixed; a student may think only the outlet matters.
- ch 4 [low] Section 2, derivation: 'Let h be the head at time t' is ambiguous. h is the difference between the standpipe water level and the fixed outlet (tail-water) level, not the height of water above the sample top.
- ch 4 [low] Section 2, first paragraph: 'Only a few universities teach the full derivation; the result is what you use' contradicts the next paragraph, which gives the full derivation with the integration step.
- ch 4 [low] Section 2, first paragraph: 'The standpipe area a is much smaller than the sample area A, which makes the head drop measurable' can be read the wrong way. A thin standpipe gives a faster, readable drop and a more accurate reading of the fall.
- ch 4 [low] Section 2 / Exam traps: No mention of temperature correction. Indian practice (IS 2720) corrects the measured k to the standard temperature of 27 °C, and exam answers often lose marks for omitting it.
- ch 5 [high] Section 1, end of the cross-layer (k_V) paragraph: The sentence "Do not use a simple average unless all H_i are equal" sits directly after the k_V formula, so a student reads it as a licence to use the plain arithmetic average of k_i for vertical flow whenever the layers happen to be equally thick. That is wrong: with equal thicknesses the correct k_V is the harmonic mean, k_V = n / Σ(1/k_i), not the arithmetic mean.
- ch 5 [low] Section 1 heading: The heading says "Parallel flow gives a weighted arithmetic mean", but the same section also derives the cross-layer (series) result k_V. The heading covers only half the section.
- ch 5 [low] Worked example 1, step 5, step 6 and the answer line: k_V is written as 2.1052631578947368×10⁻⁴ m/s (and again as 0.00021052631578947368 m/s). Seventeen significant figures are meaningless for a soil permeability and make the comparison step hard to read.
- ch 5 [low] Section 3, second paragraph: "Some syllabi call k_H and k_V the equivalent horizontal and vertical permeability" suggests a syllabus-specific name, but this is simply the standard name for these quantities; the sentence adds nothing and can confuse.
- ch 5 [low] Section 3, first paragraph: "For inclined layers, rotate the axes" is too glib: rotating to layer-aligned axes gives a full permeability tensor with off-diagonal terms, and flow is generally not along the direction of the rotated axis. A student may think k_H and k_V can simply be re-labelled for any direction.
- ch 6 [low] Section 1: The statement 'Without seepage, the vertical effective stress is σ′ = γ′ z' is only true if the water table is at the ground surface. A student may apply it when the water table is deeper.
- ch 6 [low] Section 3: The symbol k appears in 'uncertainty in γsat, water level and k' but is never defined anywhere in the chapter.
- ch 6 [low] Figure: The plotted line continues below zero (down to about −1.58 kPa at i = 1.2). Effective stress cannot be negative; once grains lose contact, σ′ stays at zero and the soil is quick.
- ch 6 [low] Figure: The caption uses the intercept 10.19 kPa and i = 1.04 without saying which soil gives them, so the numbers look unexplained.
- ch 6 [low] Quiz Q8: F is defined as icr/i, which depends only on γ′ and the gradient; a surcharge does not change icr or i, so it does not raise this F. It only adds confinement and delays boiling. Listing it as a way to 'raise F' contradicts the definition used in the chapter.
- ch 7 [high] Worked example 1, step 4: The unit on the intermediate product is wrong. k × H = (m/s)(m) = m²/s, but the step writes 2×10⁻⁵ × 6 = 1.2×10⁻⁴ m/s. A student copying this line carries a wrong unit into the exam, even though the final answer's unit is correct.
- ch 7 [low] Section 1, formula box: The box says the equation holds for steady flow in 'saturated, isotropic soil' and that k cancels out. k cancels only if k is also constant from point to point. In a non-homogeneous (layered) isotropic soil the governing equation is ∂(k ∂h/∂x)/∂x + ∂(k ∂h/∂y)/∂y = 0, not Laplace's equation.
- ch 7 [low] Section 3, first paragraph: The element is described as 'one flow channel between two equipotentials'. A flow channel is bounded by two flow lines; the piece considered is bounded by two flow lines (distance b apart) and two equipotentials (distance l apart along the flow). The wording muddles the two families of curves.
