# ce-geo-u6: free-model run

- Book: `books/civil/ce-geo/ce-geo-u6.html`
- Status: ok
- Model calls so far: 39 (140,726 tokens in, 314,900 out), 5.2 minutes

## Checker

```
ce-geo-u6.html: 9 chapters, 17024 words, 10 figures, 169 KB
OK
```

## For the reviewer

- chapter 9: the figure cannot be drawn: tree is too wide (6 leaves); use fewer leaves or shorter labels
- chapter 1: the figure cannot be drawn: tree is too wide (6 leaves); use fewer leaves or shorter labels

## Reviewer notes (after any revision)

- ch 1 [low] Section 2, auger boring paragraph: "the sample is washed" is ambiguous — a student may think the sample is being cleaned, when the point is that the soil cannot be recovered at all.
- ch 1 [low] Section 3, piston sampler sentence: "keeps a piston closed" reads oddly; the piston does not close, it seals the bottom of the tube.
- ch 1 [low] Section 2, wash boring paragraph: "It cannot prove rock" is vague — the real limitation is that the bit will not cut rock or boulders, so rock depth cannot be established.
- ch 2 [high] Quiz Q7 (and its answer): The question asks why a raft needs deeper exploration than an isolated footing 'of the same width'. If the width is the same, the rule D = Df + 1.5B gives the same depth, so the answer cannot follow from the question. The answer only works because a real raft is much wider than a footing, which the question denies.
- ch 2 [low] Section 2, 'Firm stratum' bullet: 'Log the full thickness of the firm layer below it' can be read as drill through the whole firm layer, which could be tens of metres of stiff clay or rock and is not what is done. The intended point is to prove the layer is thick enough, not to bottom it.
- ch 2 [low] Section 1, paragraph on codal minimums: The paragraph first says most codes ask for at least three boreholes on a building site, then says a single-storey house 'may be covered by one hole'. Back to back, the two sentences read as a contradiction, and a student cannot tell what the minimum is.
- ch 2 [low] Figure, bore log BH-1: The chapter requires the strata column to give soil name, colour and consistency or density, but the log shows only 'Fill', 'Clay', 'Sand'. The caption then calls the clay 'soft clay', a description the log itself never carries.
- ch 3 [low] Lead: "They are used in every site investigation" overstates practice: SPT and CPT are common, but rock sites, very small jobs and gravel sites may use other methods, so a student may read this as a rule.
- ch 3 [low] Section 1, dilatancy correction: The correction is written with plain N but the chapter has just defined N₆₀ and N₁,₆₀, so it is unclear whether the check "N greater than 15" and the N inside N_corr = 15 + 0.5(N − 15) refer to the field N or a corrected value.
- ch 3 [low] Section 1, overburden correction: C_N ≈ √(100/σ′_v) has no upper limit, and at shallow depth (small σ′_v) it gives very large values, which over-corrects near the surface.
- ch 3 [low] Section 3, first paragraph: "A soft clay gives low q_c and low f_s" sits next to the earlier statement that clays give higher R_f, so a student may conclude soft clay looks like sand. The point is the ratio, not f_s alone.
- ch 4 [low] Lead: The lead says a vane, dilatometer or pressuremeter 'is pushed into the soil'. This is wrong for the pressuremeter, which is lowered into a prepared borehole and expanded against the wall; Section 2 itself says so.
- ch 4 [low] Lead: 'Both are fast and cover more ground than boreholes' is misleading. Only geophysics covers area cheaply; a vane, DMT or PMT test is a point measurement representing a small volume, as Section 2 correctly states.
- ch 4 [low] Section 2, DMT paragraph: The first DMT reading is described only as 'the pressure to lift the membrane'. The standard A-reading is the pressure needed to lift the membrane off its seat by 0.1 mm; without this the student cannot tell what the reading measures.
- ch 4 [low] Section 1, radar paragraph: The method is called 'ground probing radar'. The standard name in most textbooks and codes is Ground Penetrating Radar (GPR); a student searching the literature may not connect the two.
- ch 4 [low] Section 3 and Exam traps: Cross-references to the other chapters appear as plain text ('see 6.3', '6.6 and 6.7') instead of links, so a phone reader cannot jump to them.
- ch 5 [high] Section 3, formula paragraph (and Quiz Q5 answer): The water-table rule is stated backwards. The γ in Rankine's formula is the unit weight of the soil above the base, not below it. If the water table sits exactly at the base, the soil above the base is still moist/dry and γ must not be replaced; the submerged unit weight γ′ applies when the soil above the base is below the water table (worst case: water table at ground surface). A student will apply γ′ to the wrong case and get the wrong depth.
- ch 5 [low] Exam traps, third bullet: 'Strap footing is not a combined rectangular footing' reads as if a strap is not a combined footing at all, which contradicts Section 2 and the figure, where a strap is drawn as a form of combined footing.
- ch 5 [low] Exam traps, second bullet: 'For soil below the water table, use γ′ not γ' is loosely worded, because the formula's γ refers to soil above the base of the footing.
- ch 6 [high] Section 2, water table bullet ("at base level or higher"): The surcharge split is reversed. With d₁ defined as the water table depth below ground, the soil from ground to depth d₁ is above the water table and carries bulk γ, and only the soil from d₁ to D_f is submerged and carries γ′. The chapter writes γ(D_f − d₁) + γ′d₁, which gives γD_f when the water table is at ground surface (d₁ = 0) instead of the correct γ′D_f. The expression is upside down.
- ch 6 [low] Section 2 ("Safe bearing capacity is q_ult divided by a factor of safety") and worked example step 7: The chapter calls q_ult/3 the safe bearing capacity while standard texts define safe (gross) bearing capacity as net safe + surcharge, q_s = q_nu/F + γD_f. Here q_ult/3 = 568.7 kPa but 559.7 + 27 = 586.7 kPa, so a student who learned the standard relation sees two different 'safe bearing capacities' and the numbers do not add up.
- ch 6 [low] Section 1, second paragraph: "Terzaghi named three failure modes" attributes punching shear to Terzaghi. Terzaghi's original classification is general shear and local shear; punching shear was added later by other researchers. A student quoting this in an exam may be marked down.
- ch 6 [low] Exam traps, second trap (water table): "the surcharge term needs the submerged depth reduced as well" is unclear and, read literally, wrong — nothing about the depth is reduced; only the unit weight of the submerged part changes.
- ch 6 [low] Beyond: IS 8009 is the code for calculating settlement of shallow foundations; it does not introduce limit-state design with separate soil and load factors. Linking it with Eurocode 7 as a partial-factor code is a wrong code attribution.
- ch 7 [high] Section 3: The shear-safe pressure is defined as qs = qu,p/F using the plate ultimate pressure. For a footing in sand this is wrong: the plate ultimate pressure must first be corrected to footing width, qu,f ≈ qu,p(Bf/Bp), before dividing by F. In clay qu,f≈qu,p, but the general statement is incorrect.
- ch 7 [high] Section 1: The termination criterion 'settlement reaches about 10% of the plate width' is not the standard plate load test criterion and for a 600 mm plate means 60 mm settlement. Standard practice/IS 1888 stops at about 25 mm settlement or when the curve plunges/shows no further settlement.
- ch 7 [high] Section 3: The permissible settlement values '25 mm to 40 mm for isolated footings' are used as total settlement limits. IS 1904 total settlement limits are typically 50 mm on sand and 75 mm on clay for isolated footings; 25–40 mm are commonly differential settlement limits.
- ch 7 [low] Section 1 and Quiz Q1: The plate size list omits 750 mm, which is also a standard/common plate size in plate load tests; the quiz answer is therefore incomplete.
- ch 7 [low] Section 2: The literal placeholder '[formula]' appears before the sand settlement equation and would print as text.
- ch 8 [low] Section 1, first paragraph: 'Si happens as the soil distorts without volume change' is only strictly true for saturated clay under undrained loading. In sands and dry soils immediate settlement involves some volume change (densification), so a student may over-generalise.
- ch 8 [low] Figure: The rigid branch is labelled 'Parabolic' as if that were always the shape. The text correctly says the shape depends on soil type: on sand the rigid-footing pressure is parabolic with the maximum at the centre, but on saturated clay it is saddle-shaped with larger pressures near the edges. The figure contradicts the text.
- ch 8 [low] Figure: Two symbols are used for the same quantity: the root says 'contact q = 125 kPa' and the flexible branch says 'p = 125 kPa'. Only q is defined in the text, and p is not defined anywhere.
- ch 8 [low] Exam traps, bullet 4: 'm²/MN needs a factor of 1000' does not say whether to multiply or divide. Since 1 m²/MN = 0.001 m²/kN, a value in m²/MN must be divided by 1000 to use with Δσ in kPa and H in m.
- ch 8 [low] Section 2, rigid footing paragraph: The text says the rigid-footing pressure is non-uniform but never states that its average still equals P/A. A student may conclude that q = P/A fails for rigid footings.
- ch 8 [low] Section 1 and Section 3 (references to 'Unit 3, ...', 'Unit 7, ...', 'see 6.9'): Cross-references to other chapters are written as plain text while the house style is a link, so phone readers cannot jump to them.
- ch 9 [low] Worked example 1, step 3 (and the figure note): The adopted 6.0 m length is centred at x = 3.0 m, so its edges fall at x = 0 and x = 6 m. The 800 kN column then sits exactly on the edge of the footing. A real column has width, so half of it would lie outside the base and there would be no projection to develop bearing and punching resistance.
- ch 9 [low] Worked example 1, steps 4–6: The example uses only the two column loads, yet the exam traps warn that footing self-weight and backfill must not be forgotten. With adopted area 13.5 m², a 0.5 m thick footing weighs about 170 kN, which raises the pressure to roughly 160 kPa, above the 150 kPa allowable. The 1.85 kPa margin shown is thinner than it looks.
- ch 9 [low] Exam traps, third bullet: 'On weak soil these loads can be a large part of the total' is loose. Self-weight and backfill are a share of the total on any soil; what makes them big is that weak soil gives a low allowable pressure, hence a large footing area, hence a large self-weight.
- ch 9 [low] Exam traps, fourth bullet: 'It transfers moment between footings; it is not designed to press on soil uniformly' understates the point. The strap beam is normally detailed so that it bears on no soil at all (it is kept clear or its soil reaction is ignored); only the two footings bear.
