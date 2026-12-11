# ec-emf-u6: free-model run

- Book: `books/ece/ec-emf/ec-emf-u6.html`
- Status: ok
- Model calls so far: 26 (123,845 tokens in, 301,665 out), 6.2 minutes

## Checker

```
ec-emf-u6.html: 9 chapters, 16529 words, 10 figures, 176 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [low] Lead, first paragraph: "UPI data links" is a forced example. UPI is a payment service; the physical link carrying it is ordinary fibre, coax or radio, so a student may think UPI is a transmission-line standard or that the ladder model applies to the payment app itself.
- ch 1 [low] Quiz Q3 (and the text of Section 1-3): Q3 asks for the phase velocity and the answer uses v = 1/√(LC), but the chapter never defines phase velocity or states this formula anywhere in the notes. A student revising only from the notes meets a new symbol and formula inside an answer.
- ch 1 [low] Figure (node 'd' label and the caption sentence below it): The labels use lowercase l in "l/dx sections" and "repeats l/dx times". On a phone the letter l reads as the digit 1, so the count looks like 1/dx.
- ch 2 [high] Section 4, sentence 'Because Z0 is real, a generator sees a pure resistance and a pulse keeps its shape.': A real characteristic impedance does not make the input impedance real for an arbitrary load. A lossless line with a mismatched load can present a reactive input impedance. The statement is only true for a matched line, and the pulse-shape claim applies to the matched incident wave.
- ch 2 [high] Exam traps, bullet 5: 'Z0 = √(L/C) is real only when R = G = 0.': Z0 is also real for a distortionless line with R/L = G/C even when R and G are not zero. The 'only when R = G = 0' claim is false and contradicts the standard distortionless-line result.
- ch 2 [high] Quiz Q7 answer: With both forward and backward waves nonzero, V(z)/I(z) cannot equal Z0 at any z. The ratio equals Z0 only when V⁻ = 0, that is, for a single forward wave. The answer's 'where the two waves combine to give that ratio' is false and contradicts Section 3.
- ch 2 [low] Worked example 1, step 6: The rounded value 10.5 rad converts to about 601.6°, not 600°. The final 600° comes from the unrounded value 10.47 rad.
- ch 3 [high] Quiz Q7, answer: The equation mixes degrees and radians: 26.57° − 4πd/λ = −180°. The term 4πd/λ is in radians, so it cannot be subtracted directly from degrees. The final number is right, but the shown step is dimensionally wrong.
- ch 3 [low] Section 1, paragraph on Γ(d): The text says the phase changes by the round trip 2d; phase is in radians, so the change is 2βd (or 2d in wavelengths/electrical length), not 2d metres.
- ch 3 [low] Figure aria: The plotted expression sqrt(1.2 + 0.8944 cos(4πx)) has a maximum at x = 0, i.e. at the load, but the aria says 'first peak just after the load'. The description contradicts the plotted data.
- ch 4 [high] Lead paragraph: The lead sets up two kinds of damage (height falls, shape spreads), then says 'A distortionless line removes both, but still loses height.' That contradicts itself: a distortionless line does not stop the height from falling. It removes the spreading only.
- ch 4 [high] Exam traps, third bullet: 'RC = LG' is not a different condition. Cross-multiplying R/L = G/C gives R·C = G·L, so RC = LG is exactly the distortionless condition written another way. A student reading this trap will believe the correct condition is wrong.
- ch 4 [high] Section 3, loading coils and their price: 'called Pupin loading, after the coils used on long telephone cables' attributes the name to the coils. Pupin loading is named after Mihajlo Pupin, who proposed such loading coils; it is not named after the coils themselves.
- ch 4 [low] Quiz Q7 answer: The reason given, 'Their L and G are already small', cuts the wrong way: small L makes R/L much larger than G/C, which is an argument that coax needs loading more, not less. The real objection is bandwidth.
- ch 6 [low] Section 1, the x = +1 sentence: 'The useful arc inside the chart is the lower part' can be misread as 'the lower half of the chart', which on a standard impedance chart is x < 0 (capacitive). The arc for x = +1 actually sits in the upper half of the chart.
- ch 6 [low] Figure: The r = 2 circle and the |Γ| = 0.447 VSWR circle are drawn with square-root expressions, so only their upper halves (V ≥ 0) appear. Both are full circles lying entirely inside |Γ| ≤ 1, and the exam traps warn that circles are circles and only constant-x curves are arcs, so the figure contradicts the text.
- ch 6 [low] Section 1 and Section 3: Chapter cross-references appear as plain numbers ('the map in 6.3', 'matching questions in 6.5') with no link, so a student reading on a phone cannot jump to them.
- ch 6 [low] Quiz Q5: The stem says the first voltage minimum is '0.15λ from the load' but never states the direction; the answer silently assumes the minimum lies toward the generator. A student who measures the other way gets the wrong sign for the phase.
- ch 7 [high] Section 1, definition of m and n under the cutoff formula: The text defines m = 1, 2, 3, ... and n = 0, 1, 2, ..., so it excludes TE₀₁ and other TE modes with m = 0, even though the chapter later uses TE₀₁. The standard indices are nonnegative integers, not both zero; TM modes require both at least 1.
- ch 7 [high] Section 1, sentence explaining why TE modes may have a zero index: It says H_z is normal to the wall. H_z is along z and is tangential to the side walls. The correct boundary condition is ∂H_z/∂n = 0 on a perfect conductor, which is why H_z itself need not vanish.
- ch 7 [low] Section 1, first sentence: "Two parallel metal plates separated by a show the key effect" is missing a word; the gap or distance is not named.
- ch 7 [low] Section 3, power-flow formula: The integral is written as ∫ E × H* over the cross-section, but it must be the normal component of E × H* integrated over the cross-sectional area to give power.
- ch 7 [low] Section 3, wall-loss attenuation sentence: "falls as f rises" is too broad. Conductor attenuation first falls above cutoff, reaches a minimum, then tends to rise at high frequency because surface resistance grows roughly as √f.
- ch 8 [low] section 3: The stated Q is on the low side for a good copper cavity: at microwave frequencies a well-made copper cavity typically reaches Q of about 10⁴, not just a few thousand. A few thousand is closer to a compact or lower-frequency cavity (or a lossy oven cavity).
- ch 8 [low] section 3 (cylindrical cavity formula): The allowed values of the axial index q are not stated for the cylindrical case, although the rectangular case does state them. A student can then invent non-existent low modes such as a TE mode with q = 0.
- ch 8 [low] worked example 1: The question has parts (a) and (b), but the steps are labelled (a), (b), (c); step 2 is really part (b)'s first answer and step 3 its second. The labels mislead a reader matching steps to parts.
- ch 9 [low] Figure spec: One stack is labelled for both lines, but the annotations 'W = 3 mm', '50.8 Ω' and 'h = 1.6 mm' hold only for the microstrip of the worked example. The same strip width with ground planes 1.6 mm apart would be a stripline of roughly 19 Ω, not 50.8 Ω, and stripline spacing is called b, not h. A student can read the 50.8 Ω as applying to stripline too.
- ch 9 [low] Section 2, last sentence: 'This chapter completes the subject by connecting line theory to real hardware' contradicts the Beyond note, where microstrip antennas and signal integrity are still to come, so the claim is overstated.
- ch 9 [low] Lead and Section 1: The same point is made twice in almost the same words: the lead says 'every phone, Wi-Fi router and radar board uses them', and Section 1 says 'every phone and Wi-Fi board uses them'.
