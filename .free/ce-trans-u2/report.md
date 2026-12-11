# ce-trans-u2: free-model run

- Book: `books/civil/ce-trans/ce-trans-u2.html`
- Status: ok
- Model calls so far: 25 (88,807 tokens in, 274,595 out), 6.8 minutes

## Checker

```
ce-trans-u2.html: 8 chapters, 14808 words, 9 figures, 153 KB
OK
```

## For the reviewer

- chapter 1: the figure cannot be drawn: tree is too wide (6 leaves); use fewer leaves or shorter labels
- chapter 1: the figure could not be drawn; a plain box diagram stands in for it

## Reviewer notes (after any revision)

- ch 1 [low] Section 1, third paragraph: Shoulder width is listed among the dimensions that grow with design speed. Shoulder width is fixed by traffic volume, number of lanes and road class; it is not a direct function of design speed, so a student may carry away a wrong control link.
- ch 1 [low] Section 2, terrain paragraph: Mountainous terrain is given as 'cross slope above 25%' and steep terrain is described only loosely. The standard classes do not overlap: mountainous is roughly 25% to 60% cross slope, and steep is above 60%. A student cannot tell where one class ends and the other begins.
- ch 1 [low] Worked example 1, step 6: 'Gradient set by terrain and vehicle power' is not correct as a design control. In geometric design the ruling gradient is fixed by terrain and design speed (with vehicle performance a background check), not by 'vehicle power' as a named control.
- ch 1 [low] Section 1, first paragraph: The phrase 'when the road is new' is not part of the standard definition of design speed and suggests that pavement age or condition is part of the concept. Design speed assumes favourable conditions in which the geometric features govern.
- ch 2 [low] Section 1, first paragraph of widths: The right-of-way figure of 12–15 m is quoted for a two-lane rural highway in plain terrain. Standard IRC land widths are much larger for a two-lane national highway in plain terrain (about 30 m); 12–15 m is the land width of minor district and other district roads. A student who quotes 12–15 m for an NH in an exam will lose marks.
- ch 2 [low] Quiz Q7: The premise contradicts itself. If the retaining wall on the valley side is not moved, the extra 2.0 m of shoulder cannot be added on that side without shifting the centre line or narrowing the carriageway — yet the answer assumes the drain edge moves 2.0 m outward. A student cannot tell which case is being asked.
- ch 2 [low] Section 3, last paragraph (order of parts): The order 'crown, carriageway, shoulder, kerb, footpath or drain' mixes the rural and urban sections. In an urban section there is no shoulder: the kerb sits directly at the carriageway edge and the footpath or covered drain lies behind it. In a rural section the shoulder usually runs straight into the open side drain with no kerb at all.
- ch 3 [low] Quiz Q4: The extra distance does not match the two rounded values shown: 30.76 − 21.87 = 8.89 m, not 8.88 m.
- ch 3 [low] Section 2, paragraph on texture: "let binder drain away" is misleading. Binder drain-down is a mix/construction problem, not a consequence of an open in-service texture; as written, a student may think the surface loses its binder because the texture is deep.
- ch 4 [low] Exam traps, bullet 2 (units): The claim that a speed given in m/s makes the answer wrong by a factor of 3.6 is only true for the lag term. In the braking term V²/254(f ± n/100), a speed in m/s makes that term wrong by 3.6² = 12.96 times, so the final SSD is not off by a simple 3.6.
- ch 4 [low] Section 3, bullet list after the OSD formula: Two problems in one sentence. 't is the reaction time of seconds before pull-out' is garbled English. Also d2 as defined ('the distance it covers in the opposite lane from pull-out to return') does not match the formula d2 = 0.278 V_b T + 2s, which contains the two clearances 2s on top of the travel distance.
- ch 4 [low] Section 3, definition of s: 's is the clear gap kept between the two vehicles at the start and at the end' is ambiguous. At the end of the manoeuvre the relevant gap is between the overtaking vehicle and the opposing vehicle, not between the overtaking and overtaken vehicles.
- ch 4 [low] Section 1, eye height and object height: The object list mixes a 0.15 m object with 'a stopped truck'. A truck is far taller than 0.15 m, so the sentence contradicts the design object height just stated and can confuse the reader about what object the 0.15 m refers to.
- ch 4 [low] Figure, braking node note: The note 'V²/(254f)' shows only the level-road case, while the formula in the text carries the gradient term. A student revising from the figure alone will use the wrong denominator on a grade.
- ch 4 [low] Section 2 table, 80 km/h row: Braking is shown as 71.99 m while the other rows use one decimal (18.0, 40.5). Mixed precision in a design table looks like a typo.
- ch 4 [low] Quiz Q7 answer: 'Stopping happens within the driver's own lane, where no opposing vehicle exists' is not true on a two-lane undivided road — opposing vehicles do exist, they simply do not enter the stopping calculation.
- ch 5 [low] Figure caption and plot axes (Section 3 figure): The caption says the required e reaches zero near 336 m, but the radius axis stops at 330 m, so a reader cannot see that point. The plotted curve also rises to about 18.6% at 150 m, far above the 7% IRC maximum, with no limit line, which invites the wrong reading that e above 7% may be built.
- ch 5 [low] Section 2, superelevation limits: Only the 7% (plain and rolling) and 10% (exceptional hilly) limits are given. Many syllabi also state the 4% limit for urban or built-up roads, and a student writing only 7% and 10% can lose marks.
- ch 5 [low] Section 2 and Section 3: The rule for the case when the computed e is zero or negative appears only inside the answer to Q4. A reader of the main text is left not knowing what cross-fall is actually built when friction alone can carry the curve.
- ch 6 [low] Section 1: 'The rear wheels cannot turn' suggests the rear wheels go straight; they do turn, they just cannot steer. A student may picture the rear axle leaving the curve.
- ch 6 [low] Section 1: 'The rear inner wheel therefore tracks inside the front outer wheel' compares the rear inner wheel with the front outer wheel, which is too weak a statement; the off-tracking that matters is the rear inner wheel tracking inside the front inner wheel, which is what makes the swept band wider than the vehicle.
- ch 6 [low] Quiz Q3 answer: 'the mechanical term dominates' is not generally true. For a bus on a 300 m curve (l = 7 m, n = 2) the mechanical term is about 0.16 m while the psychological term is about 0.49 m, so the psychological term is still larger. The intended point is that the difference between bus and car sits in the mechanical term.
- ch 6 [low] Figure spec: Two nodes stand for the same quantity: 'we' is labelled 'Extra widening' and 'tot' is labelled 'Total We'. A reader sees a split from one total into two parts and then a merge into a second total.
- ch 6 [low] Section 3 and Worked example 1, step 7: The 0.6 m minimum for two-lane roads is stated as 'common' but no source value is given, and step 7 leans on it ('above the common 0.6 m minimum'). If the current IRC table for the project differs, both sentences mislead.
- ch 7 [low] Section 2: The lemniscate is called an 'S-shaped curve'. A lemniscate is a figure-of-eight curve, and only one loop is used as a transition. Calling it S-shaped can make a student picture a reverse curve, which is a different thing.
- ch 7 [low] Section 2: 'R × L = constant' is loose: at the start of the spiral L = 0 and R is infinite, so the product is not obviously a constant. The constant is the square of the spiral parameter A, which is introduced only in the 'Beyond' paragraph.
- ch 7 [low] Section 3: In L = e B N the symbol e is not pinned down: if a student puts e = 7 (percent) instead of 0.07 the length comes out 100 times too large. B is also wider than the plain carriageway when extra widening is present.
- ch 7 [low] Section 3: The chapter gives only the range 0.5 to 0.8 m/s³ for C and omits the IRC speed-dependent value, which is the standard way C is actually fixed on a design sheet.
- ch 7 [low] Worked example 1: The question asks for two decimal places, but the final answer line repeats the unrounded 45.8667 m, so the rounding instruction looks ignored.
- ch 7 [low] Exam traps: The phrase 'gives a length smaller by 3.6³ = 46.656 times' reads badly; a length cannot be 'smaller by 46.656 times'.
- ch 7 [low] Quiz Q2: The answer says a sudden rise 'would twist the vehicle and driver', which is vague; the physical effect is a sudden roll of the body and a lateral jerk on the passengers.
- ch 8 [low] Section 2, second summit formula: It is printed as L = 2S − 4.4 / N with no brackets, while the valley version on the same page is bracketed. A student can read it as (2S − 4.4)/N and get a wrong length.
- ch 8 [low] Section 2, note on overtaking sight distance: The text tells students to 'use the constant for that case instead of 4.4' but never gives the constant, so they cannot apply the note.
- ch 8 [low] Section 3, valley curve formulas: For the summit curve the chapter explains the check between the two equations in detail, but for the valley headlight equations it gives both without saying which to use first or how to verify S < L. A student will plug into either one.
- ch 8 [low] Section 3, comfort length: Only one comfort formula and one value (a = 0.6 m/s²) are given as if universal. Some syllabi define the comfort criterion through the rate of change of centrifugal acceleration, and the allowable acceleration value quoted in texts ranges from about 0.3 to 0.6 m/s²; the resulting lengths differ by a factor of two or more.
- ch 8 [low] Section 3, coordination of alignment: 'Put a vertical curve inside the horizontal curve where possible, not at its sharpest point' is unclear; a student cannot tell what 'inside' or 'sharpest point' means in practice.
- ch 8 [low] Exam traps, fifth bullet: 'applying it without reducing the ruling gradient first' is garbled; it does not say what the student is supposed to reduce or in what order.
