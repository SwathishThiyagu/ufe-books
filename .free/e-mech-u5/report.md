# e-mech-u5: free-model run

- Book: `books/common/e-mech/e-mech-u5.html`
- Status: ok
- Model calls so far: 25 (94,793 tokens in, 188,648 out), 5.0 minutes

## Checker

```
e-mech-u5.html: 8 chapters, 14887 words, 9 figures, 152 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [high] Figure caption (train v-t graph): The caption says 'area under the line gives distance'. Everywhere else the chapter states correctly that the area under a v-t graph gives displacement, and the exam traps warn against treating it as distance. The caption contradicts both.
- ch 1 [high] Quiz Q6 answer: The answer writes the decay law as 'v = v₀e−kt'. Without the exponent the expression means v₀ times e minus k times t, which is wrong and will confuse a reader.
- ch 1 [low] Section 3, bullet for a = f(v): 'Integrate ∫ dv/f(v) = t' is written as an indefinite integral but set equal to t, so the integration constant (or the limits v₀ to v) is missing. The same shorthand appears in the f(t) and f(x) bullets, but there the initial conditions are mentioned right after; here it reads as an exact result.
- ch 2 [high] Section 1: The radius-of-curvature formula for a plane curve is printed as ρ = [1 + (dy/dx)²]3/2 ÷ |d²y/dx²|. The exponent 3/2 has lost its superscript, so read literally the formula multiplies the bracket by 3/2 instead of raising it to the power 3/2. A student who applies it will get the wrong curvature.
- ch 2 [low] Figure caption: The caption says the tangential and normal parts in the worked example are 3 m/s² and 5 m/s², but the example gives at = −3 m/s² because the car is braking. The sign matters in a chapter about direction.
- ch 2 [low] Section 2: "There the radial direction is the normal direction" is not exact: er points outward from O, while en points inward to the centre of curvature. The line is shared, the sense is opposite, which is exactly why ar = −rθ̇² carries a minus sign.
- ch 2 [low] Exam traps, last bullet: The trap "forgetting that ρ is a length in metres, so v²/ρ gives m/s² and not m/s" states the correct outcome but not the slip it is warning against; a student cannot tell what mistake to avoid.
- ch 3 [high] Section 1, last sentence: It says a launch from a height changes the starting y and v_y. If the launch speed and angle are unchanged, the initial vertical velocity is still v_y = u sinθ. Height changes the starting y and the vertical distance to the ground, not v_y.
- ch 3 [high] Quiz Q6, answer: The answer says the flight time and height swap for 30° and 60°. Their ranges are equal, but T ∝ sinθ and H ∝ sin²θ, so the times and heights are different, not swapped.
- ch 3 [low] Worked example 1, step 3: The line 17.32 × 2.04 = 35.31 m is not correct with the rounded time shown; 17.32 × 2.04 = 35.33 m. The final 35.31 m is correct only when using the unrounded time.
- ch 4 [high] Figure (vector triangle spec): The drawn geometry contradicts the labels and the caption. Node O is at (0,1), A at (2,1), B at (2,3), so vA is drawn east (correct) but vB is drawn diagonally north-east instead of north, and the accent edge A→B is drawn straight north (length 2) instead of north-west. In this drawing the right angle sits at A, so the sides are 15, 25, 20 with 20 as the hypotenuse; the caption's claim 15² + 20² = 25² and the stated 25 m/s in the direction 53.13° north of west are not shown anywhere. Scale is also inconsistent (15 drawn as 2 units, 20 drawn as 2.83 units).
- ch 4 [low] Section 2 (rain and moving frames): "tilt the umbrella toward the relative velocity" is ambiguous and can be read as tilting it backwards, because for a walker moving east the relative rain velocity points west and down, while the umbrella must lean forward into the walking direction. A student can copy the wrong tilt into an answer.
- ch 5 [low] Section 2, third coordinate system (r, θ formulas): ΣFr and ΣFθ appear in the formulas but are never defined, unlike ΣFx, ΣFy, ΣFz, ΣFt and ΣFn. The system is also never named here, yet the Beyond paragraph later calls it 'the cylindrical form', so the student has to guess that this is the polar/cylindrical system.
- ch 5 [low] Section 2, third coordinate system, wording of the radial term: Saying 'the term r θ̇² is the centripetal part' hides the minus sign in ΣFr = m(r̈ − r θ̇²). A student may carry r θ̇² with a plus sign into the radial equation.
- ch 5 [low] Exam traps, third bullet: 'On a horizontal floor N = mg' is stated without conditions. It is false when the applied force has a vertical component or the body has vertical acceleration; a student may apply it blindly to an inclined pull on a horizontal floor.
- ch 5 [low] Exam traps, fourth bullet: μ_s is used ('limiting static friction μ_s N') without ever being defined; only μ_k is defined, in the worked example.
- ch 5 [low] Quiz Q6: The question asks for the solution 'using D'Alembert's principle', but the answer works purely with ΣF = ma and only mentions inertia forces in the last sentence. The method asked for is not demonstrated.
- ch 6 [high] Figure aria text: The spoken description reverses the plotted data. In the plot PE = 2×9.81×x and KE = 2×9.81×(5−x), so at height 0 the PE is 0 J and the KE is 98.1 J, and at height 5 m the PE is 98.1 J and the KE is 0 J. The aria says potential energy falls from 98.1 J to zero while kinetic energy rises from zero to 98.1 J, which describes the opposite sense and contradicts both the curves and worked example 1 (block starts from rest at the top).
- ch 6 [low] Section 1, closing sentence: 'judged by joules per metre' is not a unit of work; joules per metre is a force (N). In a section that has just defined work in joules, this mixes the two quantities and can confuse a reader.
- ch 6 [low] Section 3, second bullet: 'count it once or not at all' is ambiguous. For a system of particles joined by a rigid link or inextensible string the internal pair cancels, so its work is never counted; only when you take one body alone does the tension or link force become external and get counted once.
- ch 7 [low] Exam traps, fourth and fifth bullets: The trap reads 'Using distance instead of time gives a work-energy quantity, not impulse'. Dividing a momentum change by a distance does not give work or energy, so a student can read this as a formula rule and get a wrong quantity. The real contrast is force × time (impulse) versus force × distance (work).
- ch 7 [low] Section 2: J = ∫F dt is given only as an integral. The graphical reading that students actually use in the exam, impulse = area under the F–t graph (signed), is never stated.
- ch 7 [low] Quiz Q2: The answer says 'A centripetal resultant force supplies nonzero impulse' without a time interval. Over one full revolution the net impulse is zero, so the statement as written contradicts itself for that interval and a student may be marked wrong for repeating it.
- ch 7 [low] Quiz Q3: Section 1 advises taking the positive axis along the initial motion, but Q3 takes positive away from the wall, which is opposite to the incoming velocity, without saying why. Students following the earlier rule will get −3.6 N·s and think they are wrong.
- ch 8 [low] Section 1, definition of e: The text calls (v₂ − v₁) and (u₁ − u₂) 'relative speeds'. They are signed relative velocities and can be negative (for example when a ball reverses). A student may take absolute values and lose the sign convention that the rest of the chapter depends on.
- ch 8 [low] Section 3, rebuilding velocities: tan θ = vₜ/vₙ does not fix which quadrant the velocity lies in. If vₙ is negative, the formula gives the wrong direction for the final velocity.
