# me-som-u5: free-model run

- Book: `books/mech/me-som/me-som-u5.html`
- Status: ok
- Model calls so far: 30 (117,064 tokens in, 300,496 out), 6.2 minutes

## Checker

```
me-som-u5.html: 8 chapters, 14905 words, 9 figures, 153 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [high] Section 3, first sentence: The sentence says a beam has 'two end conditions, one at each end'. This is wrong for a cantilever, where both conditions (y = 0 and θ = 0) sit at the fixed end, and it contradicts the table and the very next paragraph in the same section. It can push a student to look for a spare condition at the free end.
- ch 1 [low] Section 3, table, 'Free' row: The row states M = 0 at a free end without qualification. This holds only when no concentrated moment is applied at that end; a free end carrying a point couple has M equal to that couple.
- ch 2 [high] Section 2, paragraph on overhanging beams: The claim that 'the two constants found from y = 0 at the two supports are still enough for the whole beam' is false when the moment expression is split. An overhanging beam has one moment expression inside the span and another over the overhang, so there are four constants, not two; the two y = 0 conditions plus matched θ and y at the support give the four equations. A student will carry the wrong count into the exam.
- ch 2 [low] Quiz Q7, answer: 'a pure moment produces the same bending moment at every section of that portion' is imprecise: the bending moment in that portion is not constant. What the couple does is cause a constant jump of size M₀ in the moment diagram at the section where it is applied.
- ch 2 [low] figure, node d note: The note 'y = 0 at a support' under 'Boundary conditions' is incomplete, because a fixed end also gives θ = 0, which is the condition that actually makes both constants vanish in the worked cantilever.
- ch 2 [low] Beyond paragraph: 'the element stiffness matrix is what the two constants become when many elements are joined' is misleading: the stiffness matrix comes from the weak form of EI y″″ = q, i.e. from integrals of the curvature of the shape functions, not from turning integration constants into matrix entries.
- ch 3 [high] Section 2, repeated in exam trap 1: Section 2 says that once the closing term is added 'the moment stops growing', and trap 1 says the unclosed UDL makes the moment 'keep growing past the load instead of levelling off'. Neither is right: past b the shear stops changing, so the moment becomes a straight line that still rises while the shear is positive. A student will read 'stops growing / levels off' as a constant moment, which contradicts Q6.
- ch 3 [low] Section 2, load table, couple row: The couple is entered as −M₀⟨x − a⟩⁰ with no mention of the sense of the couple. The point load and UDL rows carry the sign for a downward load, but a couple has no such default, so a student cannot tell whether to write + or − for a given arrow.
- ch 3 [low] Beyond: 'The finite element method build(s) beam elements from exactly these bracket functions' is not correct. Beam elements in finite element software are built from cubic Hermite shape functions and a stiffness matrix; Macaulay brackets are used in symbolic and singularity-function based solutions, not as the element formulation.
- ch 3 [low] Figure: The first row is labelled 'term' with cells 'x', 'x-2', 'x-4', but in the beam of the worked example the first cell 'x' is the reaction term 30x, not a bracket term. The title calls them all bracket terms.
- ch 4 [low] Section 3, theorem 2 statement: The chapter says t_BA 'is not the deflection of B unless the tangent at A is horizontal'. A horizontal tangent alone is not enough: point A must also have zero deflection. For a symmetric simply supported beam the tangent at midspan is horizontal, yet the deviation of another section from that tangent is not that section's deflection, because midspan itself has sagged.
- ch 4 [low] Section 3, definition of t_BA: t_BA is called a 'vertical distance', which reads as a magnitude, but it is then used with signs (the hogging-area trap and the equation for yB both need a signed value). A student can compute the right number and put it in with the wrong sign.
- ch 5 [high] Section 1, sentence defining Vc and Mc: Vc and Mc are given units of kN and kN·m, but the conjugate beam is loaded with M/EI, which is in m⁻¹. Integrating that load once gives a dimensionless slope (radians), and twice gives a length in metres. The worked example uses Vc = 0.01125 (dimensionless) and Mc = 0.0253125 m, contradicting the stated kN and kN·m units.
- ch 5 [high] Section 3 and Exam traps: The blanket statement 'Keeping real supports makes the conjugate beam indeterminate' is false. A simply supported real beam keeps simple supports on the conjugate beam and is determinate. A cantilever kept fixed-free is determinate but gives the wrong end condition. The real rule is that fixed ends must be converted to free ends.
- ch 5 [low] Beyond: The conjugate beam is called a 'force-method idea.' It is not the force (flexibility) method; it is a statics/moment-area analogy for finding displacements.
- ch 5 [low] Section 1 table: The table gives real interior support → conjugate internal hinge but omits the reverse standard conversion: real internal hinge → conjugate interior support.
- ch 5 [low] Worked example 1, step 1: For a downward UDL on a cantilever, the bending moment is hogging (negative by the sagging-positive convention). The chapter says hogging M/EI is an upward load, but the example writes M = +45 kN·m and does not mention the sign. A student may not see why only the magnitude is used.
- ch 6 [low] Section 2, standard table and method of parts: The method of parts tells the student to take the support rotation θ_B from the span under the end moment M₀, but the table gives only the midspan deflection for that case (M₀L²/16EI) and shows a dash for slope. The one number the method needs — the end rotation — is missing, so the student cannot actually finish the calculation from the table given.
- ch 6 [low] Quiz Q7: The answer does not match the three conditions listed in Section 1. Section 1 says: linear elastic material, small deflections (geometry unchanged), and supports that do not settle differently. Q7 lumps the last two into 'unchanged geometry and supports', which repeats the small-deflection point and loses the settlement condition. Equal settlement of all supports is harmless; only relative settlement breaks the addition.
- ch 7 [low] Section 3, after the unit-load formula: The sentence "One formula covers beams, trusses and frames" sits directly under the bending integral Δ = ∫Mm/(EI)dx. A student can read this as saying the same integral applies to a truss, where it does not.
- ch 7 [low] Section 3, unit-load formula definitions: The units of m(x) are never given, and the wording "unit dimensionless load" leaves the student unsure whether m is in kN·m or in metres, which matters for checking the answer.
- ch 8 [high] Worked example 1, step 6 (also the dry-run table and the answer line): The sagging moment at x = 2.5 m is computed as R_A x − w x²/2 only. The hogging fixed end moment M_A = 20 kN·m at A is not subtracted, so the moment does not vanish at B and the value 31.25 kN·m is wrong. With M(x) = R_A x − w x²/2 − M_A: at x = 4 m, 100 − 80 − 20 = 0, which confirms the correct expression.
- ch 8 [high] Section 3, three-moment equation: With the stated convention (support moments negative when hogging, i.e. sagging positive) and x̄ measured from the outer supports, the free-bending-moment terms on the right must be negative. The formula as printed contradicts the chapter's own result: for two equal spans with UDL on both, 2M_B(2L) = 6(wL³/12)(L/2)/L × 2 = wL³/2 gives M_B = +wL²/8, not −wL²/8, so the printed equation and the printed answer disagree.
- ch 8 [low] Section 3, definition list under the formula: 'Δ₁ and Δ₂ are relative support settlements' does not say relative to what, or which direction is positive, so a student cannot use the settlement term.
- ch 8 [low] Section 1, kinematic indeterminacy sentence: 'it is simply the number of unknown rotations at the supports' is loose: rotations at fixed ends are known to be zero, and only free joints are unknown.
