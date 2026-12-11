# ce-trans-u5: free-model run

- Book: `books/civil/ce-trans/ce-trans-u5.html`
- Status: ok
- Model calls so far: 21 (75,932 tokens in, 177,218 out), 4.3 minutes

## Checker

```
ce-trans-u5.html: 7 chapters, 13195 words, 8 figures, 142 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [low] Section 2, base course bullet: "Older texts may call it the road base or soling" mixes up two different things. Road base is a genuine older synonym for the base course, but in Indian site and PWD usage soling is a separate stone or brick layer placed below the base, usually over weak soil, not another name for the base course. A student may write "soling" as the base in an exam.
- ch 1 [low] Worked example 1, step 6: The displayed multiplication does not match the displayed answer. 3.1416 × 450.8² = 638,438 mm², but the step shows 638,379 mm². The smaller figure comes from using the unrounded radius 450.78 mm, so the shown arithmetic and the shown answer disagree.
- ch 1 [low] Section 2, subgrade bullet: "Total crust thickness" is used without ever being defined, and the term is not plain English for a first-time reader.
- ch 1 [low] Worked example 1, step 8: "in 300 mm of pavement" is loose. 300 mm is a depth measured from the road surface; at that depth the point may lie in the granular layers or even the subgrade, depending on the actual crust thickness. It is not a statement that the pavement is 300 mm thick.
- ch 2 [low] Title and Section 2: The title promises ESAL, but the chapter never expands or defines the term. A student meets 'ESAL' in the exam and in other books but finds only 'standard axle' and 'msa' here, and may not connect them.
- ch 2 [low] Section 3, formula definition: The definition says N is the cumulative number of standard axles '... in msa (divide by 10⁶)'. The formula itself returns a count of standard axles, not a value in msa, so the sentence mixes two units and can confuse a student about whether N is a count or a msa figure.
- ch 2 [low] Section 1, design life bullet: '15 to 20 years for a new highway' fits flexible pavements, but rigid (concrete) pavements are normally designed for a longer life, so a student may carry the 15-20 year figure into a rigid design question.
- ch 3 [low] Section 2: The text says 'At the surface the expression tends to p'. The circular-area formula has (a/z)² in it, so it is undefined at z = 0. A student may plug in z = 0 and get a division by zero, or read 'at the surface' as meaning the formula holds exactly there.
- ch 3 [low] Section 2: A key reason the Boussinesq vertical stress is so widely used is not stated: σz does not depend on Young's modulus or Poisson's ratio of the material. Students then wonder why no E or ν appears in the formula while Section 3 talks about E1 and E2.
- ch 3 [low] Figure: The caption says the elastic curve stays far above the spread curve 'at every depth'. At z = 0 both curves give the same value, p = 560 kPa (the spread area is then the contact area), so the statement is not true at the surface.
- ch 3 [low] Section 2: 'The elastic zone near the surface is narrow, so the load does not spread like a cone' does not tell the student what the spread rule actually gets wrong.
- ch 3 [low] Quiz Q1: The standard Boussinesq assumption set also includes a weightless medium (self-weight neglected). The section text and the model answer both leave this out, so a student writing the textbook list of assumptions would be marked short.
- ch 4 [high] Section 3, reliability sentence: It says reliability 'raises the allowed strain limits'. That is the wrong direction and it contradicts Section 1, which correctly says higher reliability gives a thicker pavement. In IRC:37 the reliability factor makes the permissible strain smaller for the same design traffic (equivalently, more thickness is needed), so the sentence teaches the opposite of the method.
- ch 4 [low] Section 1, second paragraph: 'The chart is entered with the subgrade CBR only' reads as if traffic is not needed, and contradicts the two-input rule stated just above and in the lead.
- ch 4 [low] Lead: 'It is used for every new flexible highway' overstates the scope; other methods exist and some highways use them.
- ch 4 [low] Worked example 1, step 4: The 380 mm granular base is written as one layer. Unbound granular layers cannot be compacted in a single lift of that depth, so the section as printed is not buildable as shown.
- ch 5 [high] Section 2 (radius of relative stiffness): The chapter says a stronger subgrade (higher k) gives a longer l. k sits in the denominator of l = [E h³ ÷ (12(1 − μ²)k)]^0.25, so a stiffer subgrade gives a shorter l, not a longer one. A student who believes this will get the l direction backwards and mis-predict how subgrade quality changes edge stress.
- ch 5 [low] Worked example 1, step 2: The line reads '= √76481.6 − 135'. The square root covers only 76481.6, but without brackets a student can read it as √(76481.6 − 135) and get a different b.
- ch 5 [low] Lead: 'At one point the slab therefore carries two separate stresses' is vague; 'one point' can be read as a location on the slab rather than 'at the same time, at the same place'.
- ch 6 [low] Section 1 formula and Worked example step 1: The arithmetic is not consistent: 0.7 × 6.32 = 4.424, which rounds to 4.42 MPa, but the text writes 4.43 MPa. The correct 4.43 comes only from the unrounded root √40 = 6.3246.
- ch 6 [low] Worked example step 5 (also Section 3 and Quiz Q6): The example states that at 250 mm 'the warping stress remains 1.17 MPa'. Warping stress is not exactly independent of thickness: Bradbury's coefficient depends on slab length divided by the radius of relative stiffness, which grows with h, so the edge warping stress falls slightly (a few per cent) when h goes from 200 mm to 250 mm. Quiz Q6's answer, which says warping stress comes from 'the gradient and the slab geometry', contradicts holding it exactly constant here.
- ch 6 [low] Section 1, definition of k (and Quiz Q1): 'It is the pressure in N/mm² needed to produce unit deflection' defines a pressure, not k. k is a pressure per unit deflection, so its unit is N/mm³. A student can read the sentence as saying k is measured in N/mm².
- ch 7 [high] Figure, Transverse → Construction node: The tree labels a transverse construction joint 'Dowel or tie'. A tie bar is defined earlier in this chapter as holding a longitudinal joint closed and is deformed and bonded at both ends, so it is not used at a transverse joint. This contradicts the table row (Construction: 'Dowel or none') and would teach students the wrong bar for a transverse construction joint.
- ch 7 [low] Section 2 (Dowel bars): 'half its length sits in a capped sleeve' is stated for all dowels. At contraction joints the free half is usually painted or coated with bitumen to break bond; a sleeve or cap is what an expansion joint uses, as the chapter's own figure says ('one end sleeved'). A student may think contraction-joint dowels must be sleeved.
- ch 7 [low] Worked example 1, answer line: The answer says 12 mm bars at 600 mm centres 'giving 1.8 cm² of tie steel per metre'. The requirement is 1.8 cm²/m; at 600 mm the provided steel is 1.13 ÷ 0.6 ≈ 1.88 cm²/m. The provided and required values are confused.
