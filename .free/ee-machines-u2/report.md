# ee-machines-u2: free-model run

- Book: `books/eee/ee-machines/ee-machines-u2.html`
- Status: ok
- Model calls so far: 29 (114,514 tokens in, 284,508 out), 7.0 minutes

## Checker

```
ee-machines-u2.html: 8 chapters, 15882 words, 9 figures, 161 KB
OK
```

## For the reviewer

- chapter 7: the figure cannot be drawn: note "plug, dynamic, regen" runs off the right edge; shorten it
- chapter 7: the figure could not be drawn; a plain box diagram stands in for it

## Reviewer notes (after any revision)

- ch 1 [low] Section 1 (output equation): The symbol P is used for output power in D²L = P/(C₀ B_av a_c N), but P means number of poles in the same chapter (f = PN/120). A student reading quickly will plug a pole count into the sizing formula.
- ch 1 [low] Section 1 (output equation): C₀ is described only as 'a unit constant'. It is not a universal number; it depends on the number of parallel armature paths A (lap: A = P, wave: A = 2). Without this the equation cannot be used, and the definition is not what design texts give.
- ch 1 [low] Section 1 (output equation placement): The output equation sits in the middle of the construction description, before D, L, a_c and B_av have any meaning, and is never used again. Nothing in the construction discussion needs it.
- ch 1 [low] Figure (DC machine energy path): The diagram starts from a single block labelled 'Electrical input', which is true only in motor mode. In generator mode the input is shaft torque from a prime mover, so the block chain contradicts the caption and the lead.
- ch 2 [low] Section 2, first paragraph: The sentence 'Each brush pair collects current from one pair of poles, so a P-pole machine has P parallel paths' is loose and a student can misread it. It suggests a brush pair is tied to a pole pair, which is not the reason A = P.
- ch 2 [low] Section 1, wave winding pitch: The text says only that y_c 'is chosen so the winding closes after one circuit'. The standard condition that makes this true, and the arithmetic a student needs for winding design sums, is missing.
- ch 2 [low] Section 1, back pitch sentence: 'A full-pitch coil spans one pole pitch; a short-pitch coil spans less' leaves the impression that a coil can never span more than a pole pitch.
- ch 2 [low] Exam traps, first bullet: The trap 'Using A = 2 for lap because there are two brushes' is confusing, because a 2-pole lap machine genuinely does have A = 2, and every coil has two sides.
- ch 3 [high] Section 1, final paragraph ('The commutator adds the coil EMFs … average terminal EMF, not a peak'): E in the EMF equation is the average EMF generated inside the armature, not the terminal voltage. Section 3 of this same chapter writes V = E − IaRa for a generator, so calling E the 'terminal EMF' contradicts the chapter's own circuit equation and will make students set E = V in generator problems. The stated reason is also loose: the average comes from averaging the conductor EMFs over a revolution (and the commutator keeping them additive along a path), not from the commutator alone.
- ch 4 [high] Section 2, the AT/pole formula: The formula AT/pole = (Z × I_a)/(2P) uses the total armature current I_a directly. It ignores the number of parallel paths A, so it overstates the MMF by a factor of A (6 in the worked example, 4 in Q5). The armature MMF depends on the current per conductor, I_c = I_a/A, not on the total armature current: with A = P for lap, only I_a/P flows in each conductor. As written, a 6-pole 120 A machine would give an armature MMF larger than the whole field MMF, which no real machine shows.
- ch 4 [high] Worked example 1: Step 4 gives 6000 AT/pole, which follows from the wrong formula. Step 1 correctly works out A = P = 6 but A is never used. With I_c = 120/6 = 20 A the MMF is 600 × 20 / (2 × 6) = 1000 AT/pole, six times smaller than the answer printed.
- ch 4 [high] Quiz Q5: The answer 5000 AT/pole repeats the formula error. For 4-pole lap, A = 4, so the current per conductor is 100/4 = 25 A, not 100 A.
- ch 4 [low] Section 1, paragraph 4: "Flux density rises at the trailing tip and falls at the leading tip" is true for a generator only. In a motor the pattern swings the other way, so the flux rises at the leading tip. Stated in a general paragraph, it contradicts the next sentence about the motor.
- ch 4 [low] Section 2, first line: "It rises in step with load current until the iron saturates" mixes two things. The armature MMF per pole is exactly proportional to armature current at every load; it is the change in flux, and hence the strength of the effect, that stops growing once the iron saturates.
- ch 4 [low] Section 2, compensating winding bullet: "The armature MMF is cancelled locally, in the interpolar zone as well" is not correct. Compensating conductors sit in the pole shoes and cancel the armature MMF under the poles. They cannot cancel it at the interpolar (commutating) axis, where the armature MMF peaks and where no pole shoe exists. That is exactly why interpoles are still needed.
- ch 4 [low] Section 3, reactance voltage paragraph: "The current is forced to change faster than the flux can follow, so a reactance voltage appears" is confusing. The reactance voltage is not a second, mysterious EMF. It is simply the inductive drop L di/dt needed to change the coil current, and it must be supplied by an induced EMF in the coil.
- ch 4 [low] Lead: "Both are cured the same way — by adding ampere-turns exactly where the trouble sits" ignores two of the cures in the chapter: shifting the brushes and using carbon brushes with contact resistance. Neither adds ampere-turns, so a student meets a contradiction by Section 2.
- ch 4 [low] Exam traps, last trap: The trap warns only about conductors versus turns. The trap students actually fall into with this formula is forgetting the parallel paths A, which is the larger error by far.
- ch 5 [low] Section 2: The text says 'Follow it in four steps', but the bullet list then runs to eight bullets: the last four are conditions for build-up, not steps of the feedback loop. A student reading quickly will take them as steps 5 to 8.
- ch 5 [low] Section 1: 'shunt, series and compound machines are self-excited, and some syllabi use that name for all three' repeats the same idea and reads as if the three names might not all be self-excited, which confuses the definition.
- ch 5 [low] Section 4: The equalising-busbar point does not say that it applies to cumulative compound generators run in parallel. A student may think differential compound machines can also be paralleled with a busbar.
- ch 6 [low] Figure: The series curve is drawn as 1200/(√T + 1), so at zero torque it shows 1200 rpm — lower than the shunt motor's 1800 rpm. A real series motor's no-load speed heads towards infinity (T ∝ I², φ ∝ I, so N ∝ 1/√T), which is exactly the runaway danger the text and Q4 describe. As drawn, a student concludes the series motor is always slower than the shunt motor.
- ch 6 [low] Section 1 and Figure/plot: The chapter says 'In a shunt motor the line current is I_L = I_a + I_f' and that a PMDC motor behaves like a shunt motor, but it never says that a PMDC motor has no field winding, so there is no field current and I_L = I_a. A student can carry the I_L − I_f correction into a PMDC problem where it does not apply.
- ch 6 [low] Worked example 1 and quiz Q6: The constant 9.55 appears without explanation, and N in rpm is used at the same time. Students mix rpm and rad/s and get answers off by 9.55.
- ch 7 [low] Section 2, speed control (after the speed equation): The same symbol k is used for the EMF constant with speed in rpm (Eb = kΦN) and for the torque constant (T = kΦIa, T in N·m). These two constants are not equal: with N in rpm, Eb = kΦN gives T = (60/2π)kΦIa ≈ 9.55 kΦIa. As written, a student who takes k from Section 1 and puts it into T = kΦIa gets a torque about 9.55 times too small (or compares the two formulas as if k were one number).
- ch 7 [low] Section 1, why a starter is needed: "Then Ia = V/(Ra + Rext)" is written as if it holds all the time. It is true only at standstill, where Eb = 0. Once the motor turns, the back EMF must be subtracted, and using V/(Ra + Rext) mid-run gives too large a current.
- ch 7 [low] Section 3, dynamic braking: The text says to open the armature supply and connect Rb across the armature, but does not say that the field must stay connected to the supply. A student who opens the whole supply loses the flux, so Eb = kΦN falls to zero and no braking torque appears.
- ch 8 [high] Section 1 vs Section 3 formula, Worked example 1 steps 5 and 8, Figure labels, Q3, Exam trap 3: The chapter uses two different meanings for P_const. Section 1 (and Q1, Q6) says the constant losses include the shunt field copper loss, and the peak-efficiency rule I_a²R_a = P_const only holds with that meaning. But Section 3 computes P_const = V I_L0 − V I_f − I_a0²R_a, and Worked example step 5 computes 500 − 220 − 8 = 272 W, and Q3 gives 546.4 W, and the figure calls 272 W 'constant' — all of these leave the field copper out. With the example's numbers the two meanings give different peak-load points: 272 W gives I_a² × 0.5 = 272, I_a ≈ 23.3 A, while the true peak (field copper included) is at 492 W, I_a ≈ 31.4 A. Exam trap 3 makes it worse: it says field copper 'is already inside P_const' but then tells the student to subtract it at no load and add it at load, which is the opposite convention.
- ch 8 [high] Beyond: IEEE 115 is the guide for test procedures for synchronous machines. The DC machine test guide is IEEE 113, so a student who searches IEEE 115 for DC loss measurement is sent to the wrong standard.
- ch 8 [low] Quiz Q7: The answer says 'The supply is cut, so no current flows'. The field is still excited during the retardation test, so field current does flow; only the armature current is zero.
- ch 8 [low] Section 3, last bullet of the prediction list: Only the motor form is given ('output = V I_L − total loss'). Swinburne's test is used just as often to predict generator efficiency, and the lead claims it predicts efficiency at any current, so the generator case is left unexplained.
