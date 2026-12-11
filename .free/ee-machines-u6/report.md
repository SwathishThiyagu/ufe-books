# ee-machines-u6: free-model run

- Book: `books/eee/ee-machines/ee-machines-u6.html`
- Status: ok
- Model calls so far: 35 (168,329 tokens in, 342,011 out), 10.5 minutes

## Checker

```
ee-machines-u6.html: 6 chapters, 12176 words, 7 figures, 140 KB
OK
```

## For the reviewer

- chapter 6: the figure cannot be drawn: tree is too wide (5 leaves); use fewer leaves or shorter labels

## Reviewer notes (after any revision)

- ch 1 [high] Figure (torque against slip): The plotted forward-field curve 2/(s+0.2) is largest at s = 0 and falls steadily. That is physically wrong: the forward-field torque must be zero when the rotor turns at synchronous speed (s = 0), rise to a peak near small slip, and then fall. As drawn, the resultant torque at s = 0 is about 9 per unit, which would mean the motor keeps accelerating past synchronous speed. A student learns the wrong shape of the torque-slip curve.
- ch 1 [high] Quiz Q4 answer: The answer text is broken: "If s  1 the backward field is stronger." The comparison sign and the first half of the sentence are lost, so the answer makes no sense and the reasoning step the examiner wants is missing.
- ch 1 [low] Figure (torque against slip): The y-axis minimum is −6, but the resultant curve reaches about −9.1 per unit at s = 2, so the curve is cut off at the bottom of the plot.
- ch 1 [low] Figure (torque against slip): Both field curves are drawn positive, but the resultant is drawn as forward minus backward. A student adding the two visible curves will not get the third curve.
- ch 1 [low] Section 4, last paragraph: "The forward group is dominated by jXm/2" and "the backward group is shunted" are too vague to show why the forward field wins at normal running speed.
- ch 2 [low] Section 2, microstepping: "Each microstep has less torque" can be read as the motor producing less torque overall in microstepping. What falls is only the incremental torque available per microstep; holding torque with the same phase current is almost unchanged. "The rotor can rest between teeth" is also loose wording.
- ch 2 [low] Section 3 and Quiz Q5: The two curves are described on different axes: pull-in as a limit on step rate for a given load, pull-out as a limit on torque at a given step rate. A student comparing the two answers has to invert one of them mentally.
- ch 2 [low] Figure (half-step sequence table) and its caption: The marks key is the cell value '1', so every energised cell is accented. The caption singles out column 2 as the added half-step state, but the figure does not visually distinguish the two-phase states (columns 2, 4, 6, 8) from the one-phase states.
- ch 2 [low] Section 2 (half-step) and Worked example 1(b): The general count for half-step mode, steps per revolution = 2 m Nr, is never given, so the worked example halves the angle without linking it back to the formula from Section 1.
- ch 2 [low] Section 1, Section 3 and Exam trap 4: Detent torque is defined in full three times (Section 1 under PM, Section 3 under holding torque, trap 4), which wastes space in a revision chapter.
- ch 3 [high] Section 1, the paragraph deriving T = ½ i² dL/dθ: "At constant current, any fall in stored energy appears as mechanical work" is wrong. At constant current the stored energy W = ½ L i² rises as the rotor turns towards the aligned position, because L rises. Nothing falls, so the stated reason for the formula contradicts the physics, even though the final expression happens to come out right.
- ch 3 [high] Quiz Q8 answer: "forces the current along the d-axis, giving a steady torque" is wrong. Current purely on the d-axis of a SynRM produces no torque, because torque is proportional to (Ld − Lq) id iq and iq would be zero.
- ch 3 [high] Exam traps, third bullet (switched vs synchronous reluctance): "The first has a salient solid rotor with no winding" is wrong and contradicts Section 2 of the same chapter, which correctly says the rotor is a stack of laminated steel sheets. A solid rotor would give large eddy currents and losses.
- ch 3 [low] Section 3, SynRM paragraph: "the current must be held in step with the rotor and fed mainly along the d-axis" is imprecise in the same way as Q8. Without a q-axis component no torque is produced; the d-axis current is large, but not the whole current.
- ch 3 [low] Section 1, aligned and unaligned positions: The angles 0° (unaligned) and 45° (aligned) are stated as if they were general, but they hold only for the 6/4 machine, where one rotor pole pitch is 90° mechanical. A student looking at an 8/6 machine would use 30°.
- ch 3 [low] Section 2, bullet on pole numbers: "the rotor pole pitch must not equal the stator pole pitch, or the rotor could sit at several equally good positions" gives the wrong reason. If Nr = Ns, every rotor pole aligns at the same instant, so the machine produces no net torque at all; it is not a matter of several equally good positions.
- ch 3 [low] Quiz Q4 answer: "It applies a unipolar voltage, so the phase current flows in one direction" mixes up voltage and current. During demagnetisation the half-bridge applies the negative of the DC link voltage across the winding; it is the current that stays unipolar.
- ch 3 [low] Figure spec and caption: The y-axis is set to min 0, but the plotted torque curve goes down to −1 after 45°. The negative half of the curve — the braking region the caption and the text make a point of — is therefore cut off and invisible.
- ch 4 [high] Section 3, the paragraph on kt and ke: The paragraph contradicts itself and the chapter's own numbers. It first says kt and ke are 'numerically equal when both use the same convention', then says the per-phase convention gives kt = 2 ke (which is what the worked example uses), and finally says 'the equality breaks the moment you use line-to-line volts'. For this two-phases-on BLDC the line-to-line constant is exactly 2 ke per phase, so kt = 2 ke equals the line-to-line ke — line-to-line is the case where the equality holds, not where it breaks. A student cannot tell which statement to trust.
- ch 4 [low] Section 1, first paragraph on magnets: 0.4 T is the remanence of ferrite, not the air-gap flux density. The air-gap value is lower than remanence because of the gap, leakage and the load line.
- ch 4 [low] Figure spec versus Section 2 text: Section 2 says the trapezoidal EMF is 'almost flat for 120 electrical degrees', but the plotted expression max(-1, min(1, 3*sin(pi*x/180))) saturates where 3 sin θ ≥ 1, that is from about 19.5° to 160.5° — a flat top of about 141 electrical degrees, so the picture does not show the 120° the text promises.
- ch 5 [low] Figure (Starting sequence): The dashed 'overload' edge returns to the cage-run node whose note reads 'slip 0.04, 2 Hz'. That slip belongs to the 24 N·m load of the worked example. If the rotor falls out of step because the load went above pull-out, the new load is larger and the induction-run slip is larger than 0.04. Also the linear relation T = 600 s holds only near synchronism, so the fallback slip cannot be read from it. A student may read 0.04 as the universal fallback slip.
- ch 5 [low] Section 2, third bullet, and Exam traps: The chapter gives the cage only a starting job. In a synchronous machine the same damper winding also damps the slow speed oscillations (hunting) that follow a sudden load change, once the rotor is in step. Omitting it leaves a standard exam point uncovered.
- ch 5 [low] Section 3, first paragraph: A synchronous condenser is, by the standard definition, a synchronous machine run idle solely to supply reactive power. Saying this loaded motor 'can act like a synchronous condenser' is loose and can confuse the definition.
- ch 5 [low] Quiz Q4: The answer says the alternating torque at standstill means 'the machine may draw heavy current'. The heavy current at standstill comes from the cage and the low stator impedance, not from the DC field; linking the two suggests the field causes the current.
- ch 6 [high] Exam traps, bullet 1: The direction of the error is reversed. Q is proportional to ns, so plugging 1500 (rpm) into Q = C0 D² L ns instead of 25 rev/s gives an answer 60 times too large, not 60 times too small.
- ch 6 [low] Section 3, EMF line: The clause 'because 4.44 = 4 × 1.11 and 1.11 is the form factor' explains where 4.44 comes from, but it is attached to the step from 4.44 f Φ T_ph Kws to 2.22 ns Bav π D L T_ph Kws, which actually needs two other substitutions. A student can read it as the reason for the 2.22.
- ch 6 [low] Section 3 (DC equation) and Quiz Q4: 'A DC machine has a rectangular EMF' is loose. The EMF induced in the armature conductors is alternating; what the design derivation assumes is a rectangular (flat-topped) gap flux-density distribution over the pole arc, so the coil EMF is flat-topped and its form factor is 1. As written, a student may think the actual conductor EMF is rectangular.
- ch 6 [low] Insulation table, Section 4: The column heading 'Limit (°C)' does not say what the number is. Students often confuse total hot-spot temperature with temperature rise above ambient.
- ch 6 [low] Quiz Q7: 'A smaller bore means less slot area for the same current loading' is muddled. At the same ac, the copper area needed scales with the bore periphery, so less slot area is expected, not an extra problem; the real penalty at double speed is higher current density because the core length is shorter and the same loss sits in about half the volume and cooling surface.
