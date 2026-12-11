# ee-psys-u2: free-model run

- Book: `books/eee/ee-psys/ee-psys-u2.html`
- Status: ok
- Model calls so far: 15 (54,611 tokens in, 165,077 out), 6.8 minutes

## Checker

```
ee-psys-u2.html: 5 chapters, 9581 words, 6 figures, 108 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [high] Section 3 (Setting up a study): DC load flow is listed among the iterative methods ('Guess the unknown voltages and iterate: Gauss-Seidel, Newton-Raphson, fast decoupled or DC load flow'). DC load flow is not an iterative solver of these nonlinear equations; it is a one-shot linear approximation that drops Q and |V| entirely and solves only for angles (P = B'θ). A student will think DC load flow iterates on the same equations.
- ch 1 [low] Section 2, first paragraph: 'If P and Q were fixed everywhere, losses would be overdetermined' is loose wording. Losses are not overdetermined; the equation set becomes over-specified and has no consistent solution because the losses are unknown.
- ch 1 [low] Section 1, the two formulas: The symbols V_i and V_j in the P and Q equations stand for voltage magnitudes, but earlier in the same section V_i was defined as the complex phasor V_i = |V_i|∠θ_i. The same letter is used for two different quantities.
- ch 1 [low] Lead: 'The input is the network admittance matrix and the power injected or drawn at each bus' is not true at the slack bus, where P and Q are outputs, and at a PV bus, where Q is an output.
- ch 2 [high] Section 2, sweep step 'Compute ΔPi … and ΔQi … at every bus', and Quiz Q2: The mismatch test is applied at every bus, including PV and slack buses. At a PV bus Q is not a specified quantity, so Qispec does not exist and the Q mismatch there does not fall to zero at the solution (it settles at the generator's Q output); at the slack bus neither P nor Q is specified. A student following this rule would keep sweeping, or declare false non-convergence, on a correct solution.
- ch 2 [low] Section 3, acceleration formula: The formula Vi(k+1) ← Vi(k) + α(Vi(k+1) − Vi(k)) uses Vi(k+1) on both sides, so the reader cannot tell which value is the raw update from the update formula and which is the accelerated result.
- ch 2 [low] Section 2, PV bus handling: The chapter never says that the Q found at a PV bus must be checked against the generator's Q limits, and that a bus whose Q limit is violated is treated as a PQ bus in the following sweeps.
- ch 2 [low] Section 2, stopping rule: 'ε = 10−4 pu' has no superscript, so on a phone screen the student can read it as 10 minus 4, i.e. 6 pu, which is not a tolerance at all.
- ch 3 [low] Exam traps, trap 1: It says freezing the Jacobian 'is the fast-decoupled approximation'. That contradicts the standard definition and the chapter's own Q5, which correctly calls a frozen Jacobian a quasi-Newton method. The fast-decoupled method does not freeze J; it replaces it with two constant, simplified matrices (B′ and B″) obtained using V ≈ 1 pu and small-angle assumptions.
- ch 3 [low] Exam traps, trap 3: 'If you use ΔV/V, multiply the N and L columns by V' is imprecise. If the variable for bus j is ΔV_j/V_j, then each entry in column j is scaled by that bus's own voltage V_j, so the factor differs from column to column.
- ch 4 [high] Section 2 and Worked example 1 step 3: B' is defined from branch reactances, B'_ii = sum 1/x_ik. For the given Ybus, the branch series admittance is 2 - j6 pu, so the branch impedance is z = 0.05 + j0.15 pu and x = 0.15 pu. Under the stated definition B' = 1/x = 6.667, not 6. The example uses B' = -B22 = 6, which is the negative Ybus susceptance construction, not the branch-reactance construction. This makes the angle update wrong under the chapter's own definition: Δθ2 = -0.5/6 = -0.0833 rad instead of -0.5/6.667 = -0.075 rad (-4.30°).
- ch 4 [low] Beyond: XB and BX are variants of the fast decoupled method (different ways of forming B' and B''), not matrix orderings.
- ch 4 [low] Section 2 step list and Figure: The convergence check appears after the updates but uses mismatches computed before the updates. This can cause one unnecessary iteration.
- ch 5 [low] Quiz Q3: The answer says '1/x is the line susceptance'. For a lossless line the series susceptance is b = −1/x (the imaginary part of y = 1/(R + jx) with R = 0); 1/x is only its magnitude, and the positive sign appears in B_DC because of the chosen sign convention. The sentence 'Because R = 0, so x carries the flow' is also grammatically tangled.
- ch 5 [low] Section 2, matrix form and solution: The chapter never says why the slack row and column must be deleted. A student can build the full B_DC, find it cannot be inverted (every row sums to zero because losses are zero) and not know the reason.
