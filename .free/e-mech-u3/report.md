# e-mech-u3: free-model run

- Book: `books/common/e-mech/e-mech-u3.html`
- Status: ok
- Model calls so far: 31 (129,560 tokens in, 268,857 out), 8.1 minutes

## Checker

```
e-mech-u3.html: 9 chapters, 17535 words, 10 figures, 171 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [high] Section 1, the m = 2j − 3 formula note: The comparison sign is missing: the text reads "If m  2j − 3 it has redundant members." As printed the sentence has no meaning, and the opposite case (too few members) is never stated, so a student cannot tell what a deficient truss is.
- ch 1 [low] Section 1, last paragraph: "Some syllabi call the top line the chord and the rest web members" suggests only the top line is a chord. Standard usage calls both the top and bottom longitudinal lines chords; the rest are web members (diagonals and verticals).
- ch 1 [low] Section 3, first paragraph: "Two different directions cannot balance a nonzero force unless each force is zero" is loosely worded: two forces in different (non-collinear) directions cannot sum to zero unless both are zero.
- ch 2 [high] Section 3 (third paragraph, 'The hard limit is three cut members'): The sentence lumps 'sections through more than three members where one force is already known from another joint' together with curved sections and says both 'need an extra condition'. That is wrong for the known-force case: if the section cuts four members and one force is already found from a joint (or from another section), only three unknowns remain in three equilibrium equations, so the section is solved with no extra condition. Standard texts use exactly this trick. A student will wrongly abandon a perfectly usable section in the exam.
- ch 2 [low] Exam traps, last bullet: 'Computing the reactions twice with the load counted in the wrong place, so every member force is off by a constant' is sloppy: a wrong reaction does not shift every member force by the same constant, it changes each member force by a different amount (and often the sign too). 'Off by a constant' would also be a strange thing for a student to look for.
- ch 3 [high] Quiz Q6: The answer says the two pin reactions of a member pinned at both ends with a mid-span load 'are found from the equilibrium of the member as a three-force body'. That contradicts the answer's own next clause: each pin reaction has two components, so the member has four reaction unknowns and only three equilibrium equations. The horizontal components are equal and opposite but their size is not fixed by statics; the member as described is statically indeterminate, so the reactions are not obtained from equilibrium alone.
- ch 3 [low] Section 1, formula: F_AB is described as 'the force member AB applies at its pin', but a member has two pins and the forces at them are opposite. The unit vector (r_B − r_A)/|r_B − r_A| points from A to B, so the formula as written gives only the force at pin A; a student can apply it at B and get the sign backwards.
- ch 3 [low] Section 2, second bullet: 'Take moments about a pin where only two unknown forces meet' is ambiguous. Two different ideas are mixed: a pin support where two unknown reaction components act at one point, and the point where the lines of two unknown member forces cross.
- ch 3 [low] Worked example 1, output block: The output shows four bare numbers (5.0, 2.5, -1.5, 0.0) with no names and no units. On a phone this reads as a puzzle, and the 5.0 in particular is not obviously the length EF in metres.
- ch 3 [low] Section 3, three-force-body check: The check is stated only for the case where two of the three force lines meet at a point. The other valid case — all three lines parallel — is missing, so a student facing a member with three parallel forces may think the rule fails.
- ch 4 [high] Figure and Section 2 ("The figure shows this for the worked example"): The plotted friction curve never drops. It rises to 60 N and then stays flat at 60 N, so the figure shows fk = fmax. But the worked example it is said to illustrate has μs = 0.3, μk = 0.25 and N = 200 N, giving fk = 50 N. As drawn, the graph contradicts step 5 of the example and the text's claim that friction 'drops to the lower kinetic value fk = μkN'.
- ch 4 [high] Worked example 1, step 3: The sentence 'Here P max, so the block is not at the point of slipping' has lost its comparison. As printed it is meaningless and a student cannot see why f = P here.
- ch 5 [low] Lead and Section 1: The lead says flatly 'Push too little and it slides down', which is only true when tanθ > μ. A student whose only plane has θ ≤ φ may think a block never stands on an incline without a push.
- ch 5 [low] Quiz Q1: The answer defines the angle of friction as the plane angle at which the block just slides under its own weight. That is the angle of repose. Textbook definitions of the angle of friction are in terms of the reaction: the angle between the normal reaction and the resultant of the normal reaction and limiting friction.
- ch 5 [low] Beyond: 'Search for self-locking inclined plane and friction angle to go further' sends the student away instead of stating the condition that makes the idea useful.
- ch 6 [high] Lead: The lead says 'Push it in a little and the load rises a lot, because the slope is gentle.' This contradicts Section 1, the quiz Q2 answer and the worked example: with a gentle slope the load rises only x tan α, i.e. very little per unit of wedge travel. A gentle slope multiplies force, not displacement. A student reading only the lead gets the mechanism backwards.
- ch 6 [low] Section 3, limit check: Putting α = 0 gives P = W tan φ₁ + W tan φ₂, but this is not 'the push to drag a flat block on a rough floor' — dragging a block on a floor has one contact and needs only W tan φ₂. The α = 0 limit is really a flat plate sliding under a load that is held against horizontal motion, so both faces still rub.
- ch 6 [low] Section 3 and Beyond, cross-references: The chapter refers to '3.5' and '3.9' as plain text while other chapters are supposed to be linked, so a reader on a phone cannot jump to them.
- ch 7 [high] Section 1, final two paragraphs and the sentence 'That is why this is called a three-force body: three points of application, not three forces': The definition is wrong and the counting contradicts itself. Standard textbooks define a three-force body as a body acted on by three forces (three force resultants), not by forces acting at three points. Also, with a person on the ladder the forces act at four separate points, not three: A, B, the ladder midpoint and the person's feet. The section first lists five forces (R_A, N_B, F, W, W₁), then says four, then says three points.
- ch 7 [high] Quiz Q1: The question asks for 'the four forces' but the model answer lists five separate forces: R_A, N_B, F, W and W₁. A student who counts four (grouping the floor reaction) and a student who counts five cannot both match the answer.
- ch 7 [low] Quiz Q7: The answer says five unknowns now exist and lists 'the position of the person' among them. The person's position is given data in the problem, not an unknown. With a rough wall there are four unknowns (R_A, wall friction at A, N_B, F) against three equations, so the problem is statically indeterminate, not merely 'longer'.
- ch 8 [high] Section 2: The sentence 'Each N is inclined at β to the radial direction' is geometrically wrong. A normal to a groove face that is at β to the radial centre plane makes an angle 90° − β with the radial direction, not β. With the stated angle the radial component would be N cos β, not N sin β.
- ch 8 [low] Beyond: The symbol m in T_c = m v² is not defined.
- ch 8 [low] Quiz Q6: The intermediate factor 1/sin 20° − 1 is written as 1.9217; the correct value is about 1.9238. The final value 0.284 is still correct.
- ch 8 [low] Section 3: The screw-jack note 'tan(angle + φ)' leaves angle and φ undefined.
- ch 9 [high] Quiz Q6 answer: The answer is broken: it reads "so φ  α, which forces a small helix angle and lower efficiency", with the inequality sign missing. As printed the sentence states no relation at all, and the key reason (that the jack would overhaul at 40°) is lost. A student copying this answer writes nothing that answers the question.
- ch 9 [low] Section 1, first sentence: "the load W (N) rests on a nut, and a handle turns the screw" mixes two arrangements. In the usual jack the nut is fixed in the frame, the handle turns the screw, and the load rides on the screw head. As written, a reader cannot tell what is fixed and what moves, which matters when drawing the free body diagram.
- ch 9 [low] Figure caption and plot axis: The caption and text give the peak as 40° (degrees), but the plot's x axis is labelled in radians and runs 0 to 1 rad (about 57°). A student looking for 40 on the axis will not find it and may think the figure contradicts the text.
