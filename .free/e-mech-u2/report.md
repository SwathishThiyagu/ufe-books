# e-mech-u2: free-model run

- Book: `books/common/e-mech/e-mech-u2.html`
- Status: ok
- Model calls so far: 33 (126,930 tokens in, 264,074 out), 7.1 minutes

## Checker

```
e-mech-u2.html: 9 chapters, 18304 words, 10 figures, 172 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [low] Figure, node a: The note gives the coordinates without a unit: 'F = 50 N, A(0,0.4)', while node b writes 'B(1.5,0.4) m'. A student may read 0.4 as a bare number.
- ch 1 [low] Section 1, formula and proof: The formula is printed as M<sub>O</sub>, but the proof and the worked example switch to plain 'MO', 'M′O', 'MP', 'MQ'. The subscript is lost in the text, so a reader sees two different symbols for the same quantity.
- ch 1 [low] Section 2, bullet 4: M = F d is written as if it were the full moment, but it gives only the magnitude. The direction (clockwise or anticlockwise) has to be fixed separately, which the worked example does but the rule does not say.
- ch 1 [low] Worked example, part (a): The example never says which way the +x axis points and which rotation counts as positive, yet the sign −20 k is then read as clockwise. A careful reader must assume x to the right and z out of the page.
- ch 2 [high] Section 2, after the component formula for MO: The sentence says the expansion is 'the determinant of the three vectors written out, with the middle row negated'. The middle row of the determinant is r; negating it would flip the sign of all three components, which is wrong. Only the j term is negated, because the cofactor signs alternate +, −, +.
- ch 2 [low] Section 3, first sentence after the axis is defined: 'The moment of F about AB is the component of MO along û' does not say that MO must be taken about a point lying on the axis; as written a student may use a moment taken about some other point.
- ch 2 [low] Beyond: The Jacobian of a robot with n joints is 6×n, not always 6×6. A 6×6 Jacobian holds only for a six-joint arm.
- ch 3 [high] Exam traps, fifth bullet (units): The direction of the error is stated backwards. If coordinates are entered in mm while forces are in N, the computed moment comes out in N·mm, whose numerical value is 1000 times larger than the N·m value, not smaller.
- ch 3 [low] Lead paragraph: The alternative name given is not the one students will meet in most textbooks and exam papers.
- ch 4 [low] Section 2, paragraph on interchangeability: It says two couples are interchangeable if they have 'the same plane'; a couple in a parallel plane produces the same effect on the same rigid body, so the wording is narrower than the standard statement.
- ch 4 [low] Beyond section: In screw theory a 'twist' is a motion screw (a rotation plus a translation), not a force quantity. Writing that a wrench is 'a push along one line plus a twist about it' mixes the two, and a reader may take 'twist' to mean a turning motion rather than the couple that belongs to the wrench.
- ch 4 [low] Worked example 1, step 5: The cross product is written as '(0, 0, −2×0 − 0.6×40)' without showing where the terms come from, so a student cannot see which component formula was used.
- ch 5 [low] Section 2, concurrent systems sentence: It says concurrent systems pass "because all lines meet at O, giving M_O = 0". That is true only when O is chosen at the point of concurrence. If O is chosen anywhere else, M_O is not zero (it equals r × R, the moment of the resultant about O), and a student may think the rule fails.
- ch 5 [low] Worked example 1, step 9: "matching step 6" is ambiguous: the visible labels are step 8 and step 9, while 6 is only the internal numbering inside the example. A reader checking back can land on the wrong line.
- ch 6 [high] Section 2 (table row and following text), Exam trap 5, Quiz Q5: The chapter says a short link can only pull, in tension. A short link (a weightless two-force member) can carry tension or compression; only flexible members such as cables, ropes and strings are tension-only. As written, a student will refuse to show a link in compression, which is a standard case in truss and frame problems.
- ch 6 [high] Section 2, sentence after the table: 'If your equation gives a negative tension, the cable would go slack and cannot push; the assumed direction was wrong for a cable.' mixes two different things: a negative value with the arrow drawn as a pull means the cable goes slack, not that the arrow should be reversed. It also contradicts Section 3, which says the tension must come out positive when the pull direction is correct.
- ch 6 [high] Beyond section: The joint description is backwards. A revolute joint gives no moment about its own axis (it is free to rotate there); it carries forces in three directions and moments about the two axes perpendicular to its axis. A prismatic joint gives no force along its slide; it carries two force components perpendicular to the slide and moments about all three axes.
- ch 6 [low] Section 2 table (slider/collar row) and the figure caption: Many textbooks give a smooth collar on a smooth rod a single force normal to the rod, and give the extra reaction moment only to a slider or block that is prevented from rotating. The chapter makes the moment universal and then the figure caption says the fixed support is the only support with a reaction moment, which contradicts the table.
- ch 7 [high] Section 3, determinate/indeterminate examples (final sentence): The chapter says that after adding a roller to a cantilever (a propped cantilever, 4 unknowns against 3 equations) the roller reaction 'may be found by taking moments about the wall'. This is false. The wall's reaction couple M_A still appears in a moment equation taken about a point on the wall, because a couple has the same moment about every point. So that equation contains both M_A and the roller reaction and cannot give the roller reaction. This contradicts the chapter's own claim that a first-degree indeterminate problem needs compatibility of deformation.
- ch 7 [low] Worked example 1, step 6 (check): Step 3 fixes anticlockwise as positive, but the check equation is written with the opposite signs. With anticlockwise positive, the moment of Ay about B is clockwise (−Ay × 6) and the moment of the 433.0 N load about B is anticlockwise (+433.0 × 4), so the correct sum is −Ay × 6 + 433.0 × 4. The printed form Ay × 6 − 433.0 × 4 is the negative of this. It still equals zero, so the numbers pass, but a student copying the convention sees an inconsistent equation.
- ch 7 [low] Figure, node e, against Section 3 text: Section 3 says the last step is 'Finish with an equation you have not used', but the figure's fifth step is 'Check determinacy — unknowns against equations'. The text says the order of work is fixed 'as the figure shows', so the two disagree on what the fifth step is. Counting unknowns is also better done before writing algebra, as Section 2 itself advises.
- ch 7 [low] Section 1, second paragraph (and Quiz Q3 restatement): 'Changing the reference point from O to P adds the term r × ΣF' uses a symbol r that is never defined, in a chapter that defines every other symbol (ΣF, ΣM_O, Fx, Fy, r in Section 3). A student cannot tell which way r points, and the sign of the added moment term depends on that.
- ch 8 [high] Section 1, paragraph after the T/C definition: The sentence 'The force arrow on the member points away from the joint in tension and toward the joint in compression' is misleading and self-contradictory. The force is applied at the joint itself, so 'away from/toward the joint' cannot be drawn. The standard result is about the member: in tension the pin pulls the member outward (arrow on the member points away from the middle of the member); in compression the pin pushes it inward (arrow points toward the middle). As written, a student can reverse the tension and compression arrows.
- ch 8 [low] Figure after Section 3, together with Worked example 1: The symbol P is used twice: as the applied horizontal force at B in the worked example, and as the name of the concurrency point in the figure. The figure is described as showing the rod example, so the students must follow one letter with two meanings.
- ch 8 [low] Worked example 1, steps 5 and 6: 'tan−1' is written with a plain minus sign, so it reads as 'tan minus one' rather than the inverse tangent.
- ch 9 [high] Section 1, paragraph on constraint reactions; repeated in Quiz Q4: The reason given for internal forces doing no work is wrong. It says the two neighbouring particles of a rigid member 'move by the same amount'. In a rotating rigid body (exactly the case in the worked example, where the rod turns about A) the two particles have different displacements, so the two works do not cancel because the displacements are equal. Students will carry a false rule into rotating-linkage problems.
- ch 9 [low] Exam traps, third bullet: The trap is labelled 'Mixing units', but the real mistake is mixing variables: writing one term with δθ and another with a linear δx. Angles in radians and lengths in metres do not clash by themselves, since each product is in joules.
