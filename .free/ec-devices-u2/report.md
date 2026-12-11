# ec-devices-u2: free-model run

- Book: `books/ece/ec-devices/ec-devices-u2.html`
- Status: ok
- Model calls so far: 21 (78,629 tokens in, 176,179 out), 4.4 minutes

## Checker

```
ec-devices-u2.html: 7 chapters, 12482 words, 8 figures, 141 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [low] Lead: The lead claims the conductivity idea explains 'why a contact should be ohmic'. Conductivity of the semiconductor does not decide whether a contact is ohmic; that depends on the metal-semiconductor barrier (work function, heavy doping, tunnelling). A student may think low resistivity alone makes an ohmic contact.
- ch 1 [low] Worked example 1, step 5: The line 'ρ = 1/σ = 1/10.8 S/cm = 0.09259 Ω·cm' puts the unit inside the fraction, which reads as 1 divided by 10.8 S/cm without brackets. Sloppy unit algebra in a step that is teaching unit checks.
- ch 1 [low] Quiz Q7 answer: The symbols In and Ip appear for the first time in the answer and are never defined; students may not see that the ratio of currents equals the ratio of current densities only because both carriers see the same field and the same area.
- ch 1 [low] Quiz Q3 answer: 'at high temperature intrinsic carriers add to n and p' is loose for a doped n-type sample: charge neutrality keeps n close to the donor concentration over a wide range, and it is mainly p that grows until the intrinsic regime is reached.
- ch 1 [low] Figure: The line is drawn to n = 1×10¹⁷ cm⁻³ with μn held at 1350 cm²/(V·s). At that doping, ionized-impurity scattering has already pulled μn well below 1350, so the straight line overstates σ near the right edge. The caption says μn is fixed, but a student may still read the whole line as real silicon.
- ch 2 [low] Section 1, hole formula explanation: The stated reason for the minus sign in J_p = −qD_p dp/dx is muddled: 'because a hole is a positive charge and dp/dx is measured for hole density'. Being positive is the reason the current follows the flux, not the reason a minus appears, so a student can read this backwards.
- ch 2 [low] Worked example 1, code block and dry run: The code block contains only 'pass' and the dry-run table is empty, so the example shows no computation and no output to check the −5.6 A/cm² and 1351.35 cm²/(V·s) results against.
- ch 2 [low] Lead: Cross-references to 'Unit 3 and Unit 4' are plain text, so on a phone the student cannot jump to the linked chapters.
- ch 4 [high] Quiz Q6: The answer substitutes τ_p = 5×10^-6 s, but the sample from Q5 has τ_p = 2 µs. The number 5 comes from Δp(0) = 5×10^13, not from the lifetime. √(12 × 2×10^-6) = √(2.4×10^-5) = 4.90×10^-3 cm, not 77.5 µm.
- ch 4 [low] Exam trap 1: The trap as worded gives the harmless case. With t = 20 µs written as 2×10^-5 s and τ kept as 10 (µs), t/τ = 2×10^-6, an index near zero, not 2×10^6. The absurd index e^(-2×10^6) comes from mixing the units the other way round.
- ch 4 [low] Section 1: The unit of G is written cm-3s-1 here while the rest of the chapter uses cm^-3 s^-1; the missing superscripts and space read as 'cm minus 3 s minus 1'.
- ch 5 [high] quiz, Q2: The answer says 'a positive divergence of J_n removes electrons'. This is the opposite of the equation the chapter teaches: ∂n/∂t = +(1/q)∂J_n/∂x means a positive divergence of J_n adds electrons to the slice (more conventional current leaves at the right, so electrons flow in). A student who memorises this answer will apply the plus sign wrongly.
- ch 5 [low] worked example 1, step 7 / answer: The arithmetic gives 2.057×10¹² cm⁻³, so the value shown as 2.06×10¹² does not round down to 2.05×10¹². The two numbers in the same step disagree.
- ch 5 [low] section 1, explanation of signs: The one-line reason ('the positive sign follows because conventional electron current points opposite to electron motion') states the direction fact but not the step that produces the sign, so it reads as an assertion rather than a derivation, and it invites the sign error seen in Q2.
- ch 6 [low] Section 2, last paragraph: It says the quasi-Fermi levels 'split in the neutral regions where excess carriers are injected'. This reverses the usual picture and will confuse students: the separation is largest at the edges of the depletion region (equal to qV under bias) and shrinks towards the equilibrium separation as you move into the neutral regions, over about one diffusion length.
- ch 6 [low] Worked example 1, part (b): The value ρ = qN_D = 1.6×10^3 C/m³ appears without stating N_D, so a student cannot see where the number comes from or check it against part (a).
- ch 7 [high] Section 4: The sentence 'Metallization deposits a metal film, often aluminium or copper, by sputtering or evaporation' implies copper can be deposited by evaporation. Copper is not deposited by evaporation in production; it is put down as a sputtered seed and then filled by electroplating (damascene). Evaporation is used mainly for aluminium.
- ch 7 [low] Section 2: 'Thermal oxide consumes silicon, so the surface moves as the film grows' does not say which way the surface moves. A student can read it as the surface sinking into the wafer.
- ch 7 [low] Section 3: The lithography step list stops at develop. The hard bake (post-develop bake) that hardens the resist before etching is left out, so the list looks complete but is not.
