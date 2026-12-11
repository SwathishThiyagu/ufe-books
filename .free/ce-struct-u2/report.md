# ce-struct-u2: free-model run

- Book: `books/civil/ce-struct/ce-struct-u2.html`
- Status: ok
- Model calls so far: 25 (87,242 tokens in, 283,964 out), 6.7 minutes

## Checker

```
ce-struct-u2.html: 8 chapters, 13346 words, 9 figures, 143 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [high] Section 1: The explanation of complementary energy says 'Hold the final load P and integrate displacement from zero load'. Holding the load constant makes dP = 0, so this contradicts the formula U* = ∫ Δ dP and can teach the wrong procedure.
- ch 1 [low] Lead: 'Every elastic member stores work when it deforms' is loose: work is a process, energy is what is stored.
- ch 1 [low] Section 1 formula block: The same symbols Δ and P are used both as the upper limit and as the integration variable, which is poor notation and can confuse students.
- ch 1 [low] Exam traps, third trap: 'Convert mm² to m² (×10⁻⁶) and GPa to Pa (×10⁹) before squaring P' is misleading: P is in kN and also needs converting, and area conversions are not done 'before squaring P'.
- ch 1 [low] Section 2, last paragraph: 'Betti's theorem generalises reciprocal work' is imprecise; Betti's theorem is the reciprocal work theorem itself.
- ch 1 [low] Section 2, complementary theorem paragraph: The theorem Δ = ∂U*/∂P is introduced as if it holds only for a linear member, but it holds for nonlinear elastic members too.
- ch 1 [low] Quiz Q6: 'Why is U+U* wrong?' is ambiguous: it does not say wrong for what purpose.
- ch 1 [low] Section 1: 'It is a work-like quantity in J, not stored energy' can confuse students because for a linear member U* is numerically equal to the stored energy U.
- ch 2 [low] quiz Q6: The second half of the answer is false. In the stress form of the truss term the area cancels: (σA)(σ₀A)L/(AE) = σσ₀L/E. So stresses do not 'need area separately', and calling that form 'easier to misapply' invents a reason. Only the first sentence of the answer is sound.
- ch 2 [low] quiz Q4: The phrase 'the member's virtual deformation opposes the unit-load direction' mixes the two states. A negative NnL/AE means the member's real deformation and the virtual force in it have opposite signs, that is, the real deformation fights the virtual force.
- ch 2 [low] section 1 / lead: The chapter never states the assumption that makes the two states superposable: linear elastic material and small displacements. A student can carry the method to a non-linear or large-deflection problem without warning.
- ch 3 [high] Section 1, the energy-derivative derivation paragraph: The argument does not lead to ∂U/∂P = Δ. The work increment quoted, P dΔ plus ½ dP dΔ, vanishes to dU = P dΔ, which gives ∂U/∂Δ = P — the other theorem. The next clause, 'the change in stored energy equals Δ dP', does not follow, so a student cannot reproduce the derivation and may swap the two theorems.
- ch 3 [low] Section 1, second paragraph: The numbering of the two theorems is the reverse of what several standard texts use; many call ∂U/∂P = Δ the second theorem and ∂U/∂Δ = P the first. The chapter hedges on the naming of the load form but states the numbering as fixed fact.
- ch 3 [low] Figure, node 'du' note and the edge label 'if P = 0': The text defines the dummy load as Q and the real load as P. The figure says 'set P = 0 after' and 'if P = 0', which tells the student to zero the real load, and contradicts the worked procedure in Section 2 ('Set the dummy load to zero only after step 4').
- ch 3 [low] Section 3, first paragraph: 'You do not need reactions at redundant supports' is muddled for a determinate beam, which has no redundant supports. The intended point is that no compatibility or redundancy condition is needed.
- ch 4 [high] Section 1 proof and Exam traps, first bullet: The chapter says reciprocity 'does not mix a deflection with a slope' and that 'equating a deflection to a rotation is wrong'. The general reciprocal theorem does allow a translation at point 1 caused by a unit moment at point 2 to equal the rotation at point 2 caused by a unit force at point 1; the two quantities are conjugate work pairs. The statement is a technical error and a student would carry it into exams.
- ch 4 [high] Quiz Q6: The question states Σ n₁ n₂ L/(AE) = 0.004 m. This sum is a flexibility coefficient f₂₁, so its unit is displacement per unit load (m/kN), not metres. The answer itself correctly uses '0.004 m per kN', so the question statement is dimensionally wrong.
- ch 4 [low] Worked example 1: The example calls the deflections under a 5 kN load δ12 and δ21, but Section 1 defined δ12 and δ21 as displacements caused by unit loads. The numbers are correct, but the symbols are being used for actual displacements under a 5 kN load, not for the flexibility coefficients.
- ch 4 [low] Section 3, truss and beam formulas: The formulas f_ij = Σ n_i n_j L/(AE) and f_ij = ∫ m_i m_j / EI dx use L, A, E, I and m_i without defining them. The instruction to define every symbol at first use is not followed.
- ch 4 [low] Beyond: The phrase 'makes the mode shape matrix orthogonal' is imprecise. Mode shapes are orthogonal with respect to the mass and stiffness matrices; the mode shape matrix itself is not an orthogonal matrix in the usual sense.
- ch 5 [high] Section 1 (Mohr's two theorems), last sentence of the paragraph: The claim 'A parabolic M/EI diagram then gives a cubic deflection curve' is wrong by one degree. Slope is the first integral of M/EI and deflection the second, so a parabolic (second-degree) M/EI gives a cubic slope curve and a quartic (fourth-degree) deflection curve. A cubic deflection curve comes from a linear (triangular) M/EI diagram, for example a cantilever with an end point load. A student who memorises this will mis-draw deflection curves.
- ch 5 [low] Section 2 (Conjugate beam) and the figure: The rule 'a real simple support maps to a conjugate simple support' is true only for an end simple support. A real simple support inside the span (an interior support of a continuous beam) carries zero deflection and allows a change of slope, so its conjugate is an internal hinge, not a simple support. As written, with the figure showing real_simple to conj_simple generally, a student will map an interior support wrongly.
- ch 6 [low] Exam traps, third bullet (omitting members): The bullet contradicts itself: it says a zero-force member 'may still matter if the virtual system gives them force', then says 'N = 0 makes their term zero'. If N = 0 the term is zero whatever n is, so the member never matters. A student could wrongly think a real zero-force member can still add to the sum.
- ch 6 [low] Section 3, first paragraph: 'numerical integration with mid-section values is exact for the quadratic product' is ambiguous. Taking only the mid-section value times the length is not exact for a quadratic; the exact rule needs the two end values plus the mid-section value (Simpson's rule).
- ch 6 [low] Section 3, table: The text tells the student to record the segment length, but the table has no length column, so the table as drawn cannot be used to compute the contribution.
- ch 8 [low] Figure: The figure quotes 28.8 kN compression for a 2 m steel bar at ΔT = 30°C but gives only L, not area or E. Thermal force depends on A and E, so 28.8 kN is not determined by the data shown in the figure.
- ch 8 [low] Quiz Q2: The answer says “No strain means no stress” after correctly saying there is no elastic strain. A freely expanding heated bar does have thermal strain, so the sentence can be misread.
- ch 8 [low] Section 2: The text says to put δ directly on the right side for a member cut short or long. That is correct only when the misfit is in the redundant member (n = 1 for that member). For another member, the misfit enters as nδ in the virtual-work sum or must be converted to the gap at the cut.
- ch 8 [low] Section 2: The sentence “A settlement of a support is also a prescribed gap” is directly true only when the settling support is the chosen redundant. If another support settles, the settlement changes the primary geometry and must be converted to the displacement at the redundant.
- ch 8 [low] Section 3: The formula is written as a magnitude σ = E α ΔT, then the text says “The negative sign means compression.” There is no negative sign in the displayed formula.
