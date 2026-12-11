# ce-struct-u6: free-model run

- Book: `books/civil/ce-struct/ce-struct-u6.html`
- Status: ok
- Model calls so far: 16 (57,045 tokens in, 192,807 out), 4.7 minutes

## Checker

```
ce-struct-u6.html: 6 chapters, 11607 words, 7 figures, 124 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [low] Section 2 (flexibility coefficient units; same wording in Section 3 for stiffness): The definition says 'unit force at coordinate j' but the example unit 'radians per kN m' is rotation per unit moment. A student may think a unit force produces radians per kN m, when a unit force at j would give radians per kN.
- ch 1 [low] Section 2 formula and solution line: '[F]−1' is written with a minus sign and a plain 1, so on a phone it reads as 'F minus one' rather than an inverse.
- ch 1 [low] Worked example 1, step 5: A 5 × 5 stiffness matrix for a single plane frame with 5 free displacements is generally fully populated; calling it 'sparse and banded' in this example can mislead. Sparsity is a property of large assembled models, not of this small matrix.
- ch 1 [low] Section 4 table, row 'Enforced at releases or joints': The row label mixes the two methods and does not say what the entry means. A student may not see that it identifies which condition each equation imposes.
- ch 2 [low] Section 3, beams and frames up to degree two: The line 'For a fixed beam, choose one end moment or one vertical reaction' suggests a single release makes a fixed-ended beam determinate. A fixed-ended beam is statically indeterminate to the third degree; releasing one end moment or one vertical reaction leaves a propped cantilever, which is still indeterminate to the first degree.
- ch 2 [low] Quiz Q7, answer: The phrase 'with all other redundants removed' is confusing on the primary structure, where every redundant is already removed. The intended meaning is that only the unit force at j acts, and every other redundant force is zero.
- ch 3 [low] lead: The lead says each member's end forces are stiffness times its end displacements. For a loaded member this is incomplete: the fixed-end forces must be added, which is exactly the point the chapter's first exam trap warns about. A student can read the lead as the full member-force rule.
- ch 3 [low] section 1: "For a beam with axial deformation ignored, the useful DOFs are the rotations at its two ends" is true only when the two ends cannot move relative to each other. If the beam can sway, the two transverse end translations are also free DOFs, and a student may think rotations are always the only element DOFs.
- ch 3 [low] section 2: "P has wL²/12" gives a sign that only holds if counterclockwise moments are positive. Under the clockwise-positive convention the same load gives P = −wL²/12, so the statement as written is convention-dependent.
- ch 3 [low] quiz Q7: The answer says "with the far end held against translation and the other end rotation fixed", which is self-contradictory: the near end is the one rotating, so no other end rotation is left to fix. It also never clearly states that the far end rotation must be zero, which is what makes the coefficient 2EI/L rather than 3EI/L.
- ch 4 [high] Quiz Q5: The v_i–θ_j entry of a beam/frame matrix is 6EI/L², not 2EI/L². 2EI/L is the θ_i–θ_j carry-over term, and 2EI/L² is not an entry of the matrix at all. The number 16,000 kN is therefore also wrong.
- ch 4 [high] Section 2, paragraph after the beam matrix: Calling the 12EI/L³ diagonal 'transverse shear stiffness' is wrong. That term comes from bending, not from shear deformation. Shear stiffness would be of the form GA/(κL). A student will carry the wrong idea into shear-deformation topics.
- ch 4 [low] Exam traps, third bullet: Only the 6EI/L² terms are named as changing sign. Reversing the positive sense of θ also flips the 2EI/L carry-over term (it links θ_i with θ_j); only the diagonal 4EI/L is unaffected.
- ch 5 [high] Section 1, definition of global number 0: The text says 'A local DOF at a support gets global number 0, meaning restrained.' A support can leave a DOF free — in the chapter's own beam, joint B is a roller and θ_B is free, yet the table maps θ_B to 1. A student following the sentence would restrain θ_B and lose a free unknown.
- ch 5 [high] Section 2 and Section 3 vs Worked example step 7: Section 2 says to skip every local DOF mapped to 0, and the example does exactly that: N = 2, θ_A is never assembled, so K has no row or column for θ_A and K_rf and K_rr do not exist. Section 3 then builds reactions from K_rf D_f + K_rr D_r, which is impossible with this matrix. The lead also says the worked example 'recovers reactions', but it stops at the rotations. The two procedures contradict each other.
- ch 5 [low] Exam traps, third bullet: 'Do not apply boundary conditions by zeroing a row and column in the full K unless you also fix the load vector' names the wrong condition. Zeroing works only when the prescribed displacement is zero, and it still destroys the restrained equations, so no reaction can be recovered. The load vector is not the deciding factor.
- ch 6 [low] Section 3, partition method: The reaction formula P_r = K_rf D_f + K_rr D_r is correct only when no external load is applied at the restrained DOF. As written it looks general.
- ch 6 [low] Section 3, penalty method: The phrase 'the row forces D_i ≈ 0' is wrong: D_i is a displacement, not a force, and 'row forces' is unclear.
