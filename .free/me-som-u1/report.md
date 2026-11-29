# me-som-u1: free-model run

- Book: `books/mech/me-som/me-som-u1.html`
- Status: ok
- Model calls so far: 33 (126,380 tokens in, 220,673 out), 6.5 minutes

## Checker

```
me-som-u1.html: 9 chapters, 16861 words, 10 figures, 162 KB
OK
```

## For the reviewer

- chapter 2: the figure cannot be drawn: series name "iron" is too long; shorten it
- chapter 2: the figure could not be drawn; a plain box diagram stands in for it

## Reviewer notes (after any revision)

- ch 1 [low] Section 1: The text defines σ as the limit of the normal force over area and then says 'This limit is the traction at the point'. Traction is a vector (limit of the full force vector over area); the limit shown is only its normal component. A student may later read 'traction' in the Beyond paragraph as a scalar normal stress.
- ch 1 [low] Figure 'From load to stress': The block shows σ = N/A with the note '159.15 MPa' but the figure never gives the diameter or area, so the number cannot be checked from the figure alone. It only matches the 20 mm rod in Worked example 1.
- ch 1 [low] Section 2: 'Report the word tension or compression when the sign is not enough' is unclear. It suggests the word may be left out in some answers, which is not what the exam traps and quiz answers require.
- ch 2 [high] Figure (plot spec and caption): The plotted steel curve contradicts the text. The elastic line runs to (0.0015, 300) and the plateau sits at 300 MPa, but the text and the worked example give the lower yield stress as 244.5 MPa. The peak is plotted at 500 MPa, while the text, the worked example and the figure's own aria description say about 448 MPa ('peak near 450 MPa'). A student reading the figure after the example will think the yield stress is 300 MPa and the ultimate is 500 MPa.
- ch 2 [low] Figure (cast iron series): The cast iron curve ends at 210 MPa, just above the 100–200 MPa tensile strength range the text gives for cast iron.
- ch 2 [low] Section 2, list of steps: The five bullet steps (measure diameter, load slowly, convert, read limits) start straight after the fracture paragraph with no lead-in, so it is not clear that this is the test procedure being summarised.
- ch 2 [low] Section 2, yield point paragraph: 'stretches by many percent at constant stress' overstates the yield plateau. For mild steel the plateau (Lüders strain) is roughly one to two percent of strain, not many percent, and the plotted plateau is even shorter.
- ch 2 [low] Section 3, first paragraph: Grouping concrete with cast iron and glass as having a curve that is 'nearly straight from the origin' does not match the standard concrete stress-strain curve, which is clearly curved well before its peak.
- ch 2 [low] Lead paragraph: Two unclear phrases: 'a UPI-machine housing' is not a recognisable object for most readers, and 'Every design code ... starts from this one curve' is loose, since designers start from the curve, not the codes.
- ch 2 [low] Section 4, last paragraph: 'Rolled steel is close to both; wood and rolled sheet are not' reads as if rolled sheet is not steel, which will confuse a reader.
- ch 2 [low] Quiz Q7, answer: The answer explains the choice by saying the low-elongation steel has 'higher yield strength', but the question only says the two steels have the same ultimate stress; nothing about yield strength was given.
- ch 3 [low] lead and Section 1: The lead calls the constant of proportionality in shear 'the modulus of elasticity', but G is standardly the shear modulus (modulus of rigidity). A student may read this as saying G is the same property as E.
- ch 3 [low] Section 1, G definition: E is defined as 'in MPa or GPa' but G is given only 'in GPa', although shear stresses and G are commonly quoted in MPa too.
- ch 3 [low] Section 1 and Section 3: Cross-references to 1.6 and to Unit 2 (Theories of failure) are plain text, so a phone reader cannot jump to them.
- ch 4 [high] Section 3, the sanity-check paragraph ('K is larger than E when ν is about 0.3 because 3(1 − 2ν) is about 1.2'): The claim is factually wrong and contradicts the chapter's own numbers. With ν = 0.3 the denominator 3(1 − 2ν) = 1.2, which is greater than 1, so K = E/1.2 ≈ 0.83E. Indeed the worked example gives K ≈ 166.7 GPa against E = 200 GPa, so K is smaller than E, not larger. The stated reason (denominator about 1.2) actually proves K < E, so the sentence is self-contradictory and will confuse students.
- ch 4 [low] Section 2, last paragraph ('A negative result below the normal range suggests a unit slip or a wrong material label'): The wording is muddled: a negative value is itself below the normal range, so 'a negative result below the normal range' reads as if two separate things are meant. A student may not see what to do with the check.
- ch 4 [low] Lead paragraph ('Design software then calculates G and K for shafts, pressure vessels and soil-like models'): Minor inconsistency with the rest of the chapter: everything here is for isotropic materials, and the Beyond section correctly says soil and rock are often anisotropic, so two constants are not enough.
- ch 5 [low] quiz Q3: The answer writes ε = 120/200000 without showing the unit conversion, so the numbers appear to mix MPa with GPa. A student may not see where 200000 comes from, even though the exam traps warn about exactly this.
- ch 5 [low] quiz Q7: The substitution e = σ/K = 50/83330 uses bare numbers; the units (MPa over MPa) are not shown, and 83330 is not identified as K in MPa.
- ch 5 [low] section 1: "Because both volumes carry the same unit, e has no unit" is slightly loose: the two quantities are the change in volume ΔV and the original volume V, and it is their ratio that is dimensionless.
- ch 6 [high] Figure caption: The caption says the 40 kN/60 kN split happens 'because steel has the larger AE'. In this very example A_cE_c = 9.425 × 10⁷ N is larger than A_sE_s = 6.283 × 10⁷ N, so copper is the stiffer material and copper correctly takes the bigger share (60 kN). The caption gives the opposite reason and contradicts both the numbers and the sentence 'The stiffer material takes the larger share'.
- ch 6 [low] Section 3: 'A_iE_i is its axial stiffness per unit length' clashes with Section 1, where the axial stiffness is defined as AE/L ('The quantity AE/L is the axial stiffness'). A student may read 'per unit length' as AE/L² and lose track of which group of symbols carries which units.
- ch 6 [low] Worked example 1, step 3: The line reads '100 000 × 6.283 × 10⁷ / 1.571 × 10⁸ = 40 000 N'. As written, standard order of operations divides by 1.571 and then multiplies by 10⁸, which gives a nonsense answer; the powers of ten need grouping.
- ch 6 [low] Quiz Q5 answer: 'raises the denominator and numerator but not exactly doubles the share' is loose: doubling A_c doubles only the copper term in the numerator and raises the sum in the denominator, so the share rises but by less than a factor of two. Read quickly, 'raises the denominator' sounds like the share falls.
- ch 7 [low] Lead: 'one part extends while the other contracts by the same amount' is true only for a bar of constant A and E. For a stepped bar the two deformations are not equal in magnitude; only their signed sum is zero, and the chapter later solves stepped bars.
- ch 7 [low] Section 3, first paragraph: 'A load P acts on the middle bar' is ambiguous. If the load is applied directly to the middle bar rather than to the rigid plate, the bars no longer share a common extension and the later compatibility step does not follow.
- ch 7 [low] Section 2, last paragraph: Adding the deformations of the segments of one stepped bar is called superposition. Superposition means adding the responses to separate loads acting alone; summing segment deformations of a single load is just the total deformation.
- ch 7 [low] Figure: The figure gives 30 kN at 200 mm from the left end but does not state the bar length L, so the reader cannot check R₁ = 20 kN and R₂ = 10 kN from the figure alone.
- ch 8 [high] Section 3 (heating a compound bar), formula and closing sentence: The sign convention is self-contradictory and the physical conclusion is reversed. The text says forces are taken with tension positive, but then writes σ_i = E_i(α_i ΔT − ε). With tension positive the elastic strain is ε − α_i ΔT, so the formula as printed is compression-positive. Because the printed formula is used, the closing claim comes out backwards: with α_aluminium > α_steel, ε lies between the two free thermal strains, so aluminium is held back and is in compression, and steel is stretched and in tension. The chapter says the opposite. A student who believes it will lose marks on any compound-bar question.
- ch 8 [high] Quiz Q6: The answer is reversed. Aluminium has the larger α, so it wants to grow more than the steel; the bond stops it, which puts aluminium in compression, while the steel is dragged out to the common length and is in tension.
- ch 8 [low] Lead: "A welded pipe can crack on a hot day" points the wrong way. Cracking needs tension, and a restrained member is in compression when heated and in tension when it cools, so the crack risk is on cooling, not heating.
- ch 9 [low] quiz Q4: The sentence 'A sudden load does work Pδ, twice as much' compares ½Pδ and Pδ at the same extension δ, which is fine inside the derivation, but a student can read it as 'the sudden case stores twice the energy of the gradual case with the same weight'. With the same weight the sudden case actually stretches twice as far and stores four times the energy (2P²L/(AE) against P²L/(2AE)).
- ch 9 [low] section 2, last line: 'When h is large, k is large: a small fall height can multiply the stress many times.' The two halves pull in opposite directions and the reader cannot tell which case is being described.
- ch 9 [low] sections 1 and 2: The symbol δ is used for three different quantities: the gradual extension PL/(AE) in Section 1, the sudden maximum extension 2PL/(AE) in the sudden-load paragraph, and the impact extension PdL/(AE) in the impact paragraph. Nothing tells the reader the symbol has been redefined.
