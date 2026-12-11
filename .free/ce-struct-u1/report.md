# ce-struct-u1: free-model run

- Book: `books/civil/ce-struct/ce-struct-u1.html`
- Status: ok
- Model calls so far: 24 (85,761 tokens in, 174,083 out), 5.3 minutes

## Checker

```
ce-struct-u1.html: 6 chapters, 11935 words, 7 figures, 121 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [low] Section 1, sign convention paragraph (and Quiz Q1): Three sign conventions are listed together, but the third one — 'a sagging moment is positive' — is a convention for internal bending moment, not for the ΣM = 0 equation. In the moment equation you need a sense of rotation (clockwise or anticlockwise positive). A student who applies the sagging rule to ΣM has no rule for adding the moments of the loads, and the worked example then switches to clockwise/anticlockwise without warning.
- ch 1 [low] Worked example 1, step 1: 'Both ends rest on horizontal supports, so each gives one vertical reaction' describes a two-roller beam. A simply supported beam normally has a pin at one end and a roller at the other, so one end also supplies a horizontal reaction H. The result is unaffected here because no horizontal load acts, but the FBD as described is not the standard one and teaches the wrong model.
- ch 2 [high] Exam traps, third bullet (frame formula used on a truss): The stated size of the error is wrong. Using 3m + r − 3j instead of m + r − 2j makes Ds too large by (3m + r − 3j) − (m + r − 2j) = 2m − j, not by j. For the quiz truss with m = 9, j = 6 the slip is 12, not 6.
- ch 2 [high] Worked example 1, step 6: The reason given for Dk having no sway term is wrong. A roller restrains vertical translation only; it does not stop horizontal sway. What stops sway here is that A is fixed against horizontal movement and members AB and BC are axially rigid, so B and C cannot displace horizontally.
- ch 2 [low] Lead: "When the supports supply more than three reaction components, equilibrium alone cannot find them" is not true once internal hinges exist; the chapter's own Q6 has r = 4 and Ds = 0. A student can read the lead as "r > 3 always means indeterminate".
- ch 2 [low] Section 2, definition of h in Ds = 3m + r − 3j − h: "h is the number of internal hinges, that is, moment releases" hides a case: at one joint where k members meet with a single hinge, the bending moment is released for k − 1 members, so the count is k − 1, not 1.
- ch 2 [low] Section 3 (last paragraph) and Beyond: "Dk is the order of the global stiffness matrix" is only true after the support restraints are imposed. The assembled global stiffness matrix, before boundary conditions, has order equal to the total number of joint degrees of freedom, restrained ones included.
- ch 2 [low] Figure notes: The notes read 'D_s = 0' and 'D_s > 0'. The underscore form is Markdown/LaTeX-style and does not match the D<sub>s</sub> used everywhere else in the chapter.
- ch 2 [low] Section 1, roller/link bullet: "1 component, along the direction it can push" suggests a one-way reaction. The reaction line is fixed, but the sense is unknown and may be either way along that line.
- ch 3 [low] Worked example 1 and Quiz Q7: The problem says the top member is 'a rigid beam', but the solution treats it as only axially rigid: step 5 lets the two top joints rotate independently (θB and θC). Studied carefully, a beam that is rigid in bending cannot let its two ends rotate by different amounts; it would force θB = θC and give Dk = 2, not 3. A student can reasonably read 'rigid' either way and lose marks.
- ch 3 [low] Section 3, paragraph 'Keep static indeterminacy separate': 'Kinematic indeterminacy counts unknown joint displacements beyond compatibility' is loose and can mislead: kinematic indeterminacy is simply the number of independent unknown joint displacements (the free DOF) once support restraints and rigid-link constraints are applied. It is not a surplus over compatibility equations in the way static indeterminacy is a surplus over equilibrium equations.
- ch 4 [low] Section 1, definition of M(x): The definition says M is the sum of the moments of the transverse forces about the cut, but any applied couple acting to the left of the cut also contributes and is not mentioned.
- ch 4 [low] Section 1, last line: 'A point load causes a kink in the BMD but no jump' is easy to misread, because the point load does cause a jump, in the SFD. The sentence does not say where the jump is.
- ch 4 [low] Section 3, triangular load bullet: The symbol w is reused but not redefined; earlier w meant a uniform intensity in kN/m, while here it must mean the peak intensity at the wide end of the triangular load.
- ch 4 [low] Exam traps, second bullet: It says BM is zero at a free end 'even when shear is not zero'. At a free end of a determinate beam carrying no tip load or tip moment, the shear is zero as well, so the clause contradicts the Section 3 statement 'at the free end V = 0 and M = 0'.
- ch 4 [low] Exam traps, last bullet: 'It is at a section where V = 0 or at a point load' suggests any point load gives the maximum BM, which is not true; only a point load where V changes sign does.
- ch 5 [high] Quiz Q2 answer: The answer says the assumed tension force 'pulls the joint away from the member'. That reverses the picture and contradicts Section 2 ('arrow away from the joint'). Tension means the member pulls the joint toward itself; the arrow on the joint free body diagram points away from the joint.
- ch 5 [high] Beyond: 'Wind and earthquake checks need influence lines' is wrong. Influence lines are for moving loads such as bridge traffic or a crane trolley; wind and earthquake effects come from lateral load analysis, not influence lines.
- ch 5 [low] Section 1: The check m + r = 2j is presented as if it were enough. It is only a necessary count; a truss can satisfy it and still be unstable if the members are badly arranged (for example a rectangular panel without a diagonal).
- ch 6 [high] Section 2, bullet 'Small deflections': The sentence lumps a cable with a large-deflection frame and says doubling the load gives more than double the deflection. For a cable this is the wrong direction. Sagging raises the cable's geometric stiffness (tension times sag), so the sag grows slower than the load, not faster. Only a softening case such as a member under compression (P-Δ) gives more than proportional deflection.
- ch 6 [high] Quiz Q3 answer: The model answer repeats the wrong direction, saying a cable under two loads gives 'more than double the deflection'. A student who copies this answer states an incorrect physical result and would lose marks for it.
- ch 6 [low] Section 2, third condition: The second and third conditions overlap: 'Small deflections' and 'Unchanged geometry of the equilibrium equations' are the same requirement, yet the chapter says three separate conditions must be met. The third bullet also mixes two different things: its heading talks about the geometry of the equilibrium equations, while its text describes a change of bending stiffness from axial force.
- ch 6 [low] Section 2, list of conditions: One common failure is left out: the supports and connections must stay the same in every load case. If a support lifts off, a gap closes, or a member goes into tension only, the structure itself changes and the responses cannot be added.
