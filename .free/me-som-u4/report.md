# me-som-u4: free-model run

- Book: `books/mech/me-som/me-som-u4.html`
- Status: ok
- Model calls so far: 23 (85,727 tokens in, 228,985 out), 7.5 minutes

## Checker

```
me-som-u4.html: 7 chapters, 13021 words, 8 figures, 134 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [high] Exam traps, trap 2 (cubing the wrong side): The size effect is stated backwards. For a wide shallow beam b is bigger than h, so writing b³h ÷ 12 instead of bh³ ÷ 12 makes the answer far too LARGE, not far too small. Example: b = 100 mm, h = 10 mm gives 8333 mm⁴ correctly, but 833,333 mm⁴ with the wrong formula — 100 times too big.
- ch 1 [high] Quiz Q7: The answer 'the one with the thicker flange' is not true when total area and overall depth are fixed. Thickening the flange forces a thinner web, and I then falls. Counterexample, both sections 4000 mm² area, 120 mm deep: flange 100 × 20 on a web 20 × 100 gives I = 5.33 × 10⁶ mm⁴; flange 100 × 15 on a web 23.8 × 105 gives I = 5.70 × 10⁶ mm⁴ — larger with the thinner flange. The relation is not monotonic (an all-web rectangle gives 4.8 × 10⁶ mm⁴, an all-flange plate only 0.53 × 10⁶ mm⁴), so the question has no correct single answer as written.
- ch 1 [low] Quiz Q6: 'Outer size 80 mm × 120 mm' and 'hole 50 mm × 90 mm' do not say which dimension is the depth. Since I is asked about the horizontal axis, a student may take 80 mm as the depth and cube it.
- ch 1 [low] Section 3, procedure bullets: 'Then Z = I ÷ y_max, as in section modulus' is vague: it reads as a comparison rather than a definition, and it hides the fact that a section whose centroid is not at mid-depth has two section moduli.
- ch 2 [low] Worked example 1, step 6 and answer: The example never fixes the sign of the applied moment, so calling the stress at 40 mm above the neutral axis 'compressive on the sagging side' assumes sagging without saying so. A student reading only the data cannot tell whether the top fibre is in compression or tension.
- ch 2 [low] Section 3 and Exam traps (last bullet): The span/depth limit quoted, 'span below about three times the depth', is lower than the usual textbook guideline. Standard texts treat simple bending theory as reliable only for span/depth of roughly 8 to 10 or more, with shear effects growing below that.
- ch 2 [low] Section 3, third paragraph: 'For a section symmetric about the plane of bending, the neutral axis is the centroidal axis' can be read as saying the neutral axis is centroidal only when the section is symmetric. The neutral axis always passes through the centroid; what symmetry buys is that the simple one-axis equation applies without twisting or biaxial bending.
- ch 3 [low] Lead: The lead says 'the middle carries none'. That is only true when the neutral axis sits at mid-depth. For an asymmetric section such as the T-section used later in this same chapter, the zero-stress line is at the centroid, well away from mid-depth, so a student can carry away the wrong picture and then meet the opposite statement in Section 1.
- ch 3 [low] Section 2, last paragraph: The reasoning is muddled. At constant area A = bd, Z = bd²/6 = A·d/6, so Z grows in direct proportion to d, not with d². Also, the d² fact does not explain why an I-section beats a solid rectangle: that comes from moving area away from the neutral axis, which raises I and Z at the same overall depth.
- ch 3 [low] Figure and Section 1: The plot puts +75 at the top fibre (compression for a sagging moment) and −150 at the bottom fibre (tension), so it is using compression-positive. The chapter never states this convention, and a student who takes tension as positive will read every sign backwards.
- ch 3 [low] Quiz Q1: The question asks for the SI unit and the answer leads with mm³. The coherent SI unit of section modulus is m³; mm³ is the practical working unit because dimensions are in mm.
- ch 3 [low] Beyond: IS 800 is the code of practice for general construction in steel. The rolled-section property tables (I, Z, r for each beam) are tabulated in IS 808 and in the steel section handbooks (SP:6), not in IS 800.
- ch 4 [high] quiz Q4: The answer says 'The top timber distance and stress generally fall'. When the steel plate is made thicker, the neutral axis moves down toward the steel, so the distance from the neutral axis to the top timber fibre increases (with a 20 mm plate, the depth becomes 220 mm, the neutral axis drops to 46.67 mm from the bottom, and the top distance grows from 152.5 mm to 173.3 mm). The stress usually falls because I grows faster, but the distance does not fall. A student memorising this will answer the distance part wrongly.
- ch 4 [low] worked example 1, step 5: The 210 mm is not explained, so a student must guess it is 200 mm timber depth plus 10 mm plate thickness measured from the same reference axis at the bottom of the plate.
- ch 4 [low] Section 1 and the formula box: Subscript s is used for the stiff material in 'σ_s/σ_t = E_s/E_t = m' but for steel in the worked example and figure, while the text elsewhere uses 'stiff' and 'soft'. This is ambiguous in a chapter where the two materials are steel and timber.
- ch 5 [low] Section 2, table row for I-section: The table column is headed 'Maximum shear stress', but V/(d t_w) is only an estimate of the average stress in the web, not the true maximum. The actual peak at the neutral axis is a little higher (roughly 10 to 15 per cent), so a student reading the table alone may under-size the web.
- ch 5 [low] Section 2, paragraph on I-sections: 'Their Q changes little over the flange, so they carry only about 2 to 5 per cent of the shear' gives the wrong reason. The flange shear stress is small because b in the denominator is the full flange width, which makes τ = VQ/(Ib) small over the flange; Q itself does change a lot across the flange, from zero at the free edge to its largest value at the flange-to-web junction.
- ch 5 [low] Worked example 1, step 7: The check writes 'τ = 1.5 × [1 − (50/100)²]'. In the formula of Section 2 the 1.5 multiplies V/(bd), but here 1.5 is the value of τ_max in N/mm². The two uses of the same symbol can confuse a student.
- ch 6 [high] Section 3: An equal angle does have an axis of symmetry (the diagonal through the heel), and its shear centre does not lie outside the section. For a thin-walled angle the shear centre is at the intersection of the two leg midlines, which is the heel corner, inside the material. The sentence is wrong on both counts and also contradicts the chapter's own rule that the shear centre of a singly symmetric section lies on the axis of symmetry.
- ch 6 [high] Exam traps, bullet 1: 'an angle has it outside the section' repeats the error in Section 3. The shear centre of an angle is at the intersection of the leg midlines, near the heel, not outside the section.
- ch 6 [high] Quiz Q4 answer: The answer says the shear centre of an equal angle lies outside the section. That is wrong; it lies at the intersection of the two leg midlines, near the heel.
- ch 6 [low] Section 1: The symbol b is used twice with different meanings: as the section width at the level in τ = VQ/(Ib), and later as the flange width of the channel. In the flange, the width at the level is the flange thickness t_f, not the flange width.
- ch 6 [low] Quiz Q2 answer: The wording 'a load through the web has no balancing torque about the shear centre, so that couple twists the beam' is muddled: the flange couple is the torque that twists the beam, not something balanced by it.
- ch 6 [low] Worked example 1, data: The given I = 2.473 × 10⁷ mm⁴ is not consistent with the stated dimensions. With b = 100 mm from the web centreline, h = 190 mm and t = 10 mm, a thin-walled calculation gives about 2.39 × 10⁷ mm⁴ (about 2.49 × 10⁷ if the web is taken 200 mm deep).
- ch 6 [low] Section 3, list of sections: Z-sections are listed with channels, angles and tees without comment, but a Z-section is point symmetric, so its shear centre coincides with the centroid and a centroidal load does not twist it. Students may wrongly infer that a Z purlin twists under a centroidal load.
- ch 7 [low] Section 3 (shear check formula) and Worked example step 6: The estimate τ ≈ V/(d t_w) is called τ_max and 'safe', but dividing V by the full rectangle of overall depth times web thickness gives the average shear over that rectangle. The real web depth is smaller than the overall depth and the peak shear in the web is a little higher than this average, so the estimate is slightly on the unsafe side, not 'safe'.
- ch 7 [low] Figure caption: The caption tells the reader that 'the two blue boxes' are the strength checks and 'the green box' is the serviceability check, but colour is only a rendering style ('accent', 'next') and the reader may see no blue or green at all.
