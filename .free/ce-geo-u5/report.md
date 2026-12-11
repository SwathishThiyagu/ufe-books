# ce-geo-u5: free-model run

- Book: `books/civil/ce-geo/ce-geo-u5.html`
- Status: ok
- Model calls so far: 31 (109,758 tokens in, 374,166 out), 9.8 minutes

## Checker

```
ce-geo-u5.html: 9 chapters, 15642 words, 10 figures, 161 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [low] Section 1, plastic equilibrium paragraph: It says plastic equilibrium means failure has been reached 'at every point on the potential failure plane'. In the Rankine state the whole soil mass between the wall and the failure wedge is at limiting equilibrium, and failure is possible on two conjugate slip planes, not on one plane.
- ch 1 [low] Section 1, Mohr circle sentence: It says 'the circle passes through σ′v and its diameter is |σ′v − σ′h|'. A student can read this as the circle touching only σ′v and never see that σ′h is the other end of the diameter.
- ch 1 [low] Section 2, active state paragraph: 'The soil stretches horizontally' is fine, but the Quiz Q4 answer says the soil 'relaxes in horizontal tension'. In the active state the horizontal effective stress is still compressive (24 kPa in the worked example); no tension is needed for a wall to reach the active state in dry sand.
- ch 1 [low] Quiz Q7 answer: 'Even a short embedment gives a large resisting force' overstates it. The 9× ratio is per unit area at the same depth. The passive force on 1 m of embedment is only ½ Kp γ h², which is small beside the active thrust on a tall wall.
- ch 1 [low] Figure caption and blocks: The figure quotes K0 = 0.5, Ka = 0.333, Kp = 3.00 and a base vertical stress of 72 kPa without giving the soil properties they come from. The figure comes before the worked example, so the reader meets unexplained numbers.
- ch 2 [low] Section 1: The assumption list says the backfill must be dry, homogeneous and cohesionless, but Section 3 then applies the same theory to a cohesive backfill. A student can read this as a contradiction.
- ch 2 [low] Section 1: 'Simple but strict' is vague; 'strict' does not say what is restricted or why.
- ch 2 [low] Exam traps, trap 5: 'Using total unit weight with effective friction angle below the water table' is imprecise. The friction angle does not change with the water table; the error is using total vertical stress where effective vertical stress belongs.
- ch 2 [low] Section 2: 'At the top z = 0, both are zero' is true only for the cohesionless case. In the cohesive case of Section 3 the active pressure at the top is negative, so the sentence can mislead if read as a general rule.
- ch 3 [high] Lead: The lead says Rankine's theory cannot handle a sloping backfill β. Rankine's theory does give a coefficient for a uniform backfill sloping at angle β (with a smooth wall, the failure plane assumed parallel to the slope). Coulomb's real advantage is that it handles wall friction δ, a wall back that is not vertical, and a broken or irregular soil surface.
- ch 3 [low] Quiz Q2: The answer ('the soil can slide only when the wall thrust is large enough for some plane; the largest equilibrium P is the one mobilised') does not explain why the largest P is the one mobilised. To a student it can read backwards: the wall thrust falls during active movement, so 'large enough' needs justification.
- ch 3 [low] Figure, node e: The node reads 'Critical plane θ = 60°' without conditions. 60° is critical only because φ = 30° and δ = 0 in the worked example; with other φ or with δ ≠ 0 the critical angle changes, so a student may memorise 60° as a general answer.
- ch 3 [low] Section 1 and Worked example 1: W and P are reported in kN/m but the chapter never says the forces are per metre length of wall, nor that the area is per metre run. The units look like a line load rather than a thrust on a wall strip.
- ch 3 [low] Exam trap and Quiz Q4: Taking δ = 0 as 'conservative' is true for the magnitude of the thrust, but with wall friction the resultant acts higher up the wall than H/3, so the overturning moment is not always reduced by using δ = 0. Calling the result simply 'conservative' hides this.
- ch 4 [high] Section 1: The sentence 'increasing θ raises W but reduces tan(θ − φ)' is backwards. For a vertical wall with horizontal backfill, increasing the trial plane angle θ makes the wedge narrower, so W decreases, while the angle term tan(θ − φ) increases.
- ch 4 [low] Section 1, formula: The formula P = W tan(θ − φ) gives a positive thrust only when θ > φ. For θ ≤ φ the wedge cannot form and the expression becomes zero or negative. The condition θ > φ is not stated.
- ch 4 [low] Section 2, Culmann steps: The step 'Lay off W on the φ-line to the force scale; draw the reaction line at φ to the normal of the trial plane' does not say that the reaction line is drawn from the end of the W vector. A student may draw it from the heel.
- ch 5 [high] Quiz Q4: The question says the water table is 1 m above the base, so the submerged height is 1 m. The answer uses z_w = 3 m, which corresponds to a water table 1 m below the top.
- ch 5 [low] Section 1: The symbol z_w is used both for local depth below the water table in u = γ_w z_w and for the total submerged height in the water thrust formula ½γ_w z_w². This can confuse students about which depth to square.
- ch 5 [low] Section 1, line-load sentence: 'Add its weight to the wedge' is imprecise for a line load. A line load is a force per metre length, not a weight.
- ch 6 [high] Section 1 (list of forces), Pp line: Pp is said to act at H/3 above the base, but H is defined there as the wall height. The passive resultant acts at one-third of the depth of the soil standing in front of the wall, measured up from the base. Using the full wall height gives a wrong lever arm and a wrong resisting moment whenever the front soil is shallower than the wall.
- ch 6 [low] Section 2, definition of MR: MR is said to come only from W and soil on the heel. If Pp is being counted in the sliding check, its moment about the toe is also a resisting moment, and so is the vertical component of the thrust when wall friction or a sloping backfill is present. Leaving them out understates Fo.
- ch 6 [low] Worked example 1, answer: The same numbers also fail the bearing/middle-third check: the resultant sits at (200 − 133.3)/200 ≈ 0.33 m from the toe, so e ≈ 1.25 − 0.33 = 0.92 m, which is far more than B/6 = 2.5/6 ≈ 0.42 m. The answer names only sliding, so a student may conclude the wall is otherwise sound.
- ch 6 [low] Section 1, flexible walls sentence: "Bend and shed load" is vague and can be read as saying sheet piles carry less load overall. They bend and mobilise passive resistance below the dredge line, and their net pressure diagram is not the simple triangle used here.
- ch 7 [high] Section 1: The definition of a finite slope as one where 'height and length are of the same order' is not correct. A long embankment or canal bank (say 8 m high and 500 m long) is a finite slope and is analysed by circular-slip methods, not as an infinite slope. Length compared with height does not decide the class; limited height and a curved failure surface do.
- ch 7 [low] Exam traps, item 1: 'Using total unit weight below the water table' is not itself a mistake: the saturated unit weight correctly gives the total stress σ, from which u is then subtracted. As written, a student may think saturated unit weight must never be used below the water table.
- ch 7 [low] Exam traps, items 2 and 3: The two traps make the same point (toe failure vs base failure vs slope failure) in slightly different words. Repeating it adds length without adding a new mistake to avoid.
- ch 7 [low] Section 3: The relation σ′ = σ − u is written without saying what σ is. In Section 1, σ′ is already defined but σ (total normal stress) is not, so a student may not see that the subtraction is at the same point.
- ch 7 [low] Section 2: The word 'slope failure' is used both for the general phenomenon (chapter title, causes section) and for one subtype of rotational failure ('A slope failure exits on the face above the toe'). A beginner can read the second sentence as a general statement.
- ch 7 [low] Section 4: 'A small increase in β or a small drop in φ can take F below 1' is true only when F is already near 1. Read literally, it suggests any small change causes failure.
- ch 8 [low] Section 1, definition of α_i: The phrase 'positive on the downhill side' is ambiguous. A student can read it as 'the slice is on the downhill part of the slope', which would make every toe slice positive and reverse the sign convention used later.
- ch 8 [low] Section 1, Δl_i formula: 'For vertical sides, Δl_i = b / cos α_i' does not say what b measures. If a student takes b as the width measured along the sloping base, the formula gives the wrong Δl.
- ch 8 [low] Quiz Q2 answer: Saying F is 'independent of R' can be misread as meaning F does not change with the trial circle. R cancels only for one chosen circle; shifting O or changing R changes α_i, Δl_i and W_i, and therefore changes F.
- ch 8 [low] Section 3, refinements: The chapter says the ordinary method is approximate but does not say in which direction. Students then compare its F with Bishop's without knowing which is conservative.
- ch 9 [high] Section 1, last paragraph (depth factor D): The direction of the D effect is reversed and the sentence contradicts Section 2. A shallow hard stratum restricts the slip circle to a shallower, smaller toe circle, which is less critical than the deep base circle. So for the same β and φ = 0 the chart value Ns is smaller, not larger. The chapter itself says a larger Ns gives a lower F, so 'Ns is larger and the slope is safer' cannot both be true.
- ch 9 [high] Exam traps, item 4 (depth factor D): Same reversed direction: 'a shallow hard layer raises Ns and changes F'. Restricting the circle to a toe circle lowers Ns, which raises F.
- ch 9 [high] Quiz Q6: The slope angle β is never given, so no chart value can be read at all. The answer's claim that the correct chart 'gives F well above 1' is not implied by the data and can fail for a steep slope, where the φ′ = 30° chart value is small and F = c′/(Ns γ H) can drop near or below 1.
- ch 9 [low] Section 1, first paragraph after the formula: 'The chart covers ... φ up to about 35°' overstates the usual chart range; the commonly reproduced Taylor charts stop at about φ = 25°, and some versions at 30°.
