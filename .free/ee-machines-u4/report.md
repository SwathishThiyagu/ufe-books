# ee-machines-u4: free-model run

- Book: `books/eee/ee-machines/ee-machines-u4.html`
- Status: ok
- Model calls so far: 37 (139,246 tokens in, 330,614 out), 9.5 minutes

## Checker

```
ee-machines-u4.html: 9 chapters, 16172 words, 10 figures, 170 KB
OK
```

## For the reviewer

- chapter 7: the figure cannot be drawn: tree is too wide (5 leaves); use fewer leaves or shorter labels
- chapter 1: the figure cannot be drawn: tree is too wide (7 leaves); use fewer leaves or shorter labels
- chapter 8: the figure cannot be drawn: a row of the block diagram has more than 5 boxes; use fewer nodes or set "layers"
- chapter 1: the figure could not be drawn; a plain box diagram stands in for it

## Reviewer notes (after any revision)

- ch 1 [low] Section 1 (stator): The definition of a pole says flux enters or leaves the rotor. Flux actually crosses the air gap between stator and rotor surface, and this wording can make a student think flux starts and ends inside the rotor body.
- ch 1 [low] Section 1 (stator): 'Laminations block eddy currents' is too strong. They do not stop eddy currents, they reduce them by breaking up the conducting path.
- ch 1 [low] Exam traps, last bullet: The symbol P is used for poles in the formula and then again in '60 f / P' for pole pairs. A student can read this as the same P and get confused.
- ch 1 [low] Section 3 (slip-ring rotor): 'Drawing a lower starting current' does not say lower than what. The comparison matters for the exam answer.
- ch 1 [low] Section 3 (slip-ring rotor): The chapter does not state that the rotor winding is wound for the same number of poles as the stator, which is why the two fields can interact and the machine works.
- ch 2 [low] Section 2, paragraph beginning 'The rotor speeds up': The sentence says that as the rotor speeds up the torque falls. That is only true near the operating point. Starting from standstill the torque first rises to the breakdown (maximum) torque and then falls towards zero at Ns. As written, a student can conclude the torque-speed curve decreases all the way from standstill.
- ch 2 [low] Section 1, formula note for Ns = 120 f / P: The note '120 combines revolutions per minute and the two-pole base' does not say where 120 comes from, so the constant looks like a magic number.
- ch 2 [low] Section 1, paragraph on the vector sum: The chapter says the resultant field has constant magnitude but never gives the value, so a student cannot answer a numerical question on it.
- ch 3 [high] Section 3, paragraph 3: The sentence 'At small slip, R2′/s is large, so φ2 is small and the power factor is high' is read as the motor power factor, and it contradicts the previous paragraph, which says the no-load power factor is low. The motor power factor cos φ1 is low at small slip because the small rotor current is swamped by the lagging magnetising current. Only the rotor-branch factor cos φ2 is high.
- ch 3 [low] Figure (power flow at slip 0.04): The arrow from 'Stator input' to 'Air-gap power' is labelled R2′/s, which suggests stator input equals R2′/s or that the two powers are equal. Stator input exceeds air-gap power by stator copper loss and core loss, and those losses are not shown at all, so the diagram shows no stator losses.
- ch 3 [low] Lead: 'The rotor is referred to the stator, so the air gap disappears from the calculation' can be read as the physical air gap or the air-gap power being removed, which confuses students.
- ch 4 [low] Section 2: The first line of the stable-region sentence has lost its bounds and reads 'The region 0 m is stable'. A student cannot tell where the stable region starts or ends, and the '<' character does not render in this book format.
- ch 4 [low] Section 2: 'A short overload can be carried because the stable part rises' is muddled. Any load up to Tmax is carried continuously, not just briefly; a load above Tmax can never be sustained, and the motor stalls within a short time while its speed falls.
- ch 5 [high] Exam traps, second bullet: It says "Line voltage and line current are not phase values in a star motor". In a star-connected motor the line current IS the phase current; only the voltage is divided by √3. A student will carry away a wrong rule and divide the current by √3 as well.
- ch 5 [low] Section 1 and Section 3 (DC test): The DC test formula is stated only "for a star stator". A reader with a delta-connected motor has no formula, and the circuit is different: two lines see one phase in parallel with the other two in series.
- ch 5 [low] Section 2 (no-load reactance): "Xm ≈ X0 − X1" is only valid when R0 is small next to X0. The no-load values here (R0 = 13.3 Ω, X0 = 44.2 Ω) are not like that, so X0 − X1 understates Xm and can even give a magnetising current larger than the measured I0.
- ch 5 [low] Section 1 (DC test) and Section 3 (R2′): The chapter uses the DC resistance as if it were the AC resistance. Winding skin effect and temperature make the AC value a little higher, so copper loss and R2′ come out slightly low.
- ch 5 [low] Section 3 (blocked-rotor test): The test is specified at rated frequency without warning that rotor skin effect (deep bars, double cage) raises the measured R2′ above its running value, and that the X1 = X2′ equal split is especially rough for such rotors.
- ch 6 [high] Sections 2 and 3: The letter O is used for two different points. In Section 2 the centre of the circle is called O ('Find centre O'). In Section 3 the same letter is used for the point where the current phasors start: 'the length OP times the current scale gives the line current IL' and 'the angle between OP and the voltage phasor is φ'. If O is the centre, OP is the radius, which is constant, so those two sentences read as false. The origin of the phasor diagram is never given a name, although Steps 'Plot point A: length I0 at angle φ0' need one.
- ch 6 [high] Quiz Q4: The answer is wrong. If the centre is put at the midpoint of AB and the radius is half of AB, the circle does pass through A and B with exactly that centre. The claim 'the no-load and blocked-rotor points will not lie on the circle' contradicts the geometry of a circle drawn on a diameter. What is actually wrong is the size of the circle, not whether it passes through the two points.
- ch 6 [low] Section 3, last two sentences: The sentence 'The stator resistance is used to locate the output line when you want to separate stator copper loss' contradicts the construction given in Section 2, where AB is fixed simply by joining the two test points. R1 takes no part in locating AB in this approximate model, and stator copper loss does not appear on the diagram at all.
- ch 6 [low] Worked example 1: The task says 'Draw the circle diagram and find line current, power factor and input power at a slip of 5%', but every step solves the equivalent circuit algebraically and never uses the circle. A student cannot see how the construction of Sections 2 and 3 produced the answer, and the lead of the chapter claims the circle avoids exactly this calculation.
- ch 6 [low] Exam traps, last bullet: 'Equal slip steps are not equal distances along the chord' is misleading: the operating point P lies on the circle, not on the chord AB (except at the two ends), so a student may look for a slip scale marked on AB.
- ch 6 [low] Sections 2 and 3 (torque line): The torque line is defined as the line through A perpendicular to the voltage phasor, which is the same line already drawn in Section 2 to locate the centre. The text does not point this out, so a student redrawing the diagram thinks one of the two instructions must be a mistake. The torque line therefore passes through the circle centre.
- ch 7 [high] Section 1, paragraph explaining why the start current is large: It says 'The rotor resistance and leakage reactance are both small, so the rotor current is many times its running value.' At standstill s = 1, the rotor reactance is at its maximum (rotor frequency = supply frequency), not small, and the standstill impedance is the largest the rotor ever has. The current is large because the rotor EMF is at its maximum standstill value and falls with slip far faster than the impedance does. As written, the sentence also contradicts the line just before it (rotor frequency equals supply frequency).
- ch 7 [high] Section 1, paragraph on the DOL starter: 'It is the cheapest starter and it gives the largest starting torque per ampere of line current of any reduced-current method.' The torque-per-line-ampere claim is false: DOL gives torque Tst at line current Ist, star-delta gives Tst/3 at Ist/3, and an autotransformer on tap x gives x²Tst at x²Ist. The ratio is the same in all three, which is exactly what the Q8 answer says. A student will learn one thing here and the opposite in the quiz.
- ch 7 [low] Lead paragraph, and the star-delta and DOL sections that follow it: 'It does so by lowering the voltage at the stator terminals during the run-up' is not true of all three methods. DOL applies full voltage, and star-delta leaves the terminal (line-to-line) voltage unchanged; it lowers only the voltage across each phase winding to V/√3. A student can read the lead as saying star-delta reduces the supply voltage at the terminals.
- ch 8 [low] Lead and Section 1: Slip s is used from the first lines (Nr = Ns(1 − s), 'changing slip') but is never defined before use; the definition appears only inside Worked example 1.
- ch 8 [low] Section 2, slip power recovery: The sentence 'Only a few universities teach the scheme' breaks a technical explanation and makes a doubtful claim about syllabi; slip power recovery is a standard machines topic.
- ch 8 [low] Section 2, stator voltage control: The paragraph gives the torque reduction (T ∝ V²) but not the key consequence: maximum (pull-out) torque also falls as V², so the stable speed range is narrow. Without this, a student cannot see why the method is limited to small fans.
- ch 9 [high] Section 2, first paragraph: The sentence "Motoring has 0 > Ns, so s < 0" is wrong and self-contradictory: motoring is 0 < Nr < Ns, which gives 0 < s < 1. The sentence that follows ("rotor EMF and current reverse, and electromagnetic torque opposes the shaft drive") describes generating, not motoring, so a student reading it in order gets a reversed picture of the two modes.
- ch 9 [low] Section 1, crawling paragraph: "often around one-seventh of rated speed" mixes two references. The 7th-harmonic field has synchronous speed Ns/7, i.e. one-seventh of <i>synchronous</i> speed; rated speed is a few percent lower than Ns, so the two are not the same number.
- ch 9 [low] Lead: "A harmonic can lock the rotor at standstill, hold it at a low speed, or let the machine generate" implies that a space harmonic causes induction generation. Generation comes from driving the shaft above synchronous speed, not from a harmonic.
