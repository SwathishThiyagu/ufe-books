# ee-renew-u3: free-model run

- Book: `books/eee/ee-renew/ee-renew-u3.html`
- Status: ok
- Model calls so far: 19 (80,073 tokens in, 150,854 out), 4.8 minutes

## Checker

```
ee-renew-u3.html: 5 chapters, 10915 words, 6 figures, 118 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [low] Worked example 1, step 2: The cube root of Γ(2.5) = 1.3293 is given as 1.0985, which is slightly wrong: 1.0985³ = 1.3256. The correct cube root is 1.0995, so V_cmc = 8 × 1.0995 = 8.80 m/s, not 8.79 m/s. A student checking the step on a calculator will get a different number.
- ch 1 [low] Section 1, log law discussion: The chapter says both laws assume flat, uniform ground but does not state that the log law also assumes neutral atmospheric stability (no strong heating or cooling of the surface). Students may apply it to a stable night-time or strongly convective daytime profile and get a wrong shear.
- ch 2 [high] Quiz Q5: The answer says that at a = 0.5 "the mass flow through the disc becomes zero, so power is zero". This is wrong. Mass flow through the disc is ṁ = ρA v∞(1 − a); at a = 0.5 that is 0.5ρA v∞, half the free-stream value, not zero. The chapter's own formula also gives Cp = 4 × 0.5 × (0.5)² = 0.5 at a = 0.5, not zero. What actually happens at a = 0.5 is that the far-wake speed v∞(1 − 2a) reaches zero, the stream tube would have to expand without limit, and the simple momentum theory stops being valid (for a > 0.5 the predicted wake speed would be negative). So a student reading this answer gets a false statement about the model.
- ch 2 [low] Section 2, paragraph on the axial induction factor: "The air loses speed from v∞ to v∞(1 − 2a) across the disc" reads as if the whole drop 2a v∞ happens at the disc. Actually half of the drop, a v∞, occurs upstream of the disc (v∞ falls to v∞(1 − a) at the disc) and half occurs downstream (v∞(1 − a) falls to v∞(1 − 2a) in the far wake). The pressure drop, not the whole velocity drop, is what happens across the disc.
- ch 3 [high] Section 3, blade element theory: The inflow angle is given as φ = arctan[(1−a)/λ_r]. This drops the wake-rotation term. Since Section 2 defines a′ precisely to model wake rotation, the velocity triangle at the blade must use the net axial speed v(1−a) over the net tangential speed Ωr(1+a′). As written, the formula contradicts the model built earlier in the chapter and gives the wrong φ, and hence wrong α, whenever a′ is not negligible (near the root).
- ch 3 [low] Lead paragraph: "one-dimensional momentum theory with wake rotation" is self-contradictory. Adding wake rotation makes the model annular/axisymmetric (forces vary with radius r), not one-dimensional; Section 2 itself uses annular strips dT and dQ at radius r.
- ch 3 [low] Section 4, first paragraph: "Its λ falls when wind speed rises, so Cp moves away from the peak" is only true when the machine is running on the high-λ side of the peak. Below rated wind speed a constant-speed rotor usually sits at λ above the optimum, so as wind speed rises λ falls toward the peak and Cp increases before passing it.
- ch 4 [low] Figure (block diagram) and its caption: The diagram shows the only path to the grid going through the converter, which is right for a PMSG but wrong for a DFIG: in a DFIG the stator feeds the grid directly and only the rotor circuit goes through the partial converter. The text and Q2 say this, so the figure contradicts them.
- ch 4 [low] Section 1, drive-train efficiency definition: ηdt is defined as Pgen/Protor, but the same sentence says its losses include the generator and converter. If generator and converter losses are inside ηdt, then the output is electrical power at the converter terminals, not generator power, and the symbol Pgen misleads. The worked example then writes Pelec = ηdt × Pmech, which treats ηdt as the overall rotor-to-electrical efficiency.
- ch 4 [low] Lead paragraph: 'The drive train raises shaft speed' is stated as if always true, but Section 1 itself says direct-drive turbines have no gearbox. A student may carry the wrong general picture.
- ch 5 [high] Worked example 1, steps 1–6 and answer: The bin set stops at 13 m/s, but the turbine keeps producing 1000 kW from 11 m/s up to cut-out at 25 m/s. The five listed probabilities add to 0.798, so about 20% of the time is unaccounted for, and the part from 13 to 25 m/s (probability about 0.071 from the same c = 8 m/s, k = 2 fit) is inside the operating range and must contribute 1000 kW. The average power, AEP and capacity factor are therefore all understated, and the example contradicts the chapter's own rule in Section 2 about handling bins outside the listed set.
- ch 5 [high] Exam traps, bullet on 8760 hours: 'state the assumption if you use 8766 for a leap year' is wrong. A leap year has 366 days, that is 8784 h. The figure 8766 h is the length of an average calendar year (365.25 days), not a leap year.
- ch 5 [low] Figure spec: The node 'pc' (Power curve) has no incoming edge, so the block diagram shows a power curve that comes from nowhere even though the caption says it converts each speed bin into power.
