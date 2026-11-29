# me-tom-u4: free-model run

- Book: `books/mech/me-tom/me-tom-u4.html`
- Status: ok
- Model calls so far: 22 (78,049 tokens in, 192,513 out), 5.5 minutes

## Checker

```
me-tom-u4.html: 6 chapters, 11706 words, 7 figures, 120 KB
OK
```

## For the reviewer

- chapter 1: the figure cannot be drawn: tree is too wide (7 leaves); use fewer leaves or shorter labels
- chapter 1: the figure could not be drawn; a plain box diagram stands in for it

## Reviewer notes (after any revision)

- ch 1 [low] Section 2, notation: The symbol a is used twice: in the table it is the addendum (a = 1.00 m), and two lines later it is the centre distance (a = (d₁ + d₂)/2). A student copying symbols can plug the module into the centre-distance formula.
- ch 1 [low] Section 2, module paragraph: It says two gears mesh only if their modules are equal. Equal module is necessary but not sufficient; meshing gears must also have the same pressure angle.
- ch 1 [low] Section 1 and figure: Rack and pinion is listed in the bullets but is missing from the classification tree, although the text says the figure sorts these groups by shaft arrangement. A student cannot place it in any of the three groups.
- ch 1 [low] Section 2, module paragraph: 'The pitch circle length πd' — πd is the circumference of the pitch circle, not its length.
- ch 2 [high] Section 1, velocity-component derivation: The perpendicular distance from O₁ to the common normal through P is written as O₁P sin φ, but φ is defined in the same paragraph (and again in Section 2 and Q5) as the angle between the normal and the common tangent at P. The common tangent at P is perpendicular to O₁P, so the angle between the normal and O₁P is 90° − φ, and the perpendicular distance is O₁P sin(90° − φ) = O₁P cos φ = r_b1. The sin form contradicts the chapter's own r_b = r cos φ formula later. The final ratio still comes out right, so a student will not notice the slip.
- ch 2 [low] Figure, edge from 'Passes through P' to 'Speed ratio fixed': The edge label 'similar triangles' does not match the explanation given in the text, which obtains the ratio by equating the velocity components of the two teeth along the common normal, not by similar triangles.
- ch 3 [high] Section 1, the sentence after the path-of-contact formula ("Use base radii here. Using pitch radii overstates the path."): The direction of the error is stated backwards. Since r > rb, putting the pitch radius in place of the base radius makes each square-root term smaller, so the path comes out too small, not too large. With the worked example's numbers, pitch radii give √(44²−40²) + √(84²−80²) − 41.04 = 18.33 + 25.61 − 41.04 = 2.90 mm against the correct 19.31 mm.
- ch 3 [high] Exam traps, item 1: Same reversed claim: "Using pitch radii gives too large a path." Pitch radii give too small a path.
- ch 3 [low] Section 1 formula, the "where:" field: The field reads "where: This is for external gears. ra1, ra2 are addendum radii...", so a sentence about scope sits where the symbol list should start. It reads like a broken symbol definition.
- ch 3 [low] Section 1 and the figure: The chapter never says which gear drives, yet the figure labels point A (the start of contact) on gear 1's addendum circle (ra1). For involute gears the start of contact, the approach side, is fixed by the addendum of the driven gear and the end by the addendum of the driver. So the figure is right only if gear 2 drives gear 1, but the reader is never told this.
- ch 3 [low] Figure spec: The drawn geometry contradicts the numbers printed on it. P is placed at the midpoint of O1O2 although r1 = 40 mm and r2 = 80 mm, so P must divide O1O2 in the ratio 1:2. O1A and O2B are drawn equal although ra1 = 44 mm and ra2 = 84 mm. Edge AB is labelled path = 19.31 mm but is drawn 2.83 units long on a scale where O1P (2 units) equals 40 mm, i.e. about 56 mm. The line of action is drawn at 45° to the pitch line although the pressure angle is 20°.
- ch 4 [high] Section 3 and Quiz Q6: The chapter sets a rounding rule ('Round z_min up: a fractional z_min means the next whole tooth') and applies it at 14.5° (31.9 → 32) and 25° (11.2 → 12), but then breaks it at 20° by writing 'z_min = 17.1; use 17 teeth'. Rounding 17.1 up gives 18. Standard tables also quote 18 teeth for a 20° full-depth pinion. Q6 repeats the error ('z_min = ... = 17.1, so 17 teeth') and its shortfall figure is built on that wrong integer.
- ch 4 [high] Quiz Q3: The question 'Why is interference impossible once contact is inside a base circle?' contradicts the chapter, where interference is precisely what happens when the tip reaches inside the base circle. The answer then describes interference occurring (velocity ratio changes, tip digs into the flank), so question and answer disagree and a student will write a confused answer.
- ch 4 [low] Worked example 1, answer line: 'The minimum pinion tooth count is 31.9, so use 32 teeth' states a fractional tooth count as the minimum count.
- ch 4 [low] Section 3, heading: 'Minimum teeth for a rack' misnames the quantity: the rack is the cutter, and z_min is the tooth count of the pinion.
- ch 5 [low] Section 1, definition of mesh: "A mesh is a pair of gear teeth in contact" is imprecise. At any moment several tooth pairs are in contact, and a mesh means the engagement of two gears, which is how the term is used later ("mesh 1", "mesh 2").
- ch 5 [low] Exam traps, third bullet: "Do not divide the product of all driven teeth by the product of all driver teeth without pairing each mesh" reads as if that division is wrong. It is in fact the standard velocity-ratio form: product of driven teeth ÷ product of driver teeth = ωin/ωout, provided each gear is correctly labelled driver or driven.
- ch 5 [low] Section 2, sign rule: The direction rule is correct only for external gears, and the text never says so. A ring (internal) gear meshing with a pinion does not reverse the direction, so counting it as a reversing mesh would give a wrong sign.
- ch 6 [high] Section 2, formula after the table: The formula gives N_c/N_s = c/(1 + c) = T_s/(T_s + T_r) as if both equalities always hold. Only the first equality is general. The second, c/(1 + c) = T_s/(T_s + T_r), is true only when the ring is fixed (then c = T_s/T_r). Section 2 has not fixed any member, so a student can carry T_s/(T_s + T_r) into a problem where the ring or the sun is fixed and get a wrong ratio.
- ch 6 [low] Section 3, second paragraph: 'If the ring is free, put its given speed in the ring row and solve for c' is loose. The table entries are proportional to speeds, not speeds. Putting N_r directly in the ring row gives the wrong answer unless the sun is at 1 rpm.
- ch 6 [low] Worked example 1, answer line: The last clause repeats the speed as if it were an approximation: 'turns at 85.7 rpm clockwise, about 85.7 rpm in the same direction as the sun.' The word 'about' clashes with the exact 85.7 rpm and the sentence is redundant, so a student may read the two figures as different quantities.
- ch 6 [low] Section 3, Ferguson's paradox remark: 'an arrangement with two identical suns and a planet' describes it wrongly or at best ambiguously. In Ferguson's paradox the planet meshes with one external sun and one internal gear of equal size; the paradox is that the sun's direction reverses, and its speed changes sharply, for a small change in the tooth numbers. Two identical suns meshing externally with one planet would just turn at equal speeds and show no paradox.
- ch 6 [low] Lead and Section 1, list of applications: A lathe back gear is normally a fixed-axis compound train, not an epicyclic one, so it is a weak example. The same three examples are also listed twice, once in the lead and once in Section 1.
