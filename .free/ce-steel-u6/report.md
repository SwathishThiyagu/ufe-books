# ce-steel-u6: free-model run

- Book: `books/civil/ce-steel/ce-steel-u6.html`
- Status: ok
- Model calls so far: 23 (74,083 tokens in, 189,276 out), 4.8 minutes

## Checker

```
ce-steel-u6.html: 7 chapters, 12797 words, 8 figures, 129 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [high] Section 3 (joint method): The reactions of a simply supported truss cannot be found from ΣV = 0 and ΣH = 0 alone. ΣV gives only the sum R₁ + R₂, so a student following this step is stuck with two unknowns and one equation.
- ch 1 [high] Section 2 and worked example, step 1: Wind pressure acts normal to the roof surface, so w_n is a pressure per m² of sloping surface, not per m² of plan. The sentence 'The slope tan θ = 1/4 is not used because D, L and p are already given on plan' is therefore wrong: p is the basic wind pressure and is never 'on plan'. The slope also enters dead load, because sheet weight is quoted per m² of actual sheet.
- ch 1 [low] Section 1 and worked example: The symbol L is used for two different things: span in metres (Section 1, L = 12 m) and live load in kN/m² (Section 2, L = 0.75). The same paragraph contains both, so '1.5(D + L)' can be misread as adding 12.
- ch 1 [low] Section 1 and Quiz Q1: 'Purlins run along the ridge' suggests purlins sit at the ridge. Purlins run parallel to the ridge, at intervals up the slope, and only the ridge purlin lies at the ridge.
- ch 1 [low] Figure, purlin block: The note 'Purlins — spacing set by truss' is wrong. Truss spacing sets the purlin span; the purlin spacing is set by the spanning capacity of the roof sheet.
- ch 1 [low] Quiz Q3: The reason given, 'avoids counting the same roof twice', is unclear and not the real reason. The real reason is that the load intensities are quoted per m² of plan, so total load = intensity × plan area; multiplying a plan intensity by the longer sloping area over-counts by 1/cos θ.
- ch 1 [low] Section 3: 'Diagonals change sign near mid-span' is vague. A given diagonal has one sign in one load case; what actually happens is that diagonals on opposite sides of mid-span carry forces of opposite sense, and short struts near the apex are in compression while the lower diagonals are in tension.
- ch 1 [low] Section 1, formula A = L × S: A = L × S is the plan area carried by an interior truss. A gable-end truss carries only about half that from the roof, plus the gable wind.
- ch 2 [high] Section 3, uplift paragraph: It says the down-slope component 'may also reverse with wind direction'. Standard wind loading (IS 875 Part 3) applies wind pressure normal to the roof surface, so wind contributes no component along the slope. The slope component comes from the vertical (dead + live) load only, and it reverses only when the net vertical load becomes upward.
- ch 2 [low] Section 2, sentence on channel axis placement: 'the minor axis is through the web' is vague and can be read as the weak axis lying in the plane of the web. For a channel the minor axis passes through the centroid and is parallel to the web, that is, normal to the roof plane.
- ch 2 [low] Section 3, design sequence bullet 5: 'Check deflection' gives no limit, so a student has nothing to compare against. Purlin deflection limits are set by the sheeting maker and vary; some syllabi use span/180 or span/240.
- ch 3 [low] Section 1: "A gantry girder is a beam fixed to corbels on columns" can be read as a fixed-end beam. The worked example and standard practice design it as simply supported; fixity at the bracket is usually ignored.
- ch 3 [low] Section 1: "Impact covers lifting, braking and rail joints" mixes vertical dynamic effects with braking. Braking of the crane gives a horizontal longitudinal force along the rail, not a vertical impact on the wheel load.
- ch 3 [low] Section 3: The interaction check is shown only in the linear form. That form applies to semi-compact sections; IS 800 uses (My,d/Mdy)^α1 + (Mz,d/Mdz)^α2 ≤ 1.0 for plastic and compact sections, which is what a rolled I-section usually is.
- ch 3 [low] Section 2 / Figure: The plotted points at x = 4 m (106.7 kN m) and x = 5 m (66.7 kN m) cannot be got from the given formula M = P x [2(L − x) − d]/L, because the second wheel has left the span. A student checking the arithmetic will be confused.
- ch 4 [high] Section 1, parts and load path: The sentence 'A purlin spans between rafters, usually at 1.2 m to 1.5 m along the roof slope' mixes up the purlin's span with the purlin spacing. Purlins run parallel to the ridge and span between frames, so a purlin's span is the bay spacing (6 m to 9 m). The 1.2 m to 1.5 m figure is the spacing of purlins up the slope, not their span. As written it contradicts the exam trap 'purlin span equals bay spacing, not the frame span' and Q6, and a student will carry the wrong span into purlin design.
- ch 4 [low] Worked example 1, steps 3 to 6: The example leaves live load out of the uplift case without saying why. A student may think it was forgotten, since the gravity case adds it.
- ch 5 [high] Section 1, third paragraph: The sentence says design keeps a 'central effective width' and ignores the buckled middle. This contradicts the physics and the rest of the chapter: buckling waves the middle of the element, the supported edges stay stable, and the effective width is taken next to the supported edges (half near each edge of a stiffened element). Section 2 and Quiz Q3 say the opposite of 'central'.
- ch 5 [low] Lead: The lead says the reduced effective area 'sets the tension, compression and bending capacity'. Tension capacity is set by the net area at holes, not by effective width, and Section 3 itself designs tension on net area. A student may carry away the wrong idea that tension also uses beff.
- ch 5 [low] Section 2 and Section 3: The symbol Nd is used with two different meanings: in Section 2, Nd = Aeff fd is the design compressive capacity; in Section 3, 'Nd is factored compression', i.e. the applied load compared against Nc,Rd. Students will mix up demand and capacity.
- ch 6 [low] Section 2, statement of the static (lower-bound) theorem: The theorem is stated as 'any moment field with |M| ≤ Mp everywhere gives a load at or below collapse'. Without requiring the moment field to be in equilibrium with the applied loads, the statement is false: an arbitrary set of moments is not tied to any load and gives no bound. Quiz Q6 states the missing condition, so the two places disagree.
- ch 6 [low] Section 1, last sentence of the plastic hinge paragraph: 'Only compact, ductile sections are used' clashes with Indian code terminology. IS 800 section classification uses 'compact' for Class 2 sections, whose rotation capacity is limited, and plastic analysis is permitted only for plastic (Class 1) sections. A student may write 'compact sections are used in plastic design' and lose marks.
- ch 6 [low] Section 2, mechanism paragraph, sentence 'Each new hinge removes one restraint': A plastic hinge does not remove an external support restraint; it removes one redundancy. The wording can be read as a hinge acting like a released support.
- ch 6 [low] Quiz Q5 answer: 'The lowest such load is closest to the true collapse load' is imprecise. The theorem says the smallest of all upper-bound loads is the collapse load (when that mechanism is also statically admissible); it is not merely 'close'.
- ch 6 [low] Quiz Q1 answer: The answer repeats itself ('rotates at constant plastic moment Mp while carrying Mp') and does not say the section is fully yielded, so the definition reads circularly.
- ch 7 [high] Quiz Q5: The beam described (fixed at A plus two simple supports) has r = 2 redundants, not 1, so collapse needs r + 1 = 3 hinges, not 2. The question's premise and its answer are both wrong.
- ch 7 [low] Section 2: Unit slip in Py. With A in mm² and fy in MPa (= N/mm²), the product A fy comes out in newtons, not kN, so a student who uses the numbers as given gets Py a thousand times too large.
- ch 7 [low] Quiz Q4: Class 2, 3 and 4 sections are lumped together as buckling 'before or during' rotation. Only class 2 reaches Mp with limited rotation capacity; class 3 sections reach yield but not Mp, and class 4 sections buckle locally before yield.
- ch 7 [low] Section 1: 'The bending moment peaks at the supports and under each load' is only true for point loads; for a uniformly distributed load the sagging peak sits at midspan, where there is no load. A student may look for a hinge directly beneath every load.
- ch 7 [low] Section 1, bullet list: The same bullet list first defines the three mechanisms and then switches without warning to the step-by-step virtual-work procedure, so the steps read like more mechanism types.
