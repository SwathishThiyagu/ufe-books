# me-ht-u5: free-model run

- Book: `books/mech/me-ht/me-ht-u5.html`
- Status: ok
- Model calls so far: 27 (108,567 tokens in, 216,975 out), 5.2 minutes

## Checker

```
me-ht-u5.html: 7 chapters, 12604 words, 8 figures, 136 KB
OK
```

## For the reviewer

- chapter 5: the figure cannot be drawn: label "(1−ε₁)/(ε₁A₁)" is too long for its box; use a shorter label

## Reviewer notes (after any revision)

- ch 1 [low] Section 2, definition of irradiation G: "It depends on the surroundings, not on the surface" reads as if the same surface would always receive the same G. In reality G also changes with how the surface is tilted and where it sits (a roof facing the sun versus a shaded wall). A student may conclude G is independent of the body's orientation.
- ch 1 [low] Quiz Q8 and the Beyond paragraph: The quiz and the closing paragraph use "infrared emissivity" (ε) and "low-emissivity coatings", but emissivity is never defined in this chapter; the lead promises only emissive power, irradiation, radiosity, α, ρ and τ. A student meeting Q8 has no definition to work from.
- ch 1 [low] Section 3, property values: "Polished aluminium has ρ ≈ 0.95 in visible light" is optimistic; textbook tables put polished aluminium near 0.9 in the visible, and its reflectance averaged over the whole solar band is lower still (roughly 0.8) because of absorption in the near infrared.
- ch 2 [high] Figure caption: The caption says 'the area under the curve grows steeply' with T, but each of the three plotted series is normalised to its own peak (the expr divides by the peak Planck value, so every curve tops out at 1). In the plotted relative units the 300 K curve actually encloses the largest area and the 5800 K curve the smallest, so the figure shows the opposite of what the caption claims. A student reading the graph will conclude that hotter bodies emit less.
- ch 2 [low] Section 1, last sentence: The sentence 'Real-surface emissivity ε5.3.' is broken and unreadable; the cross-reference to the next chapter has lost its link and its verb.
- ch 3 [high] Exam traps, first bullet: The trap says you must not apply α = ε when the source is at a different temperature than the surface. That contradicts Section 2 of the same chapter, which correctly says a gray body keeps α = ε even when the incoming radiation comes from a source at another temperature. For a gray surface the equality holds for sunlight on a 400 K plate; the real failure is applying total α = ε to a non-gray surface whose absorption band and emission band differ.
- ch 3 [high] Exam traps, fourth bullet: The closing sentence, 'For a non-gray surface only the spectral form ρλ = 1 − αλ holds', is wrong. For any opaque surface τ = 0, so ρ = 1 − α for the incident spectrum, gray or not. What needs the gray assumption is ρ = 1 − ε, not ρ = 1 − α.
- ch 3 [low] Section 1, third paragraph: 'A wavelength is a colour' is misleading. Only wavelengths in the visible band (about 0.4 to 0.7 μm) are colours; the 10 μm infrared glow of a warm plate is invisible, and a student may take the sentence literally.
- ch 3 [low] Section 3, first paragraph: A collector at 350 to 400 K does not peak near 10 μm. Wien's law gives 2898/400 ≈ 7.2 μm and 2898/350 ≈ 8.3 μm; 10 μm is the peak of a surface near 300 K.
- ch 3 [low] Section 2, third paragraph: Directional emissivity εθ is introduced with the symbol θ but θ is never defined.
- ch 4 [low] Section 3, Symmetry rule: The example given for the symmetry rule, F₁₂ = F₂₁ when A₁ = A₂, is not really symmetry — it already follows from reciprocity plus equal areas. The useful form of the symmetry rule (the one that actually removes unknowns) is that two symmetric surfaces i and j see any third surface k equally: F_ik = F_jk.
- ch 4 [low] Section 2, definition of F_ij: The definition of the view factor is stated without its two standard assumptions: the emitting surface must be diffuse (intensity the same in all directions) and the medium between the surfaces must be non-participating (vacuum or a gas that neither absorbs nor emits). Without these, 'the fraction leaving i that reaches j' would depend on the angular pattern of emission and on the gas, so the claim that F_ij depends only on geometry would be false.
- ch 4 [low] Whole chapter, notation: Symbols switch between underscore form and Unicode subscripts in the same paragraph (F_ij next to F₁₂, Q_{i→j} next to F_ii), and the figure labels use their own style. On a small phone screen this reads as two different quantities.
- ch 5 [high] Exam traps, fourth bullet: The trap says the space resistance is 1/(A₁F₁₂) and 'not 1/(A₂F₂₁)'. By reciprocity A₁F₁₂ = A₂F₂₁ exactly, so 1/(A₂F₂₁) is the same number. The bullet teaches a distinction that does not exist and would make a student think a correct substitution is wrong.
- ch 5 [low] Section 1, sentence on the non-participating medium: 'Every watt that leaves surface 1 either lands on surface 2 or escapes the enclosure for good' is incomplete. A concave surface has F₁₁ > 0, so part of what leaves surface 1 comes back to surface 1; and if a third surface is present, the rest can land on that instead of escaping.
- ch 5 [low] Section 2, sentence after the two resistance formulas: 'For a plane wall network the analogy is exact' is confusing: the plane wall belongs to conduction (Unit 2 material), not to this radiation network, and the reader cannot tell what is being compared.
- ch 6 [high] Section 2, design use paragraph: The sentence 'The formula is an upper bound for ideal shields' is wrong in direction and will mislead. For ideal shields (radiation only) the formula is exact, not a bound. For real blankets, spacers, seams and edge contacts add conduction, so the actual q is HIGHER than the formula predicts; the formula is a lower bound on the real heat flux (an upper bound on insulation performance).
- ch 6 [low] Lead and Section 1 ('It adds two surface resistances per shield') and Exam traps, item 1: Saying a shield 'adds two surface resistances' is incomplete and does not by itself give the term 2/εs − 1 used in the formula. Adding one shield adds two surface resistances 2(1 − εs)/εs, adds two space resistances and removes one space resistance, giving net 2(1 − εs)/εs + 1 = 2/εs − 1. A student who adds only 2(1 − εs)/εs gets 38 instead of 39 in the worked example.
- ch 6 [low] Quiz Q1: The answer builds 'low emissivity' into the definition of a radiation shield. Any thin opaque sheet reduces q; a high-emissivity shield also works, only less strongly. The two defining features are opacity (blocking direct exchange) and the added surface resistances.
- ch 6 [low] Figure: The caption quotes 15.2 kW/m² falling to 0.56 kW/m², but those numbers hold only for plate emissivity ε = 0.8, which the caption does not state. A reader cannot reproduce the fall from the figure alone.
- ch 7 [high] Section 2 formula, worked example step 6, exam trap 3: The fourth-root exponent is typed as plain '1/4' instead of a superscript: Te = [(1 − a)S/(4σ)]1/4 and (4.2006 × 10⁹)1/4. Read literally this is multiplication by one-quarter, not a fourth root, so a student can compute a wrong Te. Everywhere else the chapter uses Unicode superscripts, so this looks like an error, not a convention.
- ch 7 [low] Section 1: 'Its gas emissivity εg depends on temperature Tg, path length L, partial pressure p of the radiating gas, and total pressure' lists p and L as separate variables. The emissivity charts are actually read against the product pL (partial pressure times path length, unit atm·m or bar·cm); p and L alone do not fix εg.
- ch 7 [low] Section 2, fourth bullet and Q4: Calling 8–13 μm a window where absorption is 'weak' is acceptable, but ozone has a band at about 9.6 μm inside this range, so the window is not uniformly open. A student who has just been told O₃ is a greenhouse gas may find the two statements contradictory.
