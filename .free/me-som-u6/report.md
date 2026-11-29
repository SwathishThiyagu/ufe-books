# me-som-u6: free-model run

- Book: `books/mech/me-som/me-som-u6.html`
- Status: ok
- Model calls so far: 21 (80,321 tokens in, 227,831 out), 6.6 minutes

## Checker

```
me-som-u6.html: 7 chapters, 13721 words, 8 figures, 142 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [high] exam traps, last bullet: The claim 'Using I in τ = Tr/J halves the stress' is backwards. For a circle I = J/2, so putting I where J belongs makes the denominator smaller and doubles the stress (and doubles the twist in θ = TL/GJ). A student who remembers this trap will get the direction of the error wrong.
- ch 1 [low] exam traps, first bullet: 'Mixing them gives answers off by 2 or 16' states two factors without saying which mistake gives which, so a student cannot check their own slip.
- ch 2 [high] Section 3, hollow against solid: The sentence 'For the same outside diameter a hollow shaft is lighter and twists less' is wrong. At the same outside diameter D, a hollow shaft has a smaller polar moment J = π(D⁴ − d⁴)/32 than the solid shaft, so under the same torque it twists MORE (and carries less torque); it is only lighter. Removing the lightly stressed core helps per kilogram, not at fixed outside diameter.
- ch 2 [low] Quiz Q2 answer: The question compares shafts of the same outside diameter, but the answer justifies the gain with a same-weight argument ('bigger J for the same weight'). A student may read this as claiming J is larger at the same outside diameter, which is false and clashes with the Trap about J for hollow shafts.
- ch 3 [low] Section 1, belt-pulley sentence: The sentence 'On a belt-pulley drive, the pulley gives the shaft torque times angular speed' is garbled and tells the student nothing. It never says what produces the torque on the pulley.
- ch 3 [low] Worked example 1, step 4 and step 7: The cube root is written as a plain '1/3' after the bracket, so on the page it reads as '(1.267 × 10⁻⁵)1/3', which a student can read as multiplying by one third instead of taking the cube root. The same slip appears in the formula line of step 4.
- ch 3 [low] Section 2 and the exam traps: The symbol τallow is written in plain text in several places (formula preamble, worked example, traps) while the formula itself uses a subscript. Inconsistent symbol style makes the reader pause over whether τallow and τ allow are the same quantity.
- ch 4 [low] Section 1, the line 'A hollow section is not softer because it is hollow; its J decides.': The wording is ambiguous. A student can read it as 'hollow shafts are never softer', which is false: for the same outer diameter a hollow shaft has smaller J than a solid one and therefore twists more.
- ch 4 [low] Formulas in Sections 1 and 3 and their 'where' lists: Symbols are written with subscripts inside the formula but without them in the explanation (θtotal, Li, Gi, Ji, d1, d2), so the reader must guess which symbol is which.
- ch 5 [low] Section 1, sentence after τ = T/Zp: "The bending stress is axial; the torsional shear stress acts across the cross-section" can be misread as the two stresses acting on different faces of the element. On the surface element they act on the same face (the axial face), at right angles to each other.
- ch 5 [low] Exam traps, fourth bullet: The wording "Rounding M and T to kN·m while d is in mm" describes rounding, but the real error is mixing units (kN·m with mm, or mm with MPa) in one formula. As written a student may not see what to do.
- ch 5 [low] Quiz Q5 answer: The cube root is shown as "...]1/3" with no power mark, so it reads as multiplying by one-third and gives a different number.
- ch 5 [low] Section 2, maximum principal stress theory formula for d: The chapter does not say that this check uses the tensile allowable (σallow in tension) and only controls the tensile fibre; for a brittle material the compressive fibre must be checked with its own allowable, as the exam traps mention but the formula section does not.
- ch 6 [low] Section 2, first paragraph: The sentence 'The axial load W has a component along the wire and a component perpendicular to it. These produce two internal actions' does not say which component gives which action, and it suggests each component causes one action. Both the torque W R cos α and the bending moment W R sin α actually come from resolving the moment W R of the axial load about the wire cross-section, not from the two force components.
- ch 6 [low] Section 1, symbols: n is defined only as 'the number of active coils'. Students often substitute the total number of coils, which gives a wrong deflection.
- ch 6 [low] Section 1, Wahl factor remark: The Wahl factor is named but its formula is not given, so a student whose syllabus includes it gets no usable expression.
- ch 6 [low] Exam traps, second bullet: The wording 'Using wire radius in place of d⁴' is garbled: the mistake is using the radius in place of the diameter d, not in place of d⁴.
- ch 7 [low] quiz Q5: Q5 says 'The same spring' but Q4 uses t = 5 mm, while Q5 says 'instead of 6 mm'. The answer uses 6 mm, so the reference to Q4 is inconsistent and a student may calculate from t = 5 mm.
- ch 7 [low] exam trap 3: The trap warns about using total leaves where only graduated leaves belong and mentions ng, but the formulas in this chapter use n as the total number of leaves. This can make a student think n_g should be used in the formulas above.
