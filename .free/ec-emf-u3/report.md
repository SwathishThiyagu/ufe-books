# ec-emf-u3: free-model run

- Book: `books/ece/ec-emf/ec-emf-u3.html`
- Status: ok
- Model calls so far: 26 (96,375 tokens in, 223,935 out), 4.6 minutes

## Checker

```
ec-emf-u3.html: 9 chapters, 16914 words, 10 figures, 168 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [high] Section 1, Direction paragraph (and repeated in the bullet-free step list context): The right-hand rule is stated wrongly. 'Point the right-hand thumb along I dl and curl fingers toward r; the curl direction gives dB' is not a valid rule: with the thumb on I dl the fingers already curl around the element, and dB is perpendicular to both dl and r, not along any curl. A student following this cannot get the direction.
- ch 1 [high] Quiz Q6: The answer repeats the incorrect direction rule from Section 1 (thumb along I dl, curl toward r, 'curl direction gives dB'), so a student who revises from the quiz learns the wrong rule and it contradicts the worked example, where dB is found from the cross product.
- ch 1 [low] Section 2, circular loop formula: The exponent is written as '3/2' after the bracket without a superscript, so μ₀ I a²/[2(a² + z²)3/2] can be read as multiplying by 3/2 instead of raising to the power 3/2.
- ch 1 [low] Worked example 1, step 4: The intermediate constant is given as a bare number with no unit, though it is multiplied by a quantity in m² to give tesla. Its unit is T/m².
- ch 1 [low] Exam traps, first bullet: 'The denominator has r³ because r is a vector' is loose reasoning; the vector property alone does not fix the power. The real reason is that the numerator uses the full vector r, of magnitude r, so one power of r cancels when r̂ = r/r is used.
- ch 2 [low] Section 1, point form of the law: The note calls J 'the free current density in A/m² at a point inside the loop'. The point form has no loop in it; J is the density at the same point where the curl is taken, and saying 'inside the loop' can make a student think the loop still matters in the differential form.
- ch 2 [low] Figure (B against r for a 10 A wire): The series is labelled B = 2e-4/x with no units given. That constant is correct only because r is plotted in centimetres; in SI the same field is B = μ0I/(2πr) = 2×10⁻⁶/r with r in metres. A student who reworks the numbers in SI will get a factor of 100 mismatch.
- ch 2 [low] Section 3, toroid: The toroid paragraph handles the core and the region outside the ring, but never says what happens in the hole (r less than the inner radius), where the loop encloses no current. This is a common exam question and the omission leaves the picture incomplete.
- ch 2 [low] Section 2, infinite current sheet: The text says the field is parallel to the sheet and opposite on the two sides, but not which way it points relative to K, which is the part students get wrong in the exam.
- ch 3 [low] Section 2 (and the μ0 description in Section 1): The text calls 4π×10−7 H/m the 'exact SI value' of μ0. Since the 2019 SI redefinition, μ0 is no longer exact; it is an experimental constant whose value equals 4π×10−7 H/m only to about 10 digits. A strict reader will mark the word 'exact'.
- ch 3 [low] Section 3, last line: 'In a linear medium, ∇×B = μJ' is only true when μ is also uniform. If μ varies with position, ∇×(μH) brings an extra (∇μ)×H term.
- ch 3 [low] Figure (B and H relation): The arrow from 'B flux density' to 'Linear medium (μr = 300)' suggests B produces the medium. Physically μr is a property of the material that links H to B; it is not a downstream result of B.
- ch 3 [low] Section 1, last paragraph: 'H lets you compute from the coil current first, then add the material response through M' is grammatically loose: compute what, and from what? A student may not follow which quantity is found first.
- ch 4 [low] Section 1: "A points along the current that creates it" is stated as a general rule. It holds only for highly symmetric sources such as a straight wire or a circular loop; for an arbitrary current distribution the vector potential is not parallel to J.
- ch 4 [low] Section 1: "Each Cartesian component of A obeys ∇²A = −μ0J" is stated before any gauge is fixed. Component-wise Poisson equations follow only after ∇·A = 0 is imposed, since in general ∇²A = ∇(∇·A) − μ0J.
- ch 4 [low] Exam traps, first trap: "changes every component of A" is an overstatement: adding ∇χ may leave one or more components of A unchanged in a given problem, so a student may think a component that did not change is automatically gauge-independent.
- ch 4 [low] Worked example 1, step 3: "the field point lies inside the reference radius" is vague wording for a radius, and the reason given is imprecise: the positive sign comes from the logarithm being negative at r < r0 together with the minus sign in front of the formula.
- ch 5 [high] Section 3, last paragraph of torque discussion: The MRI receive coil is listed as an application of magnetic torque on a current loop. A receive coil works by Faraday induction (a changing flux induces an EMF in the coil); the torque on it is not the operating principle and is negligible.
- ch 5 [low] Section 3, non-uniform field paragraph: 'This force pulls a dipole towards stronger field' is only true when m is parallel to B. A dipole with m antiparallel to B is pushed towards the weaker field, so the sentence as written contradicts the U = -m·B result given just above.
- ch 5 [low] Worked example 1: The dry-run table is empty (no head, no rows), so the example shows no check of the arithmetic or of the direction.
- ch 6 [low] Section 2, diamagnetic bullet: The bullet says χm is 'about −10⁻⁵' and then lists bismuth as an example. Bismuth is the strongest common diamagnet, with χm of the order of −10⁻⁴ (about −1.7×10⁻⁴), roughly ten times larger than the quoted figure. A student may carry away the wrong magnitude for bismuth.
- ch 6 [low] Section 3, hysteresis paragraph: 'The loop area represents energy lost as heat per cycle' is incomplete: the loop area in a B-H plot gives energy lost per unit volume per cycle (J/m³ per cycle), not the total energy of the core. Students often quote it as total energy for a core of any size.
- ch 6 [low] Section 2, diamagnetic bullet: 'Dipoles oppose the field' is loose for a diamagnet, which has no permanent dipoles. The effect comes from induced atomic currents (Lenz's law on orbital motion). Left as written, it invites the wrong picture of pre-existing dipoles turning around.
- ch 6 [low] Figure / Section 3 numbers: The plotted curve is not smooth: the last stretch (1910 A/m → 2500 A/m, slope ≈ 1.4×10⁻⁴ T per A/m) is steeper than the previous one (1200 → 1910, slope ≈ 1.1×10⁻⁴ T per A/m). On a saturation curve the slope should keep falling, so the drawn curve shows a small kink.
- ch 7 [high] Section 3, component check after n̂ × (H₁ − H₂) = K: The component result is wrong in sign. With n̂ = ẑ and K = Kx x̂, the x̂-component of ẑ × (H₁ − H₂) is −(H1y − H2y), so the equation gives −(H1y − H2y) = Kx, i.e. H2y − H1y = Kx. The text writes H1y − H2y = Kx, which contradicts the vector formula in the same paragraph and also contradicts the correct working of Quiz Q6 (where K = 5x̂ and H1t = 3ŷ give H2y = 8, i.e. H2y − H1y = +5).
- ch 7 [high] Worked example 1, problem statement: The statement is garbled: "The plane y = 0 separates air (y r = 4 (y > 0)." The permeability of each side, and which side is air, is lost, so the student cannot set up the problem even though the numerical steps later assume air for y < 0 and μr = 4 for y > 0.
- ch 7 [high] Quiz Q5, problem statement: Same garbling as the worked example: "The plane y = 0 separates air (y r = 9 (y > 0)." Neither side's permeability is stated, yet the answer needs air on one side and μr = 9 on the other.
- ch 7 [low] Section 3, sentence introducing surface current in the loop: "Then Ienclosed = K · (loop normal) × L" is malformed: a stray ×, and "loop normal" is not defined. What is meant is the component of K along the normal of the loop's flat face, multiplied by the length L.
- ch 7 [low] Section 3, sentence after the component check: "Only the part of K perpendicular to that tangential H causes the jump" and "A K parallel to the tangential H changes nothing there" are muddled. A surface current always produces a jump; the jump vector in H_t is perpendicular to K, so a K parallel to a given tangential H component leaves that component unchanged but creates a jump in the perpendicular component.
- ch 8 [low] Section 2, Toroid and the table row for the toroid: The toroid result L = μN²A/(2πr) uses H = NI/(2πr) at the mean radius, which is only valid when the core cross-section is small compared with r², so that H is nearly uniform across it. The solenoid's assumption (l much larger than √A) is stated, but the toroid's is not, so a student may apply the formula to a fat toroid.
- ch 8 [low] Worked example 1, output line: The output is two bare numbers, 2.513 and 5.027, with no units and no labels. A student cannot tell which number is the inductance and which is the energy, and both could be read as H or J.
- ch 8 [low] Exam traps, fourth trap: The sentence 'the field is still set by the source through H = NI/l and B = μH' reads as if B is fixed by the source alone; in fact B changes with the core. 'The energy density grows in proportion to L' can also be misread as growth with current rather than with μ at fixed current.
- ch 8 [low] Section 2, Coaxial cable: 'Outer inner radius b' is easy to misread as the outer radius of the cable. b is the inner radius of the outer conductor, that is the outer edge of the dielectric.
- ch 9 [low] Worked example 1, step 1 and step 2: The iron path length is taken as the full 40 cm even though 1 mm of that mean length is the air gap, so R_core is very slightly too low. The exam traps later insist the core length must be the iron path only, which contradicts the example as written.
- ch 9 [low] Section 3, second paragraph: "Resistance depends on material and geometry, but reluctance also depends on μ" is a false contrast: reluctance depends on material (μ) and geometry (l, A) in exactly the same way as resistance depends on ρ, l and A. The real difference is that μ changes with B while ρ is nearly constant.
- ch 9 [low] Quiz Q4, answer: The expression 1/(1/2×10⁵ + 1/4×10⁵) is ambiguous: a student can read 1/2×10⁵ as 5×10⁴ instead of 1/(2×10⁵).
- ch 9 [low] Section 1: "The unit is the ampere-turn (A·t), often written A" can be misread as saying mmf is measured in amperes of current. The statement is true but under-explained for a reader whose first language is not English.
