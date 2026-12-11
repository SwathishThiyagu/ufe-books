# ee-psys-u3: free-model run

- Book: `books/eee/ee-psys/ee-psys-u3.html`
- Status: ok
- Model calls so far: 27 (105,893 tokens in, 246,988 out), 4.8 minutes

## Checker

```
ee-psys-u3.html: 8 chapters, 13936 words, 9 figures, 149 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [low] Section 2, sentence on making duty: The line 'For breaker making duty, use I″' is read by students as: making current = 43.74 kA for the worked example. Making duty is a peak value and includes the DC offset, so it is roughly 1.8√2 × I″ (about 2.5 × I″). Using the rms I″ directly understates the duty badly.
- ch 1 [low] Section 2, current formula: The three-term formula uses one symbol E in all three terms, but the text just before it says to use E″ behind Xd″ for the first cycles. That mixes two notations, and the single-E form is only true when E″ = E′ = E, which needs the machine to be on no-load before the fault.
- ch 1 [low] Quiz Q5: The question asks for the one winding that makes Xd″ small; the answer names the damper winding 'along with the field winding'. The field winding is what sets Xd′, not Xd″, so the answer contradicts the chapter's own explanation and Q2.
- ch 1 [low] Section 2, sentence on syllabi naming: 'Some syllabi call this dynamic behaviour of a synchronous machine under no-load' is unclear. The point is the assumption that the machine was on no-load before the fault; as written it reads like the machine stays unloaded during the fault.
- ch 1 [low] Section 1, damper winding description: 'A set of short-circuited bars in the pole faces' fits salient-pole (hydro) rotors only. Cylindrical-rotor (turbo) machines have the damper bars in slots in the rotor body, under the wedges.
- ch 1 [low] Section 2, time constants: The chapter does not say whether Td′ and Td″ are the short-circuit or open-circuit time constants. Data sheets usually quote the open-circuit ones (Td0′ is several seconds), so a student comparing the chapter with a data sheet will think one of them is wrong.
- ch 2 [low] Section 2, first sentence: The stated starting value of the dc term drops the minus sign that the formula in Section 1 carries. The formula has −sin(α − φ), but the text says the dc term begins at +√2 I″ sin(α − φ). At α = 0, φ = 90° this gives −√2 I″ instead of the +√2 I″ the chapter then uses, so a careful student sees a contradiction between the two sections.
- ch 2 [low] Section 1, closing sentence: "so i(0) = 0, the same as before the fault" quietly assumes the circuit carried no current before the short circuit. The derivation only sets the current equal to zero at t = 0 because pre-fault load current is neglected; a student may read it as a general statement that current before a fault is always zero.
- ch 2 [low] Worked example 1, question and answer: The value at t = 0.01 s is called "the first current peak", but the true maximum of the total current falls slightly before 10 ms, where the decaying dc term is a little larger (about 25.73 kA near 9.8 ms in the figure, against 25.72 kA at exactly 10 ms). The arithmetic is right; the naming is slightly loose.
- ch 2 [low] Beyond: "roughly 1.8 to 2.6" mixes two different ratios. IEC standard making current is 2.5 times the rms symmetrical breaking current at 50 Hz and 2.6 at 60 Hz. The figure 1.8 is the peak factor, the ratio of the offset peak to the symmetrical peak, not a multiple of the rms breaking current.
- ch 3 [high] Section 2: The claim 'Zik is positive in a passive network, so Vi is below Vi0' is wrong. Driving-point (diagonal) impedances of a passive network have positive real part, but transfer impedances Zik can be negative (in magnitude and even in real part) in meshed networks. For a bolted fault, Vi = Vi0 − Zik If, so with negative Zik the healthy bus voltage rises above its prefault value — a real effect that students must not be told is impossible.
- ch 3 [low] Section 1 formula note: Calling Vk0 'the prefault phase-to-neutral voltage in pu' invites confusion. In per unit, with base MVA three-phase and base kV line-to-line, phase and line quantities have the same numerical value, so a student may think the pu number differs for phase and line.
- ch 3 [low] Quiz Q4 answer: The reason given ('because Z13 is larger than Z12') is incomplete: the sag is Zik times If, and If is smaller for the bus-3 fault. Z13 alone does not decide the comparison.
- ch 3 [low] Section 3, bullet 2: The list 'Use subtransient reactances for first-cycle duty, transformer leakage, and line series reactance' reads as if subtransient reactance were wanted for transformers and lines. Only machines have subtransient reactance.
- ch 3 [low] Quiz Q7 answer: 'If a current-limiting reactor increases Zkk' is ambiguous: a reactor in the fault branch does not change the network Zkk or Zik; a reactor inside the network changes both. The hedge 'provided Zik is unchanged' hides this.
- ch 3 [low] Lead, Section 1 and Q6: 'Only the positive-sequence network is needed because a three-phase fault is balanced' appears three times in the same words.
- ch 4 [high] Section 1, last paragraph (and repeated in Quiz Q2 answer): The claim that 'a resistor of the same ohms would limit the fault equally' is technically false. Reactance adds arithmetically to the source reactance, while resistance adds in quadrature, so an equal resistance limits the fault less. With Xs = 0.242 Ω, a 0.5 Ω resistor gives |Z| = √(0.242² + 0.5²) = 0.5555 Ω and 11.4 kA, not 8.56 kA. A student will carry away a wrong number.
- ch 4 [low] Quiz Q2 answer: The answer repeats the same 'same amount for the same ohms' simplification, which contradicts the corrected physics of Section 1.
- ch 4 [low] Section 3, voltage regulation paragraph: The drop across the reactor is I X sin φ, but the example multiplies the full 200 A by the full 0.5 Ω to get 100 V. That is the drop only when sin φ = 1, so it contradicts the earlier sentence that the drop nearly vanishes at unity power factor.
- ch 4 [low] Quiz Q3: A 5 Ω reactor at 33 kV on a 1000 MVA base is 5/1.089 × 100 = 459% reactance. The chapter itself says real reactors go to about 50% at most, so the numbers are unrealistic even though the arithmetic is right.
- ch 4 [low] Worked example 1, output block: The output lines give bare numbers with no units, so a student cannot tell which is kA and which is MVA.
- ch 5 [low] Section 1, the making-current formula: The formula I_ma ≥ 2.5 × I_br is written with Ibr described only as 'rms symmetrical breaking current', but the worked example substitutes the fault current (22 kA) while the standard relation uses the breaker's rated breaking current. A student cannot tell which one to put in.
- ch 5 [low] Section 2: 'Rated short-time withstand current is not the breaking current' can mislead. In the IEC/IS switchgear standards the rated short-time withstand current has the same numerical value as the rated short-circuit breaking current; only the duty (thermal, for a stated time) is different.
- ch 5 [low] Lead vs Section 1: The lead says the voltage rating 'must exceed the system voltage' (strictly greater), while Section 1 correctly says Vr ≥ system voltage. A student may think an 11 kV breaker on an 11 kV system is not allowed.
- ch 5 [low] Section 1 first bullet and Section 2: The definition of short-time withstand current appears twice, so the chapter reads as if it is two topics. The first bullet also drops the 'must be ≥ fault current' point that Section 2 adds.
- ch 5 [low] Section 2, last two sentences: 'Only a few universities teach this calculation of breaker ratings' is filler and reads as a claim about syllabi rather than about the subject.
- ch 5 [low] Quiz Q1: The answer 'The peak current a breaker can close and latch' leaves out two parts of the standard definition: the peak is of the current it can close onto at rated voltage, in a prescribed duty cycle.
- ch 5 [low] Quiz Q4: The answer jumps to 'may exceed 55 kA' without showing where 55 kA comes from, and 22 kA is not a standard rating, which a student may not notice.
- ch 6 [low] Lead: It says 'Each set is a normal three-phase set'. The zero sequence set has three equal phasors with zero phase displacement, so it is not a 120°-displaced three-phase set. A student may think the definition contradicts Section 1, which correctly says V0 has no phase shift.
- ch 6 [low] Figure: The block chain goes from 'Sequence networks' straight to 'Phase voltages', so the diagram looks as if the sequence network outputs are the phase voltages. The recombination by the A matrix is silently dropped, although the aria text says 'recombine'.
- ch 7 [high] Section 1, first paragraph: The prefault current is written as I1 = E/Z1. Before the fault an unloaded machine carries no current at all, and a loaded machine carries I1 = (E − V)/Z1 where V is the terminal voltage. E/Z1 is the fault current that appears only after the fault, when the fault point is driven to zero voltage. A student will read E/Z1 as a 5 pu prefault current in worked example 1.
- ch 7 [high] Section 3, LLG bullet: 'The parallel value is smaller than either impedance, so I1 here is larger than the series value in an LG fault. A double line-to-ground fault is the worst case for breaker rating on a solidly grounded machine.': The first sentence is right, but the second does not follow and is contradicted by this chapter's own numbers. A breaker sees phase current, not I1. For X1 = X2 = 0.20 pu and X0 = 0.10 pu, the LG faulted phase carries 6.0 pu while the LLG phase currents are only about 5.73 pu, so the LG fault is the worse case here.
- ch 7 [high] Quiz Q7: The answer concludes that LLG is more severe because I1 is larger, which confuses sequence current with phase current. The chapter's own generator gives LG phase current 6.0 pu and LLG phase currents about 5.7 pu, so the stated conclusion fails for exactly the machine used in the chapter.
- ch 7 [low] Section 1, step list and paragraph after it: 'each closed through its own neutral' and 'the fault is the only place they touch' are unclear. All three networks are connected to the reference bus at all times; only the fault point joins them to each other, and the neutral impedance is not a separate closure for each network.
- ch 7 [low] Exam traps, fourth trap (LL fault |Ib| = √3 I1): 'The 180° between I1 and I2 turns the sum into a √3' is loose. A 180° difference between I1 and I2 alone would give 3I1 or 0, not √3 I1. The √3 comes from the a and a² factors, which leave the two contributions 60° apart.
- ch 8 [low] Section 2, first paragraph: "The voltage across the intact phase is zero" can be misread as the phase-a voltage to earth being zero, which is false; only the voltage across the break points is zero.
- ch 8 [low] Section 1, first paragraph: "Their currents add to the break current, which is zero" invites the misreading that the sequence currents themselves are zero, while the worked example gives I1 = 200 A.
- ch 8 [low] Quiz Q2: The answer gives only the current condition I0 = I1 = I2. The series connection also needs the voltage condition Va = V0 + V1 + V2 = 0, which is the loop that the three networks form.
- ch 8 [low] Worked example 1, step 3: Writing 300∠360° is correct but odd and slows a phone reader; 360° is the same angle as 0°.
- ch 8 [low] Section 2, bullet list: "Only a few universities teach this topic" already appears in the lead and is repeated as a bullet among technical effects, where it does not belong.
