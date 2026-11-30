# e-mech-u6: free-model run

- Book: `books/common/e-mech/e-mech-u6.html`
- Status: ok
- Model calls so far: 26 (104,312 tokens in, 208,786 out), 7.3 minutes

## Checker

```
e-mech-u6.html: 8 chapters, 15017 words, 9 figures, 148 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [high] Section 1, final paragraph: The sentence 'a negative α simply means the spin is slowing down' is wrong in general. With one positive sense fixed, a negative α only means the angular acceleration points in the negative sense; whether the shaft slows or speeds up depends on the sign of ω. If ω is already negative (turning the negative way), a negative α makes the spin faster.
- ch 1 [low] Section 2, opening sentence: 'Integrating ω = dθ/dt once and twice gives three equations' is imprecise. The first equation comes from integrating α = dω/dt; the second from integrating ω = dθ/dt; the third is obtained by eliminating t between them, not by integration.
- ch 1 [low] Section 3, paragraph on total acceleration: 'A spinning body is never in equilibrium' is too loose. A body in steady rotation can be in dynamic balance, yet its individual particles keep accelerating towards the axis, so it is not in static equilibrium.
- ch 1 [low] Quiz Q6 answer: The sentence about normal acceleration is garbled ('in the ratio 1:2 as well for the radius but the square of ω is common, so the ratio is 1:2'), which makes the candidate re-read it twice.
- ch 2 [low] Lead: The lead defines general plane motion as motion 'whose points stay in one plane'. Only a flat body moving in its own plane satisfies that literally; a real 3-D body in plane motion has different points moving in parallel planes, which Section 1 states correctly. Students reading only the lead get a definition that contradicts the section below it.
- ch 2 [low] Lead: 'door closers' is a loose example: the door leaf itself is in pure rotation about its hinge, and only the closer arm is in general plane motion. A student may take away the wrong picture of the door as an example of general plane motion.
- ch 2 [low] Section 3: 'This is why a rolling tyre's bottom is pressed hard against the road' draws a cause-and-effect that is not right. The contact force is set mainly by the vertical load carried by the tyre; the upward acceleration ω²r of the contact element is a kinematic fact that the contact force must be consistent with, not the reason the tyre is loaded.
- ch 3 [high] Figure (velocity polygon): The drawn vectors point the wrong way compared with the worked example. Node B sits at (1, 0.9) below O at (1, 3.5), so O→B reads as vB pointing downward, but the example finds vB = 2.6 m/s upward. Also A→B drawn from (2.6, 3.5) to (1, 0.9) has direction (−1.6, −2.6), which is neither the correct vB/A = (−1.5, +2.598) m/s (up and to the left) nor perpendicular to the rod direction (0.433, 0.25). A student reading the polygon would get both directions wrong.
- ch 3 [low] Section 2, pin joint sentence: 'For a pin joint, both points have the same acceleration' is unclear — it does not say which two points, and a reader may think two different points on one link share an acceleration.
- ch 3 [low] Section 3, four-bar link: 'the coupler point as B' conflicts with the next sentence, 'both vA and vB are perpendicular to their cranks'. In standard usage a coupler point is a point on the coupler, whose velocity is not perpendicular to any crank, so the two sentences contradict each other.
- ch 3 [low] Quiz Q5: The direction of vB is not given ('vB = 2 m/s vertical'), yet the answer assumes it points up. If vB points down, ω = 2.83 rad/s clockwise, so the question as printed has two valid answers.
- ch 4 [high] Section 3, dead-centre bullet: The claim that the two perpendiculars 'can be parallel' at dead centre is wrong. At dead centre the slider velocity is zero, not parallel to the crankpin velocity, so the perpendicular to it cannot be drawn at all. (The perpendicular to v_crankpin is the line along the crank, i.e. along the rod; the IC of the rod is actually the slider itself, since v_slider = 0.) The perpendiculars are parallel only in a different position, when the crankpin velocity and slider velocity are parallel (crank perpendicular to the slider axis), and then the IC is at infinity and the rod's angular velocity is zero.
- ch 4 [high] Section 1, paragraph 3: 'One material point of the body ... coincide[s] at the IC' is false whenever the IC lies outside the physical body, which is the normal case for a ladder or a rod on floor and wall. In the chapter's own worked example the IC at (1.2 m, 1.6 m) is not on the rod, so no material point of the rod is at rest.
- ch 4 [low] Figure: The drawn node positions do not match the stated distances: A(3, 0.4) to IC(3, 2.4) is 2.0 units and B(0.4, 2.4) to IC(3, 2.4) is 2.6 units, so the sketch scales to roughly 1.2 m and 1.6 m rather than the 1.6 m and 1.2 m of the worked example. A student measuring the figure gets a different ω than 1.875 rad/s, and the two edge labels give no distances.
- ch 5 [low] Section 1: "The moment equation has no force information" misleads: ΣM_G is built entirely from the external forces and their perpendicular distances, so students may think the two equations use independent data and forget to carry the same forces into both.
- ch 5 [low] Section 3 / exam traps: The traps warn against "forgetting the m a_G term" when taking moments about an accelerating point, but the chapter never writes that corrected equation, so a student does not know what term to add.
- ch 5 [low] Quiz Q4: "Clockwise spin" is only correct if the incline is drawn falling to the right. With no figure in the answer, the sense is ambiguous and a student drawing the slope the other way will think the answer is wrong.
- ch 5 [low] Quiz Q6: The answer stays qualitative ("differ by the amount needed for I_O α") and never gives the relation, which is the small step the question is testing.
- ch 6 [low] Section 1, flywheel sentence: "every point has speed ωr" is imprecise: r is not defined here, and a point on the axis does not have speed ωr.
- ch 6 [low] Section 1, general plane motion formula: The line mixes a scalar term and a vector term without saying so: IGω is written as a scalar while r × m vG is a cross product whose sign comes from the k-direction.
- ch 6 [low] Section 3, solution steps, last line: The symbol t in θ = ω₁t + ½αt² clashes with the interval t₂ − t₁ used for the impulse, and θ is not defined as the angle turned from the start.
- ch 6 [low] Lead: "defines angular momentum H = Iω" is stated without saying that I and the axis must match; a student may apply Iω about any point in general plane motion.
- ch 7 [low] Section 1, spring work bullet: The symbol x in U = −½k(x₂² − x₁²) is never defined. A student may read x as the position coordinate of the body rather than the spring's stretch (or compression) from its natural length, and then apply the formula with the wrong sign or wrong value.
- ch 7 [low] Section 3, power sentence: P = F·v is written without saying that v must be the velocity of the point where F is applied. For a rigid body that both translates and spins, the point of application may move faster or slower than the centre of mass, so using v_G blindly gives a wrong power.
- ch 8 [high] Figure caption: The caption says the stiff spring completes two cycles and the soft one one cycle in the one second shown. With ω_n = 20 rad/s the stiff spring completes 20/2π = 3.18 cycles in 1 s, and with 10 rad/s the soft one completes 10/2π = 1.59 cycles. The plotted points agree with 3.18 and 1.59 cycles, so the caption contradicts its own graph.
- ch 8 [high] Exam traps, last bullet: The bullet says 'The square root is √(m/k), not √(k/m)'. This is backwards for the angular frequency: ω_n = √(k/m), and it is only the period that carries √(m/k). A student reading this will write the wrong formula.
- ch 8 [low] Figure caption and plotted series: The caption says each mass was 'pulled 50 mm and released', which starts the motion at x = X (a cosine curve). The plotted curves are 0.05 sin(20t) and 0.05 sin(10t), which start at x = 0 with maximum speed — the case of a mass struck from the equilibrium position.
- ch 8 [low] Section 3 (damping sentence): 'For ζ < 1 the amplitude shrinks a little each cycle' is misleading: just below ζ = 1 the decay per cycle is large, not small. The size of the decay depends on how close ζ is to 1.
