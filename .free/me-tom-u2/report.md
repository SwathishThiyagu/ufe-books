# me-tom-u2: free-model run

- Book: `books/mech/me-tom/me-tom-u2.html`
- Status: ok
- Model calls so far: 19 (67,682 tokens in, 233,820 out), 5.0 minutes

## Checker

```
me-tom-u2.html: 7 chapters, 13280 words, 8 figures, 137 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [high] Section 1 (Δr = r(final) − r(start)) versus Exam traps, bullet 3, and Worked example 1, step 5: The chapter gives two opposite sign conventions for the same displacement. Section 1 and Section 3 define displacement as final minus start, so the slider's displacement is 220.26 − 250.0 = −29.74 mm along +x. Exam trap 3 instead defines it as x_B(start) − x_B(now) = +29.74 mm, and step 5 uses that form (250.0 − 220.26). A student who follows the trap in the exam and the worked example in the notes writes opposite signs for the same motion.
- ch 2 [low] Worked example 1, step 1: The problem never states the sense of rotation of the crank, but the solution silently assumes counter-clockwise (v_A = (−0.8660, 0.5000)). With clockwise rotation v_A is (0.8660, −0.5000) and the slider moves to the right, so a student can legitimately get the opposite direction and think the answer is wrong.
- ch 2 [low] Section 2 bullet 1 and Exam trap 5: Both say the velocity image has 'different angles' from the link ('do not compare angles directly', 'angles and orientations are not the same'). The image triangle abc is similar to ABC, so the angles between image lines are exactly equal to the angles between the corresponding links; only the orientation is turned through 90°. This contradicts the sentence two paragraphs earlier in the same section.
- ch 2 [low] Section 3, four-bar paragraph: The construction stops at 'The intersection of the two relative-velocity lines gives c', but v_D is not known as a vector at that point — you only know its direction (perpendicular to the fixed pivot–D line). Its magnitude comes from the coupler-rocker joint velocity, which needs the first polygon step.
- ch 2 [low] Quiz Q8: The answer uses raw millimetre polygon lengths (Oa = 25 mm, ab = 10 mm) inside a formula, which appears to break the chapter's own rule that polygon lengths must be multiplied by the velocity scale before use. The number 0.5 is correct only because the scale cancels in the ratio, and the answer does not say so.
- ch 3 [high] Section 3, velocity and angular velocity ratio (formula box and the direction rule): ri is defined as 'distance from Iij to the pivot of link i', and the sense rule speaks of 'pivots'. This is only correct for links joined to the frame (link 2 at O2, link 4 at O4). For any other link, say the coupler 3, the velocity of the point Iij as a point of link 3 is ω3 × (distance from I13 to Iij), not ω3 × (distance from A or B). Written as it stands, a student using I13 for links 2 and 3 would measure to the pin A and get a wrong answer.
- ch 3 [low] Section 2, slider-crank paragraph: 'Draw that line through the slider and use Kennedy as usual' does not tell the student which line to draw to finish the construction; a line through the slider alone gives no intersection with anything.
- ch 3 [low] Quiz Q3 answer: 'equal velocity on the two links occurs along a line perpendicular to the slide' is misleading: the velocity of every point of the slider is parallel to the slide. The perpendicular line is the direction in which the centre lies at infinity, not the direction of the equal velocities.
- ch 3 [low] Section 3, power equality sentence: Two problems in one sentence. T (torque) is never defined, and Ti ωi = Tj ωj is written for arbitrary links i and j. It is not true for the coupler; it holds for the input and output links of a single-DOF mechanism (T2 ω2 = −T4 ω4 for a four-bar), and the justification is power balance of the whole mechanism, not of the shared centre.
- ch 3 [low] Section 3, cross-reference: 'see Unit 1, Transmission angle and mechanical advantage' is plain text; the book links other chapters with an anchor.
- ch 4 [low] figure, node b: The note on the 'Normal parts' node reads 'ω²r, 20²×0.05', which equals 20 m/s². In the worked example that value is the crank acceleration a_A, while the normal part of the relative acceleration (the quantity that step adds to the polygon) is ω_AB²·AB = 2.56²×0.20 = 1.31 m/s². A student may take 20 m/s² to be the relative normal component.
- ch 4 [low] worked example, step 3: The result ω_AB = -0.5000 ÷ 0.19526 appears without the intermediate line. The 0.5000 is the y-component of v_A and 0.19526 is the x-projection of AB, but neither is stated, so the division looks arbitrary.
- ch 4 [low] quiz Q5: The answer opens with 'No' and then says a point that also slides on the link can still have Coriolis acceleration, which is perpendicular to the link. Left as written, a student can read the answer as contradicting itself.
- ch 4 [low] quiz Q6: 'give a maximum magnitude' is too broad. The slider acceleration magnitude is greatest at the inner dead centre, ω²r(1 + r/l); at the outer dead centre it is only a smaller local maximum, ω²r(1 − r/l).
- ch 5 [low] Section 1, where-line of the first formula: The definition line reads 'eiθ = cosθ + i sinθ' with no superscript, while the formula above writes e<sup>iθ</sup>. A student skimming can read 'eiθ' as e·i·θ or e times i times θ.
- ch 5 [low] Section 2, where-line of the closed-form formula: 'The signs follow from the chosen assembly' is misleading. The minus sign in ω₃ and the sign of ω₄ come from the derivation and the anticlockwise-positive convention; the assembly mode only changes the numerical values of θ₃ and θ₄ that go into the formula.
- ch 6 [low] Section 3, first line ("Three-position synthesis removes the free choice"): The sentence is too strong and contradicts the same section, which later tells the student to choose the second moving point Q and, if the checks fail, to move Q and repeat. What three positions remove is only the freedom of the pivot once the moving point is fixed; the moving points on the coupler are still free choices.
- ch 6 [low] Section 2, first line ("Two-position synthesis has one free choice per dyad"): A student can read this as saying there is only one free choice in the whole two-position problem, while the paragraph then also asks for free choices of the moving points A and B on the coupler. The single free choice is the pivot position, and only after the moving point is fixed.
- ch 7 [high] Section 2, second paragraph (after the naming of O2, O4, A, B, C): The sentence 'The curve is fixed to the coupler and moves with it; in the fixed frame it is the path of C' is contradictory and teaches a wrong idea. A coupler curve is traced in the frame of the fixed link and is a fixed curve in that frame; it is not carried along by the coupler. In the frame of the coupler itself, point C does not move at all, so there is no curve in that frame.
- ch 7 [low] Worked example 1, step 2: 'Position alone would be path generation; orientation alone would be function generation' is loose. Function generation is a prescribed relation between the input angle and the output link angle, not simply a free-standing orientation of the coupler.
- ch 7 [low] Section 1, last paragraph, and Exam trap 2: 'A four-bar can meet up to five precision positions' is stated as if it holds for all three tasks. The five-condition limit is the Burmester result for motion (rigid-body) guidance and for function generation; stating it without saying which task it belongs to will mislead a student answering a path-generation question.
