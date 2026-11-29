# me-som-u2: free-model run

- Book: `books/mech/me-som/me-som-u2.html`
- Status: ok
- Model calls so far: 32 (126,273 tokens in, 279,834 out), 5.9 minutes

## Checker

```
me-som-u2.html: 9 chapters, 16661 words, 10 figures, 169 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [high] Section 2, classification bullets: The bullets tie each state to specific indices: 'Uniaxial: only σ₁ ≠ 0' and 'Biaxial: σ₁ and σ₂ ≠ 0, σ₃ = 0'. Because the chapter orders stresses algebraically (σ₁ ≥ σ₂ ≥ σ₃) and says just above that compression becomes σ₃, a bar in axial compression has only σ₃ ≠ 0 and a biaxial compression state (both in-plane principals compressive, plane stress) has σ₁ = 0 with σ₂ and σ₃ nonzero. Under the bullets as written those states would not be called uniaxial or biaxial, contradicting the lead ('name the state by how many of its three principal stresses are nonzero') and exam trap 4.
- ch 1 [low] Figure notes: The node notes repeat the index-based wording ('only σ₁ ≠ 0', 'σ₁, σ₂ ≠ 0'), so the figure also fails to cover uniaxial or biaxial compression.
- ch 1 [low] Exam traps, trap 3: The claim that reversing the shear sign 'flips the sign of the maximum shear stress' is misleading: the maximum shear stress is the magnitude (σ₁ − σ₂)/2 = 25 MPa and is unchanged; only the sense of shear on a given plane reverses.
- ch 1 [low] Section 2 and Section 3: The symbol p is used twice with opposite meanings: first as the magnitude of a hydrostatic squeeze (σ₁ = σ₂ = σ₃ = −p), then as the mean normal stress p = (σx + σy + σz)/3, which equals −p for that squeeze.
- ch 2 [low] Section 2 and Quiz Q7: The text calls equal biaxial tension (σx = σy, σz = 0) 'hydrostatic' and says 'every plane has σn = σx and τ = 0'. That is true only for cuts whose normal lies in the x-y plane. A cut normal to z has σn = 0, and cuts inclined to z carry shear (maximum σ/2), so a student can carry a wrong 3-D picture away.
- ch 2 [low] Beyond: 'A crack, which is a plane with zero normal' is ambiguous and technically wrong as written: the crack plane is a free surface, so the normal stress on it is zero; its normal vector is not zero.
- ch 2 [low] Figure: The y-axis label is 'stress / σ₀' but σ₀ is never defined in the text, which uses σx. A student cannot tell what the plotted ratios are normalised by.
- ch 2 [low] Worked example 1, step 1 and step 4: The signed result τ = −51.96 MPa follows only if the plane normal is taken at +30° counterclockwise from +x, because +t (and hence the sign) depends on the sense of n. The example gives 30° without stating the sense, so the negative sign is not determined by the data given.
- ch 2 [low] Section 2, τ formula description: The definitions list gives σn 'in Pa' but gives no unit for τ or τxy, and does not say that σn is positive in tension, so the sign meaning of the normal-stress result is left implicit.
- ch 3 [high] Section 1, the sentence beginning 'Spin the element clockwise by θ': The transformation formulas below use θ measured counterclockwise from old x to new x′. If the element itself is spun clockwise by θ, the new x′ face normal lies at −θ from old x, so substituting +θ gives the wrong signs, especially for τx′y′. This contradicts the worked example and Q5, where a clockwise turn of the axes uses θ = −30°.
- ch 4 [high] Section 2, 3D ordering paragraph: Two problems. First, 'For plane stress, σ3 = 0' clashes with the ordering σ1 ≥ σ2 ≥ σ3 just defined: after ordering, σ3 is zero only when both in-plane principal stresses are positive. Second, 'If they have the same sign, the absolute maximum is σmax/2' is wrong when both are negative. With σ1 = 0, σ2 = −20 MPa, σ3 = −40 MPa, σmax/2 = 0, but the true τabs = (0 − (−40))/2 = 20 MPa.
- ch 4 [high] Exam traps, trap 4: The trap says 'For plane stress with σ3 = 0 ... if both are negative, τabs = |σ3|/2', which gives |0|/2 = 0. It contradicts itself and contradicts the correct answer to Q4, where the same case gives |σ|/2.
- ch 4 [low] Lead: 'They are the largest and smallest normal stresses in that plane' is ambiguous: a plane carries a single normal stress, so a student may read 'in that plane' as 'on that one plane'.
- ch 4 [low] Beyond: 'Photoelasticity makes principal stress directions visible as fringes' is not accurate: fringe order gives the principal stress difference (the maximum shear), and the principal directions come from the isoclinics.
- ch 4 [low] Beyond: 'Solvers find the 3×3 tensor eigenvalues without the cubic by formula' is garbled; the reader cannot tell what is meant.
- ch 5 [low] Section 1 and Section 2 (2θ rule): The chapter never states the positive sense of τxy, and never states which way to rotate 2θ on the circle. With τ plotted positive upward and X = (σx, τxy), the worked example reaches the σ1 point by rotating clockwise from CX while the physical plane is at +22.5° counterclockwise. A student who copies the usual 'rotate 2θ in the same sense as θ' rule will land on the wrong point and read the stresses of the wrong plane.
- ch 5 [low] Quiz Q3 answer: 'Doubling keeps opposite faces 180° apart on the circle' is wrong. Two opposite faces of the element are 180° apart in the material and are the same plane, so they fall on the same point of the circle. The reason doubling matters is that perpendicular planes (90° apart in the material, e.g. the x-face and the y-face) become 180° apart on the circle, i.e. opposite ends of a diameter.
- ch 5 [low] Lead and Section 2 (cross-references): The lead points to 'the formulas from 2.4' for the transformation equations, but Section 2 says the first invariant comes 'from 2.3 Plane stress transformation'. Both cannot be the chapter that carries the same transformation equations. The references are also plain text rather than chapter links.
- ch 6 [high] Quiz Q5: The suggested cause is wrong. Using γxy instead of γxy/2 changes only R, not the average, so ε1 + ε2 = 2 × average = εx + εy still holds exactly. The check ε1 + ε2 = εx + εy can never detect a half-shear mistake, so the answer sends the student after the wrong error.
- ch 6 [low] Section 3: "or test strains to stresses" is unclear — "test" reads like a typo and a phone reader may stumble.
- ch 7 [high] Section 2, last sentence about the principal direction: The statement 'If εx = εy, any pair of perpendicular axes is principal and θp is not fixed' is wrong as written. When εx = εy but γxy ≠ 0, tan 2θp = γxy/(εx − εy) blows up, so 2θp = 90° and the principal axes are fixed at 45° to the x axis. The principal directions are indeterminate only when εx = εy AND γxy = 0, i.e. the strain state is isotropic in the plane.
- ch 8 [high] Exam traps, last bullet (MPa/GPa): The claim that one term left in GPa 'shifts the equivalent stress by a factor of 1000' is wrong. The three squared differences are added, so a single term entered 1000 times too small is simply lost in the sum; the answer is not 1000 times too small or too large. A student may believe the fix is to multiply or divide the final result by 1000.
- ch 8 [low] Section 2, first paragraph: The text says Rankine failure is 'σ1 ≤ σy' in tension, but the formula box and the fourth exam trap both use the ultimate strength σu for brittle materials. The same symbol is used for two different strengths in one section.
- ch 8 [low] Figure, node 'Rankine': The node note reads 'σ1 ≤ σy', but the diagram is about brittle materials, where the chapter itself compares with σu. This contradicts the table and the formula box.
- ch 8 [low] Section 2, formula box: One ultimate strength σu is used for both tension and compression. Brittle materials such as cast iron have a compressive strength several times their tensile strength, so the compression check as written is far too harsh and misstates the standard Rankine condition.
- ch 8 [low] Worked example 1, answer line: Saying von Mises 'is the least conservative of the three here' next to n = 2.31 is easy to misread, because many students take 'conservative' to mean the largest factor of safety. Here the highest n comes from the least severe equivalent stress.
- ch 9 [high] Quiz Q4: The powers of ten are written without superscripts, so the printed numbers read 150 × 106 and 200 × 109. As written the arithmetic gives about 0.22, not −0.000225, and a student copying the line will get a wrong value.
- ch 9 [high] Beyond: It says full 3D elasticity adds three more compatibility equations. Three-dimensional strain compatibility needs six equations in all, not three more than the single 2D one.
- ch 9 [low] Figure: The chain u, v → Derive → Strains → Compat. → Equilibrium suggests equilibrium is obtained after compatibility by another derivation step. Equilibrium and compatibility are independent requirements on two different fields, not stages of one flow.
