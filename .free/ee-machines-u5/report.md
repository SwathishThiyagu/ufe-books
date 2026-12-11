# ee-machines-u5: free-model run

- Book: `books/eee/ee-machines/ee-machines-u5.html`
- Status: ok
- Model calls so far: 28 (111,758 tokens in, 302,076 out), 8.2 minutes

## Checker

```
ee-machines-u5.html: 9 chapters, 17441 words, 10 figures, 177 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [low] Section 1, paragraph on stator and rotor: The sentence 'DC in a turning field makes a rotating magnetic field in the air gap' reads oddly: 'turning field' can be taken as a field that is switching or changing with time, not a winding that rotates with the rotor.
- ch 1 [low] Section 1, paragraph on stator and rotor: 'the relative speed between field and armature is synchronous speed' can confuse a student, because the field mmf and the armature mmf actually rotate together in steady state; it is the rotor (field winding) and the stator (armature winding) that have synchronous relative speed.
- ch 1 [low] Section 2, formula note: The note '120 combines 60 s/min and the factor 2 for pole pairs' is correct but terse; a student may not see where the 2 comes from.
- ch 2 [high] Exam traps, first bullet: It says using conductors per phase instead of turns per phase 'halves the answer'. Conductors per phase is twice turns per phase, so the calculated EMF becomes double, not half.
- ch 2 [high] Figure: The y-axis minimum is 0, but kp and kd at the 7th harmonic are negative (−0.259 and −0.177). The plot will clip those points. The aria also says both factors are about 0.22–0.26 at the 7th, which is wrong for kd and drops the sign.
- ch 2 [low] Exam traps, third bullet: It says using 360°/S instead of 180°P/S 'spoils both m and kd'. The slot angle γ does not enter m = S/(3P), so m is unaffected.
- ch 2 [low] Section 3, first paragraph: An nth-harmonic flux wave does not have 'n poles per pole pair'; it has n times as many poles, i.e. n pole pairs per fundamental pole pair.
- ch 2 [low] Worked example 1, given data: With 36 slots and 4 poles there are 9 slots per pole, so a 150° electrical span is 7.5 slot pitches. Coil sides must lie in slots, so this span cannot be built.
- ch 2 [low] Quiz Q8 answer: The sentence 'it cancels in the line-to-line sum for triplens only, not for the 5th' is confusing; it can read as if the 5th cancels for triplens. The intended point is that triplens cancel in line-to-line and the 5th does not.
- ch 3 [low] Lead: The lead says armature reaction 'distorts or opposes the main field', but at leading power factor it aids (magnetizes) the main field. A student reading only the lead gets an incomplete picture that Section 1 then contradicts.
- ch 3 [low] Figure: The node is labelled 'Armature X_a' but its note reads 'X_s = 8 Ω total'. Placing the total synchronous reactance on the armature-reactance block suggests Xa = 8 Ω, which contradicts Section 1's Xs = Xa + Xl. The diagram also draws a separate leakage drop that the worked example never quantifies.
- ch 4 [high] Section 3, MMF formula variable list: The list says 'φ is load angle'. In this formula φ must be the load power-factor angle; the term sin φ and the choice of sign both depend on the power factor. A student who puts in the load angle (a few degrees) will get a wrong field current and a wrong regulation.
- ch 4 [low] Section 3, sign rule after the MMF formula: The formula already contains '+ 2 If1 If2 sin φ'. If a student treats φ as a signed power-factor angle (negative for leading) and also applies the '− for leading' rule, the sign is applied twice and the leading-power-factor result comes out wrong.
- ch 4 [low] Section 2 (also quiz Q2 answer): 'the short-circuit test gives a low-saturation Zs' can be read as 'Zs is small'. The argument needs the opposite: the SCC is measured with the machine unsaturated, so the Zs found from OCC and SCC is larger than the saturated value in service, which is why E0 and regulation come out high.
- ch 4 [low] Worked example 1, steps 5 and 6: Steps 5 and 6 take V as the reference phasor, so the components are 286.366 V and 73.901 V. The formula printed in Section 2 takes the current as reference and would give V cos φ = 184.752 V and V sin φ + I Xs = 230.94 V. The final E0 (295.748 V) and the 28.06% answer are correct, but the worked steps do not follow the printed formula, which will confuse a student checking them.
- ch 4 [low] Figure caption and aria text: The caption and aria say every branch shows the test data the method uses, but the MMF branch is noted 'field ampere-turns' and the ZPF branch 'Potier triangle', so the picture does not match its description.
- ch 5 [low] Exam traps, fourth bullet: The bullet reads "Writing Xd q." — the comparison is garbled and a student cannot tell what mistake is being warned against, even though the second sentence (Xd is the larger reactance) is correct.
- ch 6 [low] Section 3, three-lamp method: The sentence 'If the pattern is fixed and not all dark, the phase sequence is wrong or the voltage magnitudes differ' leaves out one common case: equal frequencies but a non-zero phase angle. Then the three lamps sit at the same steady brightness, not dark, and nothing drifts. A student may wrongly blame phase sequence or voltage when the real fault is the phase angle itself.
- ch 6 [low] Exam traps, fourth bullet from the top (closing at a large phase angle): 'The circulating current is limited mainly by synchronous reactance' is true only after the first cycles settle. At the instant of closing, the current is limited by the much smaller direct-axis subtransient reactance, so the real current surge is larger than a synchronous-reactance estimate suggests.
- ch 7 [high] section 1, lead sentence: The lead defines the load angle as the angle 'between the rotor field and the bus voltage'. The rotor field axis leads E0 by 90°, so the angle between the field axis and V is δ + 90°, not δ. Section 1 later defines δ correctly, but this opening sentence teaches a definition that is 90° off and a student may carry it into the exam.
- ch 7 [low] section 3 and figure caption: 'Ps becomes zero a little below 90°' and 'the salient curve peaks a little before 90°' understate the shift. With Xd = 1 pu and Xq = 0.6 pu, Ps = cos δ + 0.6667 cos 2δ is zero at δ ≈ 65°, and the plotted curve does peak at about 65°, so the text and the figure a student reads disagree.
- ch 7 [low] quiz Q2 answer: At δ = 0 we have E0 = V, so the current is exactly zero; saying it 'has no real component delivered to the bus' suggests a current flows but is wholly reactive, which is a different condition.
- ch 8 [high] Lead: "A synchronous motor spins at exactly the supply frequency" mixes speed with frequency and gives wrong units. The rotor speed equals the synchronous speed 120f/P, which is only proportional to the supply frequency; it does not equal the frequency.
- ch 8 [high] Quiz Q3: The data contradicts itself. On a 400 V three-phase supply, 8 A at unity power factor means P = √3 × 400 × 8 = 5543 W ≈ 5.54 kW, not the stated 5 kW constant load. A student who checks this will get confused, and the model answer itself uses the in-phase current 7.22 A, not 8 A.
- ch 8 [low] Section 2 opening: "Every method has the same goal: get the rotor to about 95% of Ns" is not true of variable-frequency starting, which is listed in the same section and starts the rotor synchronously from near zero frequency, never passing through 95% of a fixed Ns.
- ch 8 [low] Section 2, damper winding: Missing practical point. During the induction-motor start the DC field winding has a large alternating voltage induced in it, so it must be closed through a discharge resistance and not left open.
- ch 8 [low] Section 1: Slip s is used ("the slip s is small") without being defined, and in a synchronous motor running in step the steady-state slip is exactly zero, so "small" needs care.
- ch 8 [low] Section 3: Two notation slips: the formula uses I_L (line current) but the next line writes Ia = P/(√3 V_L cos φ) without saying that for the usual star-connected armature the line current equals the armature current; and the symbol E_b appears as "internal EMF" without being named as the excitation (back) EMF per phase.
- ch 9 [high] Section 1, swing equation and natural frequency: Psyn is defined as dP/dδ in W/rad, but the equation J d²Δδ/dt² + D dΔδ/dt + Psyn Δδ = 0 mixes torque (J and D terms) with power (Psyn term). The natural frequency ωn = √(Psyn/J) and damping ratio ζ = D/(2√(PsynJ)) are dimensionally wrong with Psyn in W/rad.
- ch 9 [high] Section 1 first paragraph and Exam traps fourth bullet: The statement 'The rotor pole axis lags the rotating stator field by the load angle δ' is only true for a synchronous motor. For a synchronous generator the rotor pole axis leads the stator field.
- ch 9 [low] Section 3, after the table: The text says a heavy flywheel lowers ωn so the swing is slower, but increasing J also lowers the damping ratio ζ, so the oscillation may persist longer. The flywheel's main role is to smooth the pulsating load torque.
