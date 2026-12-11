# ee-psys-u5: free-model run

- Book: `books/eee/ee-psys/ee-psys-u5.html`
- Status: ok
- Model calls so far: 26 (96,692 tokens in, 218,597 out), 4.7 minutes

## Checker

```
ee-psys-u5.html: 8 chapters, 15291 words, 9 figures, 157 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [low] Section 2, table: The 'Governor / ALFC' row gives 'Seconds; tens of seconds to a minute for secondary'. Secondary response is AGC, which already has its own row, so the row mixes the primary governor with the secondary loop. Calling the governor loop ALFC also clashes with Section 2's use of ALFC for the whole MW/frequency loop, while the table keeps AGC in a separate row.
- ch 1 [low] Section 3, damping constant D: 'per unit MW per per unit Hz' is garbled and a student cannot tell what per unit means here.
- ch 1 [low] Section 3, operating bands: Voltage bands are given as concrete numbers (380–420 kV, 10.45–11.55 kV) but the frequency band the section is supposedly about is left as 'a narrow band around 50 Hz'. A student revising from this page has no number for frequency.
- ch 2 [high] Section 3, closing sentence: "A unit with smaller R is stiffer and takes more of the load step" is misleading and contradicts the chapter's own worked example. In that example Unit B has the smaller droop (3% vs 4%) yet picks up less load (23.5 MW vs 26.5 MW), because sharing depends on the MW/Hz slope K = Prated/(R f0), not on R alone.
- ch 2 [low] Worked example 1, steps 4–6: The frequency drop is rounded to 0.176 Hz, but the MW shares are computed with the unrounded 0.1765 Hz (150 × 0.176 = 26.4, not 26.5). The numbers agree in the final answer but the intermediate rounding is inconsistent.
- ch 2 [low] Quiz Q6: A 500 MVA unit is converted straight into MW/Hz, which silently assumes unity power factor, and the answer label drops the MVA basis given in the question.
- ch 2 [low] Section 2, all three transfer-function formulas: The Laplace variable s is never defined, and no typical value is given for the turbine time constant Tt, so a student cannot check a numerical answer.
- ch 3 [high] Section 3, dynamic response: The sentence "If ζ n)." is broken text, so the condition on damping ratio that decides whether the response oscillates or not is lost. A student reading on a phone sees an incomplete statement right after the ζ formula.
- ch 3 [high] Section 2, static gain and frequency bias: "A 1 pu load step needs β pu of generation to hold frequency" is wrong. To hold frequency after a 1 pu load step the area needs 1 pu of extra generation; β is the load change that causes a 1 pu frequency deviation.
- ch 3 [low] Section 3, PI controller: Kp and Ki are said to be "both in pu". Kp is dimensionless (pu output per pu error), but Ki carries per second because it multiplies the integral of the error.
- ch 3 [low] Exam traps, PI trap: "Thinking PI changes the transient gain to zero" does not say anything clear; the intended mistake is expecting the integrator to remove the transient error as well as the steady-state error.
- ch 4 [low] Section 1 and the figure (blocks spec): The tie-line block is fed by Δf1 alone, and the figure caption says area 1's frequency deviation feeds the tie-line flow. Tie power follows the angle difference, so it depends on both areas: Δδ12 = 2π∫(Δf1 − Δf2)dt. A student redrawing this block would model the tie as driven by one area only.
- ch 4 [low] Figure (blocks spec), edge int → load: The integral controller's output ΔP_ref1 is fed back into the node labelled 'Area 1 load, 100 MW'. Secondary control changes the generator set point, not the load. The fixed '100 MW' note also has no meaning in the diagram.
- ch 4 [low] Section 3, paragraph on equal β: 'Each area supplies half' is not exact. Only the tie flow is half the step. Each area's generation rises by (1/R)·ΔPD1/(2β), and the rest of the step comes from reduced load damping. In worked example 1, the tie flow is 50 MW but area 2's generation rises only about 48 MW, the other 2 MW coming from its load damping.
- ch 4 [low] Section 3, opening of the static result: 'Take a load step ΔPD1 in area 1, no secondary control, and Bi = βi' suggests B affects the steady results, but with no secondary control B plays no part in Δf or ΔP12. B = β only fixes the ACE values quoted later in the section.
- ch 5 [high] Quiz Q8: The mechanism given for why ΔPc falls back to zero is wrong. An integrator does not unwind when its input merely falls to zero; it holds its output. As the new base points are added, total generation exceeds load, frequency goes above 50 Hz and ACE becomes positive, and only then does the integrator drive ΔPc back down. The answer as written ('the ACE falls ... so the integrator output decreases') would leave a student thinking an integrator resets itself when its input vanishes.
- ch 5 [low] Section 1: The sign of B is not fixed. The formula ACE = ΔPtie + BΔf with Δf positive above 50 Hz and ΔPc = -KI∫ACEdt only works if B is taken positive (B = D + 1/R). Many textbooks write the same formula with B negative, so a student meeting both forms will be confused.
- ch 5 [low] Section 2 and Exam trap 1: 'It only redistributes the same total MW' and 'only the ACE loop changes total generation' overstate the case. Economic dispatch does raise total generation when the load forecast changes (the worked example itself resets base points for 540 MW). What ED cannot do is react to the frequency error.
- ch 5 [low] Section 2: The equal-incremental-cost condition is stated without the limit caveat. Units sitting at their minimum or maximum output do not take part at λ; only the marginal units do.
- ch 6 [high] Quiz Q7: The premise is inverted. Reactive power is hard to ship over long distances because X is much larger than R (high X/R), not low X/R. A line with low X/R has relatively more resistance, which makes the voltage/Q coupling weaker, so if anything Q transport is easier. As written, a student is asked to justify a false statement, and the supplied answer quietly switches to arguing about high X/R and then talks about real power, which does not answer the question.
- ch 6 [low] Section 3, bus balance formula: The formula is written as an identity equal to zero, and the next sentence then speaks of a 'leftover' Qgen minus Qload minus Qloss that fixes the voltage. Read together the two sentences contradict each other: if the sum is zero there is no leftover. The student cannot see that the equality holds only at the final solution voltage.
- ch 7 [high] Quiz Q8: The answer claims static excitation has "no commutator or brush gear to maintain". A static (thyristor) system removes the rotating exciter and its commutator, but its DC output still has to reach the rotor field through slip rings and brushes on the main machine, so brush gear still exists and still needs maintenance. A student would write this in the exam and lose marks.
- ch 7 [low] Section 1, voltage equation: Vt = Ef − jXdIa is written as if it were exact, but it already assumes armature resistance is neglected. A student may apply it to a small machine where Ra is not negligible and get a wrong magnitude.
- ch 7 [low] Section 2, static excitation bullet: The bullet calls static excitation the fastest but does not say that it draws its power from the generator terminals, so its ability to force the field collapses exactly when a close-in fault pulls the terminals down. This is the standard drawback taught with this type.
- ch 7 [low] Figure and edges: The node labelled "Amplifier and exciter" carries the note "gain KA", but Section 2 defines the exciter as a separate block with gain KE. The summing junction also shows no negative sign on the feedback edge, so the figure does not match the text.
- ch 8 [high] Lead paragraph: The lead says all four devices 'do the same job — add or absorb reactive power at a bus'. An OLTC cannot add or absorb reactive power; it only changes the turns ratio. This contradicts Section 1, which correctly calls the tap 'simply a ratio', and it leaves students with a wrong mental model of the tap changer.
- ch 8 [low] Lead vs Section 2: The lead promises four devices, but Section 2 also teaches series compensation, a fifth device that works on the line, not at the bus. A reader may think series compensation is one of the four.
- ch 8 [low] Section 3, STATCOM paragraph: 'The converter can hold V_c at any value' is too literal. V_c is limited by the DC-bus voltage, so rated current is held only down to some fraction of nominal bus voltage, not literally to zero.
- ch 8 [low] Exam trap 4: The trap states plainly that the SVC's current limit falls with voltage (Q ∝ V²), but does not say this applies only at the SVC's limits. Inside the control range the SVC holds the bus voltage, and its Q is set by the network, not by V².
