# ce-steel-u1: free-model run

- Book: `books/civil/ce-steel/ce-steel-u1.html`
- Status: ok
- Model calls so far: 26 (98,532 tokens in, 214,815 out), 6.3 minutes

## Checker

```
ce-steel-u1.html: 6 chapters, 11761 words, 7 figures, 127 KB
OK
```

## For the reviewer

- chapter 1: the figure cannot be drawn: tree is too wide (6 leaves); use fewer leaves or shorter labels
- chapter 6: the figure cannot be drawn: note "local buckling" runs off the right edge; shorten it

## Reviewer notes (after any revision)

- ch 1 [high] Worked example 1, step 1 and answer line: Step 1 labels 1.5 kN/m² × 5 m = 7.5 kN/m as the 'purlin load'. A purlin spans between trusses (span = truss spacing = 5 m) and its tributary width is the purlin spacing (1.2–1.5 m), so the purlin load is about 1.5 × 1.25 ≈ 1.9 kN/m, not 7.5 kN/m. The 7.5 kN/m figure is the load per metre along the truss, which is why step 2 then gives the right 180 kN. The answer line repeats the wrong label ('the shed purlin carries 7.5 kN/m').
- ch 1 [high] Quiz Q3: The question asks for 'the load per metre on a purlin', but the purlin spacing is not given, so the purlin load cannot be found. The answer 1.2 × 4 = 4.8 kN/m uses the 4 m truss spacing, which gives the load per metre along the truss, not on a purlin.
- ch 1 [high] Exam traps, trap 4 (mixing units): The trap says the roof load in kN/m² 'must be multiplied by both the purlin spacing and the truss spacing to get the total load on one truss'. That is wrong: the tributary area of one truss is truss span × truss spacing, so the total is w × L × truss spacing. Purlin spacing enters only the purlin design.
- ch 1 [low] Section 2, formula d ≈ L/20: The single ratio is applied to plate girders as well as rolled beams. Plate girders are normally much deeper, about L/10 to L/12, so a student applying L/20 to a 30 m plate girder would pick a girder far too shallow.
- ch 1 [low] Quiz Q1 answer: The question asks for one typical span for each family, but the tower entry gives a height (20–100 m tall) instead of a span.
- ch 2 [high] Section 1, grades paragraph: Fe 540 is given as fu = 550 MPa. By the chapter's own rule ("In all these names, the number is fu in MPa") and in IS 2062, the number 540 is the minimum tensile strength, so fu = 540 MPa, not 550 MPa. The stated 550 also contradicts the sentence that follows it.
- ch 2 [high] Quiz Q1: The answer says fu for Fe 540 is 550 MPa, repeating the wrong value and again contradicting the rule that the grade number equals fu.
- ch 2 [high] Figure (stress–strain plot): The Fe 410 curve reaches 410 MPa at 10 % strain, stays flat to 16 %, then climbs to 520 MPa at 22 %. fu = 410 MPa is the peak of the curve, so the stress can never rise above it; after the peak the curve must fall as the section necks. The plotted curve wrongly shows a second rise beyond fu.
- ch 2 [low] Section 2, properties list (hardness): "It rises with carbon and warns of cracking during bending or welding" is loosely worded; students may read it as hardness detecting cracks rather than hardness raising the risk of them.
- ch 3 [high] worked example 1, steps 1–5 and answer: The data are physically impossible. For any section, I = ∫y² dA with |y| ≤ ymax, so I ≤ ymax²A and therefore r = √(I/A) can never exceed ymax. Here rx = √(1.25×10⁸/5000) = 158.1 mm is larger than the stated ymax = 150 mm, so the numbers cannot belong to any real section. A student who checks this gets a contradiction and loses trust in the method.
- ch 4 [high] Figure (load-factor table), row C2: C2 shows the wind factor as 1.5. But the combination 1.2(DL + LL ± WL) applies 1.2 to wind as well. The 1.5 wind factor belongs to 1.5(DL ± WL). Q6 uses 1.2 on WL, so the table contradicts the text and the quiz.
- ch 4 [high] Section 2, list of main combinations: The list omits the standard IS 800 combination 1.5(DL ± WL), wind with dead load only and no live load. This case can govern for wind on frames with low live load, so the design envelope is incomplete.
- ch 4 [high] Section 1, roof load path sentence: The sentence reverses the roof load path: a truss does not carry load to purlins and then to trusses. Roof sheeting goes to purlins, purlins to trusses, trusses to columns.
- ch 4 [low] Section 2, formula: The formula 'Design effect = Σ γf Fk' equates an effect such as bending moment or shear to a sum of loads, which is dimensionally inconsistent.
- ch 5 [high] Figure, edge from node d ('LSM: factored loads') to node f ('Serviceability check'): The diagram makes the serviceability check come out of the factored loads. In limit state design the serviceability limit states are checked with service (characteristic) load combinations, where the load factor is 1.0, not with the γf-factored collapse loads. A student reading the figure will apply collapse load factors to deflection checks.
- ch 5 [low] Worked example 1 and Quiz Q4: Both use the full gross area with no mention that a real tension member is also checked for net-section rupture (Anet fu/γm1 in limit state, permissible stress on net effective area in working stress), and block shear. As written, a student may think gross yielding is the only tension check, and that the LSM strength found here is the member's full capacity.
- ch 5 [low] Quiz Q6: The answer stays vague ('avoid over-conservatism'). The concrete reason the section can be lighter is that the limit state design strength for yielding, fy/γm0 = 250/1.10 = 227 MPa, is larger than the working stress permissible 0.6 fy = 150 MPa, so the same factored load needs a smaller area.
- ch 6 [high] Quiz Q3 (and Section 2): Q3 treats Fe 540 steel as having fy = 540 MPa and computes ε = √(250/540) = 0.68. In Indian practice Fe 540 is a grade named for its ultimate tensile strength; its yield stress is 410 MPa (for ordinary thicknesses), which is exactly what the second exam trap implies ("plastic in Fe 410 can become semi-compact in Fe 540" at ε = 0.78). The quiz answer contradicts the exam trap and gives a wrong material property.
- ch 6 [low] Quiz Q1: The question asks for the classes "in order of decreasing b/t limit", but the answer lists plastic first (limit 9.4ε, the smallest) and slender last, which is increasing order. The answer as printed does not match the wording of the question.
- ch 6 [low] Section 2 table: The limits 9.4ε, 10.5ε and 15.7ε are the values for an outstand flange of a rolled I-section. A welded/built-up I-section must satisfy smaller limits (8.4ε, 9.5ε, 14.7ε), and the table does not say which case it covers, so students may apply the rolled limits to a plate girder flange.
- ch 6 [low] Section 2: "Outstand" is used before it is defined; a first-time reader may not know it means a plate element supported along one edge only, which is why its b/t limits are tighter than those of an internal element.
