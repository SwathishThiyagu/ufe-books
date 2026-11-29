# me-som-u3: free-model run

- Book: `books/mech/me-som/me-som-u3.html`
- Status: ok
- Model calls so far: 19 (68,928 tokens in, 166,776 out), 4.7 minutes

## Checker

```
me-som-u3.html: 5 chapters, 11007 words, 6 figures, 112 KB
OK
```

## For the reviewer

- chapter 1: the figure cannot be drawn: a row of the block diagram has more than 5 boxes; use fewer nodes or set "layers"

## Reviewer notes (after any revision)

- ch 1 [high] Section 3, problem-reading checklist, fourth bullet: The bullet says to replace each UDL or UVL by its total load at its centroid with no limit. That replacement is valid only when finding reactions. A student who reuses it while drawing shear force and bending moment diagrams gets wrong SFD and BMD inside the loaded length, because the actual distributed load must stay on the beam for internal forces.
- ch 1 [low] Section 1, simple support sentence: 'A simple support is the textbook name for any support giving one reaction normal to the beam axis' is one usage, but several Indian texts use 'simple support' for a hinge or pin, which gives two reactions. A student meeting the other usage in class notes will be confused.
- ch 1 [low] Section 2, opening sentence: 'Learn the total and the line of action of each, because a diagram needs only those two numbers' does not apply to the applied moment, which has no total force and no line of action, only a magnitude and a sense.
- ch 1 [low] Quiz Q3: The question asks why a beam with a fixed end is harder to solve than one with a roller, but a beam with a fixed end and nothing else is a cantilever, which is determinate and easy. The real difficulty is a fixed end plus a roller. As worded, the question contradicts the answer.
- ch 1 [low] Exam traps, second bullet: 'A UDL is not a single load at one end' is misleading wording. The point is that a UDL is not one concentrated force at one point, not that it is not placed at an end.
- ch 2 [low] Lead: The free body diagram is defined as "one beam cut free from its supports". A standard textbook definition isolates any body or member, not only a beam, and this narrow wording can confuse when the same idea is applied to a truss joint, a frame or a shaft later.
- ch 2 [low] Section 1, last bullet of the paragraph: "Some syllabi write FBD for free body diagram" repeats what the Lead already stated and adds nothing; it reads as filler.
- ch 2 [low] Section 2, last sentence: The sentence "If the unknowns exceed the available equilibrium equations, the beam is statically indeterminate; that belongs to see Unit 5, Deflection of Beams and Energy Methods" is grammatically broken and a student cannot tell what belongs to Unit 5.
- ch 2 [low] Section 2 and Quiz Q6: The cross-references "(see 3.1)" and "see Unit 5" are plain text, so a reader on a phone cannot jump to those chapters even though the book supports linked cross-references.
- ch 2 [low] Worked example 1, step 6: Step 3 fixed anticlockwise as positive, but step 6 writes RA × 8 - 30 × 5 - 80 × 4 = 0, which is the clockwise-positive form. The check still gives zero, yet the sign flip between step 3 and step 6 can make a student think a sign error has occurred.
- ch 2 [low] Section 3, triangular load sentence: "A triangular load has total area of its load diagram and acts at the centroid of that triangle" gives no position for that centroid, so a student has nothing to substitute in a moment equation.
- ch 2 [low] Exam trap 4: "Forgetting that a downward load gives a negative moment about A" is true only for loads to the right of A when anticlockwise is positive; a downward load to the left of A would give a positive moment. Stated this broadly, it can be misapplied.
- ch 3 [high] Section 1, sign convention (repeated in Quiz Q1 answer): The sentence 'V is positive when the left part is pushed up, that is, when the sum of upward forces to the left of the section is positive' contradicts itself and contradicts the chapter's own definition two lines earlier ('V is the net vertical force the left part passes on to the right part'). If the forces to the left of the cut have a net upward resultant, equilibrium of the left part requires the right part to push the left part DOWN by that amount, and the left part pushes the right part up. For the chapter's own cantilever tip-load case V = +P means the right part is pushed up, so the left part is pushed down. A student applying the 'left part pushed up' mnemonic would label +P/2 in the left half of a simply supported beam as negative, and Quiz Q1 teaches the same reversed mnemonic.
- ch 3 [low] Section 1, procedure list: 'M is straight or parabolic and never jumps' is stated as a general rule, but the bending moment diagram does jump by the amount of the couple at a section where a concentrated moment (applied couple) acts. The chapter never says its diagrams are limited to point loads and UDLs without applied couples.
- ch 4 [low] Section 2, paragraph on zero moment: The sentence "M = 0 only at a free end or a simple end support with no applied moment" is too broad. It is true as a boundary condition, but read literally it says the moment can never be zero anywhere else, and a student may then be confused when the BMD crosses the axis between supports in other problems.
- ch 4 [low] Section 1, equilibrium formula: "ΣM_A = 0" uses support A, but A is never defined; the text only says "both reactions" and earlier tells the reader to put the origin at the left free end.
- ch 4 [low] Section 3 and worked example: The chapter uses only point loads, and states unqualified that "Between point loads V is constant". A uniformly distributed load on the overhang (the usual balcony slab case, and a common exam question) is never shown, so a student may apply the constant-shear rule to a UDL and get a wrong straight-line shear diagram.
- ch 4 [low] Section 3, first line, and figure spec: The text says that at a free end with a point load "V has the value of that load just inside the beam", but the plot starts at -30 kN exactly at x = 0. The two statements look contradictory unless the reader knows V is zero at the free end itself and jumps at the load point.
- ch 4 [low] Worked example 1, step 3: The signs +60 and -120 appear with no reason given. A student can follow the arithmetic but not repeat the sign decision on a new problem.
- ch 4 [low] Beyond: "see Unit 5" is plain text, so the reader cannot jump to that chapter on a phone; other chapters are meant to be linked.
- ch 5 [high] Section 2, bullet 3: Says V = 0 means M has a local maximum or minimum. V = 0 only gives a stationary point; it is an extremum only if V changes sign there. If V touches zero without crossing, M has an inflection, not an extremum.
- ch 5 [high] Quiz Q4: Answer says 'V = 0 at the load'. At a central point load on a simply supported beam, V jumps from +P/2 to −P/2; it is not zero. The maximum is where V changes sign.
- ch 5 [low] Quiz Q2: Answer is correct only for a smooth maximum. At a point load, M has a cusp and dM/dx is not zero; the maximum is where V changes sign.
- ch 5 [low] Figure: Note 'V = 0 gives M max' is incomplete; V = 0 alone does not guarantee a maximum. The sign change of V is needed.
- ch 5 [low] Beyond: 'These relations become the influence-line method' is imprecise; influence lines use these relations but are a separate method.
- ch 5 [low] Exam traps, second bullet: 'only when the slope changes there' is ambiguous; the condition is that V changes sign there.
- ch 5 [low] Section 1, after the formula block: 'The load diagram gives the slope of the shear diagram' omits the minus sign; the slope is −w.
