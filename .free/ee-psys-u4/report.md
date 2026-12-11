# ee-psys-u4: free-model run

- Book: `books/eee/ee-psys/ee-psys-u4.html`
- Status: ok
- Model calls so far: 20 (95,051 tokens in, 208,643 out), 4.8 minutes

## Checker

```
ee-psys-u4.html: 6 chapters, 13625 words, 7 figures, 146 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [low] Section 1, formula block: The formula and the text use two terms that are never defined: 'infinite bus' and 'pu' (per unit). A first-year reader cannot tell what a strong bus with fixed voltage means, or how a pu value relates to MW.
- ch 1 [low] Section 2, table and the paragraph on steady-state stability: The steady-state study is said to be followed for 'seconds to minutes', which is longer than the dynamic study's 'several seconds onward'. As written, the small-disturbance study appears to run longer than the multi-swing study, the opposite of the intended order.
- ch 1 [low] Section 2, paragraph on steady-state stability: 'A factory switching on' is a step change in load, not a small slow change, so it is a poor example of the steady-state (small-disturbance) case and can confuse students about disturbance size.
- ch 1 [low] Figure spec and caption: The tree root is labelled 'Stability' with branches Steady state, Transient and Dynamic, but the caption says voltage stability is a separate class and not a branch. The root label therefore contradicts the caption and suggests voltage stability is missing from an otherwise complete tree.
- ch 1 [low] Exam traps, item 4: 'Mixing a pu value with a base-quantity MW value' is unclear wording; a student may not see that the error is using two different bases.
- ch 1 [low] Section 2, transient stability paragraph: It says only that the transient study is nonlinear and solved in time, and skips the equal-area criterion, which many syllabi use for the single-machine case and which is the standard hand method for fault-clearing time.
- ch 1 [low] Section 2 and Section 3, cross references: References such as 'see 4.3 and 4.4' and 'see 4.6' are plain text, so a reader on a phone cannot jump to those chapters as the book style intends.
- ch 2 [high] Exam traps, fifth bullet: The claim about reactances is reversed. The synchronous reactance Xd is larger than the transient reactance Xd′, so Pmax = EV/X is smaller with Xd, not larger. Using Xd therefore makes the first swing look worse, not safer.
- ch 2 [low] Section 1, H formula: The units do not balance as written. With J in kg·m² and ωm in rad/s, ½Jωm² comes out in joules, but S is stated in MVA, so dividing gives 10⁻⁶ s, not seconds.
- ch 2 [low] Section 2, third and fourth derivation bullets: The jump from the mechanical torque equation to M d²δ/dt² is not shown. The pole-pair conversion from ωm to electrical δ is dropped, and 'write the per-unit speed change as dδ/dt' is loose: in per unit the speed deviation is (1/ωs)dδ/dt, which equals dδ/dt only when δ is in electrical radians and speed is near synchronous.
- ch 2 [low] Section 3, line after the damped swing equation: ωn = √(Ps/M) is called 'the oscillation frequency', but it is the undamped natural frequency. With the damping D just introduced, the actual oscillation frequency is lower.
- ch 3 [high] Section 1, paragraph 2: The sentence "Beyond some angle δmax, that curve falls below Pm; here the rotor decelerates" puts the deceleration in the wrong region. The rotor decelerates between δc and δmax, where the post-fault curve is above Pm. Beyond δmax the curve is below Pm, so the rotor accelerates again and the machine slips a pole. A student reading the sentence as written gets the physics backwards, and it also contradicts the A2 definition two lines later.
- ch 3 [low] Section 1, stability test paragraph: "If A2 ≥ A1, the rotor reaches δmax with zero speed and swings back" is only exactly true at A1 = A2. When A2 > A1 the rotor reaches zero speed at some angle before δmax.
- ch 3 [low] Section 2, closed form for cos δc: The closed form divides by (Pmax,post − Pmax,d) and the chapter never says this must not be zero. If the during-fault and post-fault limits are equal the formula is undefined, and a student applying it blindly gets a division error.
- ch 3 [low] Section 3, last paragraph: "This is why clearing time specifications are tighter for some generator-transformer units" is vague. It does not say which units or why, so the student cannot connect it to the H in the formula above.
- ch 4 [low] Figure (Modified Euler flowchart), node 'init': The initial-condition node is labelled 'δ₀, ω₀', but the chapter's state variable is the speed deviation Δω, not the absolute speed ω. A student may plug in 314 rad/s for ω₀.
- ch 4 [low] Worked example 1, steps 4 and 5: Because Δω₀ = 0, the predictor leaves δ unchanged, so α_p comes out exactly equal to α₀. The corrector therefore does nothing for the speed update, and the example does not show the correction working; it looks identical to plain Euler for Δω.
- ch 4 [low] Section 3, step-size paragraph: 'Common transient stability runs use Δt from 0.01 s to 0.05 s for 50 Hz systems' is loose: 0.05 s is used with implicit/trapezoidal integrators, not with explicit Euler, where it risks visible numerical growth for a rotor oscillation period near 1 s.
- ch 4 [low] Section 3, 'Too large a step makes explicit Euler overshoot, oscillate, or grow': For an undamped rotor oscillation, explicit Euler grows on every step, not only on large ones; each step multiplies the amplitude by √(1 + (ω_nΔt)²), which is always above 1. The text implies small steps remove the growth entirely.
- ch 4 [low] Section 3, 'always check by halving Δt. If the curve changes, the step was too large': Any change of Δt changes the curve slightly, so the test as written can never pass.
- ch 5 [high] Exam traps, Mixing MVA bases: The base-change formula for the inertia constant H is inverted. H is stored energy per MVA, so converting from an old MVA base Sold to a new base Snew gives Hnew = Hold × Sold/Snew. The printed formula Hnew = Hold × Snew/Sold would, for example, turn H = 4 MJ/MVA on 100 MVA into 40 on 1000 MVA instead of 0.4.
- ch 5 [high] Worked example 1, dry run table: The table gives the unit of sin δ12 as pu. A sine is a dimensionless ratio, not a per-unit quantity.
- ch 5 [low] Section 3 last paragraph and Exam traps, Taking Heq = H1 + H2: The text first says Heq combines like two resistors in parallel, but later calls H1H2/(H1+H2) the 'series' value. With the resistor analogy this is the parallel combination, so the terminology is inconsistent and can confuse students.
- ch 6 [high] Section 2 (Q–V curve paragraph) and Quiz Q5: The axis and the margin are described inconsistently. The text says the curve 'plots voltage V against reactive power Q', which puts V on the vertical axis and Q on the horizontal axis. It then says 'the vertical distance from the operating point to the bottom is the reactive margin'. With V vertical, a vertical distance is measured in volts, not in Mvar, so the margin has the wrong unit and the 'bottom' of a V-vertical curve is not the reactive limit.
- ch 6 [low] Section 1, last sentence: Equating voltage stability with voltage security can mislead. Voltage security is the wider idea: the system can meet the load and survive credible contingencies without voltage collapse. Voltage stability is one part of it, and the margin to the nose is what security assessment measures.
- ch 6 [low] Worked example 1 (code block): The block ends with 'dry run: {head: [], rows: []}', an empty table that a student will read as a missing or failed output.
