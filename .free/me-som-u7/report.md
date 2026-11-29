# me-som-u7: free-model run

- Book: `books/mech/me-som/me-som-u7.html`
- Status: ok
- Model calls so far: 31 (124,914 tokens in, 279,695 out), 6.4 minutes

## Checker

```
me-som-u7.html: 8 chapters, 13936 words, 9 figures, 151 KB
OK
```

## For the reviewer

- chapter 8: the figure cannot be drawn: label "pre-compressed" is too long for its box; use a shorter label
- chapter 1: the figure cannot be drawn: tree label "Compression member" is too long; shorten it

## Reviewer notes (after any revision)

- ch 1 [high] Section 2, short column bullet: The term is wrong. A × σ_c, with σ_c the crushing or yield strength, is the load at which the member fails, not the safe load. Calling it the safe load teaches students to ignore the factor of safety, and a quiz or exam answer built on this will lose marks.
- ch 1 [high] Section 2, sentence after the r formula ('so a flat bar standing on edge is far stronger than the same bar lying flat'): For an axially loaded column the position of the cross-section in space does not change I_min. A 40 mm × 60 mm flat has r_min = 40/√12 whichever way it is turned, so it buckles at the same load on edge or lying flat. The statement is true for a beam in bending, not for a column, and it contradicts worked example 2 in the same chapter.
- ch 1 [low] Section 2 formula versus Quiz Q1 answer: Section 2 defines λ = L/r with L described as 'the actual length', while Q1 (and standard practice) defines λ = L_eff/r. A student quoting the Section 2 definition for a fixed-ended column gets the wrong number.
- ch 1 [low] Figure, medium column node: The note 'Rankine governs' conflicts with the text, which says that for a medium column neither crushing nor buckling alone is right and Rankine–Gordon is only a combined formula used as a tool.
- ch 2 [low] Section 2, last sentence: The sentence 'For other end conditions the same sine solution fits over an effective length L_eff' is not accurate. The buckled shape of a fixed-pinned column is not a sine wave, and its 0.699L value comes from matching the buckling load (solving tan(kL) = kL), not from fitting a sine over a shorter span. Only fixed-fixed and fixed-free truly keep a sine (or part-sine) shape.
- ch 2 [low] Worked example 1, question line: 'when both ends are (a) pinned, (b) fixed' – 'fixed' alone is ambiguous; a student may read it as one end fixed. The effective-length list later makes it clear, but the question itself should say it.
- ch 3 [low] Section 2, definition of radius of gyration: The sentence 'The radius of gyration r measures how far the area of the cross-section sits from its centroid' can mislead a student into thinking r is a centroidal distance of the area, which it is not.
- ch 3 [low] Quiz Q5: The arithmetic is right but the rounding is wrong: π² × 200,000 / 70² = 402.84 MPa, which rounds to 402.8 MPa, not 402.9 MPa.
- ch 3 [low] Section 1, table of effective length factors: K = 0.5 for fixed-fixed is only the ideal theoretical value; design practice uses about 0.65 for it, just as fixed-pinned uses about 0.8. The text calls 0.7 for fixed-pinned an approximation but gives no such caution for 0.5, so the two entries look inconsistent in status.
- ch 3 [low] Sections 1, 2 and 3, cross-references: Chapters 7.1, 7.2 and 7.4 are named in plain text, so the reader on a phone cannot tap through to them.
- ch 4 [low] Section 2, the two limits: The sentence 'Rankine lies below the smaller of the two in the usual calibrated form' is vague and reads as a general claim, but the chapter's own figure shows the Rankine curve rising above Euler past λ ≈ 186 because the table value a = 1/7500 is not equal to σc/(π²E) = 1/6170 for σc = 320 MPa and E = 200 GPa. A student will see a contradiction between the sentence and the plot.
- ch 4 [low] Worked example 1, step 1 and step 8: The data σc = 320 N/mm², E = 200,000 N/mm² and a = 1/7500 do not satisfy the Section 2 relation a = σc/(π²E); that relation gives a ≈ 1/6170 here. A student who checks the derivation against the example data meets an unexplained inconsistency.
- ch 4 [low] Figure caption and aria: The caption says the Rankine curve 'falls toward the Euler curve' and the aria says the two 'come close at high slenderness'. With the plotted constants the curves cross near λ ≈ 186 and beyond that Rankine stays about 20 % above Euler (628.3/(1+λ²/7500) → 4.71×10⁶/λ² kN against 3.875×10⁶/λ² kN for Euler), so they do not converge to each other.
- ch 5 [low] Section 2 formula block and Quiz Q4: The symbol τ_max is defined here as maximum in-plane shear (p d/(8t)), but τ_max is commonly read as absolute maximum shear. Quiz Q4 asks for τ_max without repeating 'in-plane', so a student may give 12.5 MPa when the absolute maximum shear is 25 MPa for that data.
- ch 5 [low] Section 1, hoop-stress derivation: Saying 'cut a cylinder of length L along a generator and keep one half' is geometrically loose: one generator cut opens the ring but does not separate a half-cylinder. The derivation then uses two cut faces.
- ch 6 [low] Section 2, sentence after the table ratio ("The sphere is lower because ..."): The stated reason is misleading. A cylinder's longitudinal direction carries only pd/(4t), the same stress as the sphere, so its presence is not why the cylinder's volumetric strain is larger. The real reason is that the cylinder's hoop stress pd/(2t) is double the sphere stress, and the hoop strain enters the volume change twice. As written, a student may conclude the sphere is better because it lacks a longitudinal seam, which is not the argument.
- ch 6 [low] Beyond: "Composite overwrapped pressure vessels use carbon fibre to carry loads in a sphere-like dome" is imprecise: the carbon overwrap carries the pressure load over the whole vessel (cylinder barrel and domes), not only in a dome, and the vessel is usually a liner with a fibre wrap, not a sphere.
- ch 7 [high] Section 1, radial force balance on the ring element: The force-balance equation is inconsistent: the hoop term is written with a factor 2 (2σ_h dr) but the radial-face terms are not. Expanding (σ_r + dσ_r)(r + dr) − σ_r r − 2σ_h dr = 0 gives r dσ_r/dr + σ_r − 2σ_h = 0, which contradicts the equilibrium equation the chapter itself states next, dσ_r/dr + (σ_r − σ_h)/r = 0. The factor 2 applies to all three terms (half-ring) or to none, so a student following the algebra reaches a dead end.
- ch 7 [low] Lead: The wording ties the bore radial stress to the thick-wall condition. The radial stress at the bore equals −p in every cylinder, thin or thick; what changes is that thin-wall theory ignores it.
- ch 7 [low] Section 2, after Lame's equations: "A sets the average stress level" can be read as A being the average hoop stress through the wall. The area-average hoop stress is p r_i/(r_o − r_i), which is not A.
- ch 8 [high] Quiz Q4: The explanation of why the sphere gives r³ and the cylinder r² is technically wrong. The answer says the cylinder's force balance 'gives a 1/r term in the stress'. Lame stresses in a cylinder vary as 1/r² (σ_r = A − B/r², σ_h = A + B/r²), not 1/r. Both equilibrium equations actually carry a 1/r factor (dσ_r/dr + (σ_r − σ_h)/r = 0 for the cylinder, dσ_r/dr + 2(σ_r − σ_h)/r = 0 for the sphere); the extra power comes from the factor 2 and from the different Hooke's-law terms, which the answer does not state correctly.
- ch 8 [low] Section 1: The symbol r_o is used for the interface radius of the compound cylinder (the inner cylinder's outer radius), while in Section 2 and the worked example r_o is the outer radius of the shell. A student reading straight through can take r_o as the outside radius of the whole assembly.
- ch 8 [low] Section 2, last line: 'A thin shell is the limit r_o → r_i, where the wall thickness t = r_o − r_i is small' is unclear: it does not say what the limit gives, and r_o → r_i with t free would just make the stress grow without limit.
