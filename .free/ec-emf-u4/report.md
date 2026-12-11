# ec-emf-u4: free-model run

- Book: `books/ece/ec-emf/ec-emf-u4.html`
- Status: ok
- Model calls so far: 20 (74,892 tokens in, 175,898 out), 4.5 minutes

## Checker

```
ec-emf-u4.html: 6 chapters, 11925 words, 7 figures, 121 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [low] Section 1: The phrase 'supports when flux falls' is ambiguous. It could be misread as the induced field supporting the decrease in flux, when the induced field actually opposes the decrease by pointing in the same direction as the original field.
- ch 1 [low] Section 4: The symbol Φ is used inconsistently. In Section 1, Φ is the flux through one turn, and the EMF for N turns is ε = −N dΦ/dt. In Section 4, Φ is written as N B A cos(ωt), which is the total flux linkage, and then ε = −dΦ/dt is used. A student may be confused about whether Φ includes the N factor.
- ch 1 [low] Exam traps, trap 2: The wording is confusing. It says 'Using ε = −dΦ/dt for a moving conductor and forgetting the motional term (v × B) · dl.' But if you use ε = −dΦ/dt correctly, the motional term is already inside dΦ/dt. The trap seems to mix the flux rule with a direct motional calculation.
- ch 2 [low] Lead: The lead calls J_d = ∂D/∂t "a changing electric flux". D is flux density, so ∂D/∂t is the rate of change of flux density. The displacement current (in amperes) is the rate of change of electric flux, I_d = dψ_D/dt, not the density.
- ch 2 [low] Exam traps, third trap: "In a dielectric the two differ by ε_r" is incomplete. ∂D/∂t = ε₀ε_r ∂E/∂t, so the two quantities differ by the factor ε₀ε_r, not by ε_r alone (they also differ in free space, by ε₀).
- ch 2 [low] Quiz Q7, answer: Symbol clash. Section 4 defines σ as conductivity in S/m, but the answer uses σ as surface charge density in E = σ/ε₀. A student will read it as conductivity and be confused.
- ch 3 [low] Worked example 1, step 4: The fraction "B = (20/6×10⁸) cos(...)" reads left to right as (20/6)×10⁸, which is 3.33×10⁸, not the stated 3.33×10⁻⁸. A student copying this line can drop the sign of the exponent.
- ch 3 [low] Quiz Q3 answer: "−5ε010⁹" packs ε0 and 10⁹ together with no multiplication sign, so it can be misread as a subscripted symbol or as ε0(10⁹) applied to the wrong factor.
- ch 3 [low] Exam traps, fourth bullet: "Reverse the right-hand rule for dS or dl and the sign of ΦB or I flips" suggests dS and dl can be reversed independently. If dS is flipped without flipping the sense of C, the pair no longer follows the right-hand rule and the two sides of the integral laws disagree by a sign, whatever the physics.
- ch 3 [low] Quiz Q4 answer: The answer explains the fix but not why the fix is needed: the same loop C can be capped by a surface through the wires (conduction current I) or by a surface between the plates (no conduction current). Ampere's law without the displacement term gives two different H for the same loop.
- ch 4 [high] Section 2: The sentence says the equations are 'algebraic in space' and then says derivatives in x, y, z remain. That is contradictory: only the time derivative has been removed, so the equations are still differential in space.
- ch 4 [low] Lead: The lead says Maxwell's four differential equations 'become algebra instead of calculus.' Phasors remove only the time derivative; spatial derivatives remain unless a spatial exponential is also assumed.
- ch 4 [low] Figure: The 'Sinusoidal H' note omits the vector direction and unit, while the worked example has H along ây A/m. The final E note in the spec also omits the unit.
- ch 5 [high] Exam traps, item 4 ("Confusing D_n with E_n"): The ratio for the normal H jump is inverted. B_n continuous gives μ₁H_n1 = μ₂H_n2, so H_n2 = (μ₁/μ₂)·H_n1. The trap says H_n jumps by μ₂/μ₁, which is the reciprocal; a student using this factor gets the wrong answer whenever μ₁ ≠ μ₂. The E_n statement in the same sentence uses the other orientation (E_n2 = (ε₁/ε₂)E_n1), so the two halves of the sentence are not even consistent with each other.
- ch 5 [high] Quiz Q3 (answer): The same inverted ratio appears: "H_n jumps by μ₂/μ₁ because B_n is fixed." This contradicts the relation μ₁H_n1 = μ₂H_n2 stated in Section 2. The correct multiplier from side 1 to side 2 is μ₁/μ₂. A quiz answer with a wrong formula is a mark-losing error.
- ch 5 [low] Beyond (impedance boundary condition): With the normal convention fixed earlier in the chapter (n̂ from medium 2, the conductor, into medium 1), the condition n̂×E = Z_s (n̂×H×n̂) has the wrong sign. Taking H along ây and n̂ = âz, the chapter's form gives E_x = +Z_s H_y, but the physical relation for a good conductor is E_t = Z_s (n̂ × H_t), which gives E_x = −Z_s H_y. The expression n̂×H×n̂ is also ambiguous as printed; it must be read as (n̂×H)×n̂.
- ch 6 [low] Section 2, last paragraph (breaker example): "the far end of a long line still holds its old potential for a few microseconds" is off by orders of magnitude. A 100 km line gives 100 km / 3×10⁸ m/s ≈ 0.33 ms, and a 300 km line gives about 1 ms, which contradicts the chapter's own 1750 km → 6 ms example.
- ch 6 [low] Quiz Q7: "The 1/R part also requires the velocity-dependent terms ... which is why an accelerated charge radiates and a charge at rest does not" muddles the cause. The factor 1/(1 − v·n̂/c) is already present for a charge in uniform motion, yet such a charge does not radiate; the 1/R field comes from the acceleration, i.e. from differentiating the retarded time.
- ch 6 [low] Section 2, retarded integral formulas: The integrals are written with ε₀ and μ₀, but the chapter defined ε and μ for a general medium in Section 1 (c = 1/√(με)) and never says the retarded solutions are being quoted for vacuum only. A student may use ε₀ in a medium such as glass or a dielectric.
