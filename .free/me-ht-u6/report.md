# me-ht-u6: free-model run

- Book: `books/mech/me-ht/me-ht-u6.html`
- Status: ok
- Model calls so far: 18 (73,254 tokens in, 160,338 out), 3.9 minutes

## Checker

```
me-ht-u6.html: 5 chapters, 10123 words, 6 figures, 114 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [high] Quiz Q4 (answer): The mechanism given is wrong and teaches a standard misconception. If A and B diffuse in opposite directions at equal molar rates (equimolar counterdiffusion), the molar average velocity is zero and no convective term appears. The bulk velocity in a stagnant-gas problem does not come from 'A one way, B the other' plus a pressure requirement: it comes from B being stagnant, so NB = 0 and the total flux equals NA, giving u = NA/C.
- ch 1 [low] Section 2, last sentence: 'bulk flow can still arise because A diffusing one way drags B' is muddled: B is stagnant, so it is not dragged along — the bulk flow carries B forward and B's diffusion carries it back, leaving zero net B flux. A student reads this as B having a net motion.
- ch 1 [low] Section 2, definition of jA: Lowercase jA is used for the molar diffusion flux (kmol/(m²·s)) and jA,mass for the mass flux. Most standard texts use lowercase jA for the mass flux (kg/(m²·s)) and JA or J*A for the molar flux, so students moving to those books will read the symbol backwards.
- ch 1 [low] Section 2, Fick's law statement: The form JA = −DAB dCA/dx is only valid when the total molar concentration C is constant. In a general binary mixture the gradient to use is the mole-fraction gradient.
- ch 1 [low] Quiz Q7 (answer): CA is defined earlier in kmol/m³ and Section 3 uses kmol, but Q7 answers in mol/m³ with no conversion, so a student may mix the two units in a later balance.
- ch 2 [low] Section 2: The sentence calls a mass-fraction gradient dimensionless. The mass fraction is dimensionless, but its gradient dω_A/dx has units 1/m, so the wording can confuse a student who then thinks the gradient is a pure number.
- ch 3 [high] Section 2, sentence beginning 'Since yBM': The sentence is garbled: 'Since yBM A profile is curved.' It has lost its verb and comparison, so a student cannot tell what is being concluded or why the profile curves.
- ch 3 [low] Section 1, first paragraph: The balance is said to give d²C_A/dx² = 0 from 'no reaction, constant D_AB and constant C' alone. Those conditions are not enough: the result also needs no bulk flow (N_A = −N_B). For stagnant B the same balance is not d²C_A/dx² = 0, and the chapter itself later says the profile is curved.
- ch 3 [low] Exam traps, first bullet: 'Under-predicts by the factor y_BM' is loose. The D ΔC/L result is smaller than the true flux, and the size ratio is y_BM (about 0.43 here), so it is easy to read the sentence backwards.
- ch 4 [high] Section 2, laminar flat-plate correlation: The validity statement reads "Re 5", which is garbled and meaningless. A student cannot tell the Reynolds number range, and the correlation will be misapplied to turbulent flow.
- ch 4 [high] Section 2, turbulent flat-plate correlation: The range reads "for 5×105 7", which is garbled. The lower and upper Reynolds limits are lost.
- ch 4 [high] Section 2 and quiz Q6: Sh = 0.664 Re<sup>0.5</sup>Sc<sup>1/3</sup> is the local coefficient at a distance x from the leading edge, Sh_x = kc(x)·x/DAB. The chapter calls L a "characteristic length" and Q6 puts the full plate length L = 0.50 m into it, so the answer 7.2×10⁻³ m/s is the local kc at the trailing edge, not the plate-average kc an examiner expects.
- ch 4 [low] Section 2 body text and quiz Q6 answer: Exponents are typed without superscripts ("Re0.5Sc1/3", "Re0.8Sc1/3", "(GrABSc)1/4", "(6.67×104)0.5(0.60)1/3"). A student can read "Re0.5" as Re multiplied by 0.5, and "104" as one hundred four.
- ch 4 [low] Section 2, free convection correlation: Gr<sub>AB</sub> is named but never defined, so the reader cannot compute it.
- ch 4 [low] Figure block: The node notes and aria text give numbers without units ("C_As = 0.050", "C_A∞ = 0.005", "N_A = 9.0e-4") and write k_c without a subscript, unlike the rest of the chapter.
- ch 5 [low] Section 1, first paragraph: The sentence 'the transported quantity is carried by the mean flow and mixed by turbulence' can mislead: close to the wall (the laminar sublayer) heat and mass cross to the surface by molecular diffusion, not by the mean flow or by turbulence. A student may think mean flow carries heat and mass straight to the surface.
- ch 5 [low] Section 1, Pr/Sc paragraph: 'Sc ≈ 0.6 for a vapour in air' is too broad. Sc ≈ 0.6 holds for water vapour in air; organic vapours in air give Sc roughly 1.5 to 2, so the quoted value is wrong for the general case.
- ch 5 [low] Section 2, conversion paragraph: The two sentences start backwards: 'To get h from Sh, first find Sh from jD' asks for Sh when Sh is already given. Same slip with 'To get kc from Nu, find Nu from jH'. The logic is confusing even though the formulas are right.
- ch 5 [low] Section 2 bullets, worked example steps 3 and 4, quiz Q2, Q4, Q5, Q6 answers: Exponents are written flat as 'Pr1/3', '0.70^{1/3} shown as 0.701/3', '1.16671/3'. Read literally, 0.701/3 equals 0.2337, which contradicts the 0.8879 printed next to it, so the notation can confuse a student on a phone screen.
