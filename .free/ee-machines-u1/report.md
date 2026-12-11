# ee-machines-u1: free-model run

- Book: `books/eee/ee-machines/ee-machines-u1.html`
- Status: ok
- Model calls so far: 21 (94,070 tokens in, 194,629 out), 5.9 minutes

## Checker

```
ee-machines-u1.html: 6 chapters, 11681 words, 7 figures, 132 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [high] Section 3, first paragraph after the table: The contrast "charge is conserved at a node; flux is not conserved that way" is wrong as written. Flux obeys ∇·B = 0, so the flux entering any junction equals the flux leaving; in a series path the same flux passes every element, and in parallel paths flux divides exactly like current. A student will come away believing flux can disappear at a junction.
- ch 1 [low] Exam traps, third bullet: "A factor of 100 error in A gives a factor of 100 in S" does not say which way the error goes, so a student cannot use it to check a sign or direction of error.
- ch 1 [low] Worked example 1, steps 4 to 8: The example writes reluctance as Rc and Rg, but the chapter defines reluctance with the symbol S. Two symbols for one quantity in the same chapter confuses students who copy the steps into an exam.
- ch 2 [low] Figure spec: The y-axis is set to run from 0 to 70 W, but the largest plotted value is the 6.48 W total at 60 Hz. All three curves would be squashed into the bottom tenth of the graph, so the linear and square shapes the caption promises cannot be seen.
- ch 2 [low] Section 2: "Laminations are thin sheets, insulated from each other, stacked along the flux path" is ambiguous and can be read as stacking the sheets in the direction of the flux. That is the one arrangement that would not break the eddy-current path; the sheets must lie with their faces parallel to the flux.
- ch 2 [low] Figure aria text: The screen-reader description ends "with the total crossing from one to the other", which does not say what crosses what and misdescribes the graph: the total is the sum of the two curves, not a crossover.
- ch 3 [high] Section 3: It says 'The emf leads the flux by 90°', but the chapter's own derivation contradicts this. With Φ = BA cos ωt the law gives e = N B A ω sin ωt = E_m cos(ωt − 90°). The flux peaks at ωt = 0 and the emf peaks at ωt = 90°, so the emf reaches its peak later in time: it lags the flux by 90°, it does not lead. Standard machine and transformer texts state that the induced emf lags the flux by 90°. The figure's aria text ('90 degrees ahead') repeats the same mistake.
- ch 3 [low] Section 3: 'f = rpm/60 for a machine speed in revolutions per minute' is only true for a two-pole machine (the single rotating coil of this section). A student who applies it to a four-pole machine will get half the correct frequency.
- ch 3 [low] Section 3: The cross-reference is wrong: it says 'The figure after Section 1 plots Φ as a cosine and e as a sine', but the figure is placed after Section 3.
- ch 4 [high] Quiz Q2 answer: The reasoning sentence is inverted: it talks of 'a short iron path and a long air path'. In a real magnetic circuit the iron path is the long one and the air gap is short. As written, a student would conclude the gap stores the energy because the air path is long, which is the opposite of the correct reason.
- ch 4 [low] Section 1, first paragraph: v is called the terminal voltage, but then 'v dt = dλ' is used. For a real coil the terminal voltage includes the resistive drop, v = R i + dλ/dt, so v i dt is not equal to i dλ. The next paragraph then adds i²R, which contradicts the earlier line.
- ch 4 [low] Exam traps, second trap: 'Mixing them double-counts or halves the answer' is not what happens. For a linear circuit, applying −∂W_f/∂x at constant current gives −½i²dL/dx, the same magnitude with the opposite sign; the size, not a factor of two, is the usual damage.
- ch 4 [low] Quiz Q6 answer: The answer opens with 'the sign depends on the definition of positive direction', which dodges the question 'which is right?'. The student using −½i²dL/dx is not merely choosing another positive direction; with x as the gap length that student would report the force as opening the gap, which is wrong.
- ch 5 [high] Section 1: The text says that a quarter cycle later the field points along phase b and has moved 120 electrical degrees. A quarter cycle is 90 electrical degrees, while phase b is 120 electrical degrees from phase a.
- ch 5 [high] Exam traps, third bullet: The relation θe = (P/2)θm is correct, but the example conclusion is reversed. For P=4, θe = 2θm, so one mechanical revolution gives two electrical cycles, not two mechanical cycles per electrical cycle.
- ch 5 [low] Section 1 formula definition: θ is called a space angle without saying it is the electrical space angle. The cosine formula and the later relation θm = 2θ/P require θ to be electrical, so a student may use mechanical angle directly.
- ch 6 [low] Section 1, definition of (BH)max: It calls (BH)max 'the largest product of B and the demagnetising field'. In the second quadrant the demagnetising field H is negative, so taken literally the product would be negative. Section 2 and the exam traps both stress that H is negative, so the wording contradicts them.
- ch 6 [low] Section 2, NdFeB illustration: 'P(B) = 900 B(1 − B/1.2) in kJ/m³' only gives kJ/m³ if B is inserted in tesla. A student may insert B in mT or in A/m and get a wrong answer; the unit of B is not stated in that sentence.
- ch 6 [low] Section 1, energy product definition: It says (BH)max 'measures the magnetic energy the material can supply per unit volume'. The magnetic energy actually stored in the air gap per unit volume of magnet is (BH)/2 at best, so (BH)max is twice the maximum stored energy density, not equal to it.
- ch 6 [low] Exam trap 1: It says using Hc in kA/m with Br in T makes the energy product '1000 times too small'. The number obtained (for example 0.40 × 250 / 4 = 25) is not a wrong physical value; it is the correct value expressed in kJ/m³. The real mistake is attaching the unit J/m³ to it or losing track of units.
