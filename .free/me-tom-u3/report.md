# me-tom-u3: free-model run

- Book: `books/mech/me-tom/me-tom-u3.html`
- Status: ok
- Model calls so far: 22 (84,053 tokens in, 192,137 out), 6.1 minutes

## Checker

```
me-tom-u3.html: 5 chapters, 9849 words, 6 figures, 110 KB
OK
```

## For the reviewer

- chapter 1: the figure cannot be drawn: tree is too wide (8 leaves); use fewer leaves or shorter labels

## Reviewer notes (after any revision)

- ch 1 [low] Section 1, paragraph on the pitch curve: The pitch curve is described as the path the roller centre traces as the cam turns, but in the fixed frame the roller centre of a translating follower only moves along a straight line. The pitch curve exists only relative to the rotating cam. A student can read this as if the roller centre draws a closed loop in space.
- ch 1 [low] Section 2, sentence on the second dwell: The sentence 'If the follower rests at the inner position ... that is a second dwell, often called the outer or inner dwell by the position it holds' lumps the two names together and does not say which name goes with which position, so the reader cannot tell an inner dwell from an outer dwell.
- ch 1 [low] Figure (classification tree): The aria text says the tree branches into cam shape, follower end, follower motion and line of action, and Section 3 says followers are classified three ways including motion, but the tree has no follower-motion branch. Translating and oscillating followers are missing from the figure. The leaf label 'Disc plate' is also awkward.
- ch 1 [low] Lead: Two of the three examples are doubtful. In most sewing machines the needle bar is driven by a crank and connecting rod, not a cam; cash-dispenser note feed is done by rollers and sensors. A strict reader may query the examples and lose trust in the rest.
- ch 1 [low] Section 3, snail cam: The shape description (spiral disc, slow rise and sudden drop) is right, but 'used in music boxes' is doubtful; music boxes are driven by a pinned cylinder or pinned disc, not a snail cam. The application is presented as fact.
- ch 1 [low] Quiz Q7: 'The flat face touches the cam over a line whose length grows with the local radius of curvature' is loose. For a flat face the contact in the cam's direction of travel is essentially a point whose stress depends on the cam's radius of curvature there; the width of the follower fixes the length across the face.
- ch 2 [high] Figure (velocity plot spec): The cycloidal series is wrong. Its expression is written as '2*(1-cos(2*pi*x))', which peaks at 4, not 2, and the plotted points follow that doubled curve, so at θ/β = 0.25 the point is 2.0 where it should be 1.0. Worse, the point list omits everything between θ/β = 0.275 and 0.725 and jumps from (0.275, 2.313) to (0.725, 2.313), so the graph draws a flat line across mid-rise and never shows the peak. The caption and the text say cycloidal peaks at 2 at mid-rise, so the picture contradicts the chapter.
- ch 2 [low] Section 3 and Exam traps (cycloidal peak acceleration): Calling cycloidal's 2π h(ω/β)² the 'largest peak acceleration of the three laws' clashes with the earlier correct statement that uniform velocity has infinite acceleration at the ends of the stroke. A student can read the two as contradicting each other.
- ch 3 [high] Section 2, parabolic bullet: "The two halves meet at mid-rise with zero slope" is wrong. In parabolic (constant-acceleration) motion the velocity rises steadily through the first half and falls steadily through the second, so the slope is largest exactly at mid-rise. The zero slope occurs at the two ends of the stroke, as the chapter's own table correctly says.
- ch 3 [low] Section 2, parabolic bullet (construction): As written, joining equally spaced angle divisions to equally spaced height divisions with straight lines gives a single slanted line, not a parabola. The projection step is missing.
- ch 3 [low] Section 3, sentence after the table: "Only cycloidal and SHM start and finish smoothly among these four" contradicts the table just above it, which gives zero end slope for parabolic too. Parabolic motion also has zero velocity at both ends; what it lacks is zero end acceleration.
- ch 4 [high] lead and Section 1 (reversing the motion): The direction of the reversal is stated the wrong way round. The text says to hold the follower still and turn the cam backwards, and repeats that 'the cam is imagined to turn backwards'. That relative motion is not the one in the machine. In the real machine the cam turns clockwise and the follower translates in a fixed guide; the same relative geometry is obtained either by holding the cam fixed and swinging the follower anticlockwise (opposite to the cam), or by holding the follower fixed and turning the cam in its real direction (clockwise). Turning the cam backwards traces the mirror image of the true profile, which is exactly the mistake the chapter itself warns about in the exam traps.
- ch 4 [high] quiz Q2: The explanation repeats the wrong direction: 'Reversing the motion keeps the follower fixed and turns the cam backwards.' With the follower fixed the cam must turn in its actual direction; turning it backwards gives mirrored relative positions. The conclusion (do not lay the axes the same way as the cam turns) is right, but the reason given is wrong.
- ch 5 [high] Section 2, "Bringing the angle down": The claim that cycloidal motion has a lower peak velocity than uniform velocity is wrong. At the same lift h and rise angle β, uniform velocity has a constant slope ds/dθ = h/β, SHM peaks at (π/2)(h/β) ≈ 1.571h/β, and cycloidal peaks at 2h/β. Cycloidal has the highest peak slope of the three, so it needs a larger prime circle, not a smaller one. Cycloidal is chosen for its smooth acceleration, not for a small pressure angle.
- ch 5 [high] Quiz Q6: The answer is reversed. Cycloidal peak slope is 2h/β, uniform-velocity slope is h/β, so cycloidal needs the larger prime circle to keep α ≤ 30°, not the smaller one. The stated reason ("uniform velocity has a constant high slope") is also wrong: h/β is the lowest of the standard slopes.
- ch 5 [low] Section 1, "For a radial translating roller follower, α is largest where ds/dθ is largest": Not true in general. α depends on (ds/dθ)/(r_p + s), so when the slope is constant (uniform velocity) α is largest where s is smallest, i.e. at the start of the rise, not where ds/dθ peaks. It happens to hold for SHM and cycloidal only because both slope and lift peak together at mid-rise.
- ch 5 [low] Figure, node a: The note "ds/dθ = 22.5" carries no unit, though every other number in the chapter states one.
