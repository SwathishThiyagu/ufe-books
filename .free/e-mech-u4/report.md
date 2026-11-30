# e-mech-u4: free-model run

- Book: `books/common/e-mech/e-mech-u4.html`
- Status: ok
- Model calls so far: 28 (107,807 tokens in, 278,047 out), 8.4 minutes

## Checker

```
e-mech-u4.html: 8 chapters, 15520 words, 9 figures, 150 KB
OK
```

## For the reviewer

- chapter 8: the figure cannot be drawn: tree label "Mass moment of inertia" is too long; shorten it
- chapter 8: the figure could not be drawn; a plain box diagram stands in for it

## Reviewer notes (after any revision)

- ch 1 [high] Exam traps, trap 1: The explanation 'the area formula has an extra r in the denominator' is false. Both 4r/(3π) and 2r/π carry r in the numerator; there is no extra r anywhere in the denominator. Comparing the two: 4r/(3π) = (2/3)(2r/π), so the plate centroid distance is two-thirds of the arc centroid distance, not a different power of r.
- ch 1 [low] Quiz Q1: 'The point at which the whole area may be balanced' describes a uniform thin plate's balance point, i.e. the centre of gravity, which the chapter itself distinguishes from the purely geometric centroid. A student could repeat this and lose the definition mark.
- ch 1 [low] Section 3, third bullet: The symbols x̄ and ȳ are already defined in this chapter as the centroid of the whole shape, so writing 'use Σx̄A and ΣȳA' for the table method reads as if the whole-shape centroid is being summed. The element centroid needs a distinct symbol.
- ch 2 [low] Section 2, right-triangle derivation: The symbol x is used for two different things: the coordinate along the x-axis and the width of the horizontal strip. The line 'width x = b(1 − y/h), so dA = x dy' and then '∫0h (x/2)(x dy)' can make a student read x/2 as a coordinate rather than the strip's centroid distance.
- ch 2 [low] Quiz Q4 answer: 'Moments cancel proportionally' is misleading. The hole's moments do not cancel; rectangle and hole moments simply stand in the same ratio as their areas, because both centroids sit at (30, 10).
- ch 3 [low] Lead: The lead says the size of the sweep is fixed by 'one length: the distance x̄ from the centroid to the axis'. That is incomplete: the sweep also depends on how much line (L) or area (A) is being rotated. A student could read it as x̄ alone being enough.
- ch 3 [low] Section 2, half-ring paragraph: The generating figure is called a 'half-ring', but a semicircular arc of radius r rotated about the diameter through its ends sweeps a complete sphere, not half a ring. The label does not match the result and can confuse a reader meeting the word 'torus' just above.
- ch 3 [low] Exam traps, first bullet: 'Using the distance to the nearest edge instead of x̄ to the centroid doubles or halves the answer' is not correct in general. Using the nearest-edge distance always underestimates the sweep, and the error factor changes with the shape: for a torus with R = 60 mm and r = 20 mm the wrong volume is two-thirds of the right one, not half.
- ch 3 [low] Section 3, last paragraph: 'A sphere volume can be checked the same way from a semicircle' repeats the semicircular-area check that was just worked in the paragraph above, so it reads as if a second, different check were being offered.
- ch 3 [low] Section 1, 'Why 2πx̄?' paragraph: 'the centroid is the distance that averages those pieces' is loose wording: the centroid is a point, and x̄ is the weighted-average distance of the elements from the axis.
- ch 4 [low] Lead: The sentence 'It decides how stiff a beam is in bending' can be read as saying I alone fixes beam stiffness. The bending stiffness of a beam is EI, where E is the material stiffness; I is only the geometric part.
- ch 4 [low] Section 1: 'About a perpendicular in-plane axis y' is easy to misread as an axis perpendicular to the plane, and the letter y is used both for a distance and for an axis label. The polar axis perpendicular to the plane is discussed later in the chapter, so the confusion is real.
- ch 4 [low] Section 2, composite-area paragraph: The transfer instruction is incomplete. The distance in the parallel-axis term must be measured from each shape's own centroid to the required axis, so for a composite centroidal axis the composite centroid has to be located first; holes must also be subtracted. A student following the sentence as written may transfer straight to the wrong axis.
- ch 4 [low] Quiz Q7: 'Polar second moment J about a point' is loose wording. J is taken about the axis perpendicular to the plane through that point (the pole), and J = I_x + I_y holds only for two perpendicular in-plane axes through the same point.
- ch 5 [high] Section 2: The sentence 'A long solid block does not obey it, because its material is spread along z' is misleading in a chapter on second moment of area. The perpendicular axis theorem applies to a plane area; a long block's cross-section is still a plane area and obeys I_z = I_x + I_y. It fails only for mass or volume moments of a thick 3D body.
- ch 5 [low] Quiz Q2 answer: The answer says x and y lie in the plane but does not state that x and y must be mutually perpendicular. The theorem needs two perpendicular in-plane axes.
- ch 5 [low] Worked example 1, steps 5 and 6: The displayed rounded values of d (22.22 mm and 27.78 mm) do not reproduce the shown A d² values if squared directly; the calculations use more precise d. This can confuse a student checking the arithmetic.
- ch 6 [low] Section 2: The 'thin strip parallel to the axis' picture defines the radius of gyration about a line. The polar radius of gyration kO is about a point O; the matching picture is a thin ring of radius kO about O, giving JO = A kO². As written, the section offers only the strip picture, so a student may attach it to kO.
- ch 6 [low] Figure: The figure writes k = √(Ix/A) = 20 mm and the caption calls this 'the radius of gyration', but this is the radius about a diameter (kx). The polar radius of gyration of the same 80 mm circle is √(JO/A) = 28.3 mm, so the figure can leave a student with the wrong value for kO. The edge label 'divide by A' also omits the square root shown in the formula it illustrates.
- ch 7 [low] Section 2: The sentence 'Principal axes are the rotation θp that makes Ixy′ = 0' says an axis is a rotation, which is not what is meant and reads as a mis-definition.
- ch 7 [low] Section 3 and Beyond: The sentence 'Only a few universities treat the inertia tensor in dynamics; there its eigenvalues are the principal mass moments' appears twice, word for word, and its first appearance interrupts the list of Mohr's-circle steps.
- ch 7 [low] Figure caption and aria text: The plot runs from θ = 0° to 180°, so the zero crossings of Ixy′ visible on it are at about 76° and 166°, not at −14°; a student reading the caption while looking at the curve will not find a crossing at −14°.
- ch 7 [low] Section 1: The chapter says Ixy 'need not be zero about other parallel axes' but never gives the transfer (parallel-axis) rule that computes it, so the reader has no way to find Ixy for axes not through the centroid.
- ch 7 [low] Exam traps: The trap is titled 'Halving twice', but the error described (getting −28° when the answer is −14°) is forgetting to halve at all, not halving twice.
- ch 7 [low] Exam traps: 'A positive Ixy does not mean larger' is unclear — larger than what?
- ch 7 [low] Quiz Q3: The answer gives the two angles but never says which one carries Imax, although the chapter's own traps warn about swapping Imax and Imin.
- ch 8 [low] Section 2, end: The sentence 'A circular disc of radius R is the case a = b' invites the reader to put a = b into the rectangle formulas, which gives m a²/12, not the disc value. The disc is not a rectangle with equal sides, so the transition reads as if the plate formula covers it.
