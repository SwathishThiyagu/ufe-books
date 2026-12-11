# ec-emf-u2: free-model run

- Book: `books/ece/ec-emf/ec-emf-u2.html`
- Status: ok
- Model calls so far: 27 (91,663 tokens in, 220,864 out), 4.2 minutes

## Checker

```
ec-emf-u2.html: 9 chapters, 15667 words, 10 figures, 157 KB
OK
```

## For the reviewer

- chapter 2: the figure cannot be drawn: tree label "Charge distribution" is too long; shorten it

## Reviewer notes (after any revision)

- ch 1 [low] Section 2, bullet list after "A negative charge feels force opposite to E": The four dashes about starting/ending, density, crossing and tangent appear with no lead-in sentence, so a student meeting them on a phone does not know these are the rules for drawing electric field lines.
- ch 1 [low] Section 2, first field-line bullet: The rule covers lines that start on a positive charge but not lines that arrive from infinity onto a negative charge, so the rule looks one-sided.
- ch 1 [low] Section 2, paragraph on E and force: The symbol q is used twice with different meanings: first as the source charge in E = (1/(4πε₀))(q/r²)r̂, then in "the force on any charge q placed there". The second q is a different charge sitting in the field, and using the same letter can confuse students.
- ch 2 [low] Section 2, paragraph on the 2π factor: The 2π is said to come from 'adding the contributions of all elements around the line'. The line is a one-dimensional source, so there is nothing to add 'around' it; the factor comes from the integral of the contributions along the infinite line (equivalently, from the circumference 2πρ of the Gaussian cylinder). A student may wrongly picture an azimuthal sum.
- ch 2 [low] Section 3, and Quiz Q2 answer: The direction of the sheet field is stated only as 'pointing away from the sheet'. That is true only for positive σ. In E = σ/(2ε₀) n̂, σ is signed: for negative σ the field points toward the sheet.
- ch 2 [low] Section 4, uniformly charged sphere results: The symbol r was defined in Section 1 as the distance from the source element to the field point. In E = Q/(4πε₀r²) r̂ and E = ρv r/(3ε₀) r̂, r means instead the distance from the centre of the sphere to the field point. The switch is not stated, so the two uses of r clash.
- ch 2 [low] Section 2, finite-line remark: 'a good approximation near the middle' can be read as a property of the wire only. It also requires the field point to lie near the perpendicular bisector plane; away from that plane a finite line has a real axial field component, which the infinite-line formula lacks.
- ch 2 [low] Section 2, last sentence: 'the ideal 1/ρ field is cut off' is vague about what happens close to a real wire.
- ch 3 [low] Section 2, uniformly charged sphere bullet: The text reads "Inside r enc = Q r³/a³", which is garbled: the condition on r is lost and "r enc" is not a symbol. A student cannot tell whether Qenc or r is being defined.
- ch 3 [low] Section 2, coaxial cable bullet: "use a cylinder of radius ρ with a enc = λL" is garbled ("a enc" should be Qenc) and the valid range of ρ is not stated, so a student may apply the formula inside the inner conductor or outside the cable.
- ch 3 [low] Exam traps, coaxial cable trap: "enclosing the outer conductor in Qenc for a surface between conductors" is contradictory — a surface lying between the conductors cannot enclose the outer conductor. The real mistake being described is adding the outer conductor's return charge, which cancels λL and gives D = 0.
- ch 3 [low] Section 1: εr is used in D = ε₀εrE without being named or its unit (dimensionless) given; "Chapter 2.6 explains εr" points ahead but does not tell the reader what the symbol means here. Also D = ε₀εrE needs a linear, isotropic medium.
- ch 3 [low] Figure, node d note: The generic step "D = Q/(area)" carries the number 1.59 μC/m² from the worked example. Placed on a general flow chart, it reads as if D = Q/area always gives that value.
- ch 4 [low] Section 1 (and Exam trap 4, Quiz Q1 answer): The integral is written in running text as "∫AB E·dl" and "∫∞P E·dl", with A, B and the lower limit run into the integrand. On a phone this reads like a product "AB" and can confuse the limits with the field symbols.
- ch 4 [low] Worked example 1, step 6: "lowers its potential energy by q × 6.00×10⁴ J per coulomb of charge" mixes the general charge q with a per-coulomb figure; a student cannot tell whether the answer is an energy or an energy per unit charge.
- ch 4 [low] Section 3, last paragraph: "In a conductor, charges move until E = 0 inside; then V is constant throughout the conductor" is true only in electrostatic equilibrium. Read alone, it can leave a student believing E is always zero inside any conductor, including a wire carrying current.
- ch 5 [low] Figure and caption: The flow shows Potential V feeding Energy ½ε₀E², and the caption contrasts 'potential falls as 1/r²' with 'energy density grows as E²'. Energy density depends on the field E, not directly on V, so a student may read the diagram as saying V determines u.
- ch 5 [low] Quiz Q6: The answer stops at one alignment: the molecule turns to θ = 0 and collisions convert 'this' rotational energy to heat. That makes heating look like a one-time event. Continuous heating needs the field to reverse and do work again every half cycle.
- ch 5 [low] Worked example 1 and Quiz Q3: Both use the far-zone potential formula without checking the r >> d condition, and d (the charge separation) is never given, so the reader cannot verify the formula applies.
- ch 5 [low] Section 3, capacitor calculation: The result W = ½ε₀(V/d)²(Ad) = ½CV² treats E as uniform with field volume exactly A d, which ignores the fringing field at the plate edges. Nothing says this is an idealization.
- ch 6 [high] Quiz Q7: The answer says a plastic (εr = 3) box 'reduces the interior field by a factor near εr'. That factor applies only to a parallel-plate capacitor that is fully filled with dielectric and whose free charge on the plates is fixed. A dielectric shell placed in an external field reduces the field in its cavity by a modest, geometry-dependent amount (for a spherical shell of εr = 3 the cavity field is roughly three-quarters of the external field), not to one third.
- ch 6 [low] Section 3 and Exam traps: 'For the same free charge, D does not change when a dielectric is inserted, but E falls by the factor εr' is stated without the condition that the dielectric fills the whole region between the electrodes, as in a parallel-plate capacitor.
- ch 6 [low] Section 1, last paragraph: A steady current in a wire is not a time-varying-field topic. Sending students to 'Unit 4, Time-Varying Fields and Maxwell's Equations' for E ≠ 0 inside a current-carrying wire points them to the wrong idea; that E is the conducting-medium result J = σcE.
- ch 7 [high] Lead: The lead says the perpendicular component of E can jump and that this jump is set by free surface charge. The jump fixed by free surface charge is in normal D, not normal E. Normal E also jumps at a dielectric interface with no free charge whenever permittivity changes.
- ch 7 [high] Quiz Q7: The answer says tangential E can jump in time-varying fields because changing magnetic flux makes ∮E·dl nonzero. In the boundary-condition limit the loop area and enclosed flux go to zero, so tangential E remains continuous. The time-varying jump is in tangential H due to surface current, not in tangential E.
- ch 7 [low] Figure: The figure text says normal E falls to 1.2 kV/m but never gives the starting normal E (3 kV/m), so the stated fall cannot be checked from the figure alone.
- ch 8 [low] Section 2, coaxial cable box: The box says 'b is the outer radius in m', but the prose and the standard definition say b is the inner radius of the outer conductor. A student may draw the wrong geometry or use the outer radius of the outer conductor.
- ch 8 [low] Quiz Q6 answer: 'the slab is pulled in and does the work' reverses who does the work. The field pulls the slab in and the field energy does the work; the slab gains kinetic energy.
- ch 8 [low] Worked example 1, steps 3–5 and answer: Results are quoted to 5–6 significant figures (531.24 pF, 6.3749 nC, 38.2493 nJ) although ε₀ is known to 4 significant figures. Over-precise answers lose marks in exams and hide the real accuracy.
- ch 8 [low] Quiz Q4 answer: The intermediate quantity 2πεL = 1.2517 × 10⁻¹⁰ is written without a unit, so the division by ln(b/a) looks dimensionally unclear.
- ch 8 [low] Section 2, concentric spheres box: Unlike the coaxial box, the spherical box never states the condition b > a for the formula to apply, so the (b − a) denominator has no stated sign.
- ch 8 [low] Section 1, third paragraph: The general argument says doubling Q doubles E 'everywhere between the plates', but this section is meant to cover all geometries, not just parallel plates.
- ch 9 [high] Lead: The reason given for needing boundary values is wrong: it says 'potential alone does not fix a field'. In fact E = −∇V, so a known potential V does fix the field completely. What boundary values fix is which potential out of infinitely many solutions of the differential equation is the physical one.
- ch 9 [low] Section 2, boundary values and uniqueness: The Neumann condition is presented as if specifying ∂V/∂n alone gives a unique solution. For a pure Neumann problem V is fixed only up to an additive constant, and the specified normal derivative must be consistent with the total enclosed charge (the flux condition). Without this, students may think Neumann alone pins down V.
- ch 9 [low] Section 1: 'V has no average-curvature excess at a point' is not a standard or clear statement of Laplace's equation.
- ch 9 [low] Section 3: 'The image charge is outside the real region, so it does not change the charge inside' is ambiguous — a reader can take 'charge inside' as the enclosed charge or the field.
- ch 9 [low] Figure spec: The first node is labelled with a volume charge density ρv but its note gives a point-charge value ('Q=1 μC, d=0.1 m'). Mixing the two models in one node is confusing.
- ch 9 [low] Worked example 1, answer line: The image charge is written as '-1e-06 C', which is not the style used elsewhere in the book and reads as computer output.
- ch 9 [low] Section 3, force formula: Writing Q²/(2d)² can be misread as Q²/(2d²) because of the missing brackets around the whole denominator.
