# me-ht-u3: free-model run

- Book: `books/mech/me-ht/me-ht-u3.html`
- Status: ok
- Model calls so far: 39 (169,822 tokens in, 343,262 out), 7.2 minutes

## Checker

```
me-ht-u3.html: 9 chapters, 17051 words, 10 figures, 176 KB
OK
```

## For the reviewer

- chapter 3: the figure cannot be drawn: tree label "Thin layer equations" is too long; shorten it
- chapter 6: the figure cannot be drawn: note "minimum area" runs off the right edge; shorten it
- chapter 3: the figure could not be drawn; a plain box diagram stands in for it
- chapter 6: the figure could not be drawn; a plain box diagram stands in for it

## Reviewer notes (after any revision)

- ch 1 [low] Section 3, pipe area: 'For a pipe, A is πDL, with D outside diameter' is stated without qualification. When the fluid flows inside the pipe (the usual internal-flow case), the convective area is the wetted inner surface, πD_i L, not the outside surface. A student will plug in the outer diameter for a tube-side problem.
- ch 1 [low] Section 3 and exam trap 2, film temperature: The rule 'evaluate properties at Tf, never at T∞' is stated for all cases. It is standard for external flow over a surface, but for flow inside a duct the properties are normally evaluated at the mean bulk fluid temperature, not the film temperature. As written, a student would apply the film rule to pipe problems too.
- ch 1 [low] Figure aria text: The description says the ladder goes 'from natural air at about 5 W/(m²·K) down to condensing steam at up to 100000 W/(m²·K)'. h increases from air to steam, so 'down to' reverses the direction and contradicts the side labels (top small h, bottom large h).
- ch 1 [low] Quiz Q1: The chapter defines h through Newton's law as q = hA(Ts − T∞) (an average over the area), but the model answer defines h only locally, as q″/(Ts − T∞). A student copying that definition into a 'define h' question can lose marks if the examiner expects the Newton's law form.
- ch 2 [high] Exam traps, second bullet: The bullet is garbled: "For air Pr  δ." The comparison symbol and the conclusion are missing, so the sentence cannot be read and the student cannot tell what is being claimed about air.
- ch 2 [high] Exam traps, first bullet: The bullet says that putting the plate length L in place of x "gives an average thickness or average h". That is wrong. Substituting L into a local formula such as δ = 5x/√Re_x gives the local value at x = L, i.e. at the trailing edge, not an average. (For laminar flat-plate flow the average h over the plate is twice the local h at x = L.) A student will carry away a false idea of what L does in the formula.
- ch 2 [low] Section 3, last paragraph: "Soot collects on the leeward side of a chimney for the same reason" does not follow. The reason just given is that the wake is an insulating blanket of low h, but low heat transfer by itself does not make soot stick. The link between the two ideas is missing.
- ch 3 [high] Worked example 2, step 3 (against Worked example 1, step 3): The two examples use different coefficients for δ, and so contradict each other. Example 1 gives δ ≈ 1.73 mm at the trailing edge (x = 1 m) using δ = x/√Re_x. Example 2 gives δ = 3.59 mm at x = 0.2 m and then says this is 'thinner than at the trailing edge' — but 3.59 mm is larger than the 1.73 mm that example 1 just reported for the trailing edge. A student checking the numbers sees the layer shrink downstream.
- ch 3 [high] Section 3, paragraph after the cubic profile (and the closing line 'the exact series solution gives the same constants'): The cubic-profile integral method does not give 0.332. With the cubic velocity and cubic temperature profiles the energy integral gives Nu_x ≈ 0.36 Re_x^0.5 Pr^(1/3), about 8 per cent above the exact Blasius value 0.332. So the sentence 'Repeating the exercise ... gives Nu_x = 0.332 ...' and 'the exact series solution gives the same constants' are both wrong as stated.
- ch 3 [low] Section 3, cubic profile description: 'at η = 0 both u and its slope conditions start correctly' is loose and can mislead: the wall slope of the cubic is not zero (∂u/∂y at the wall is 1.5U∞/δ, which is what sets the shear stress). The condition actually satisfied at the wall is zero curvature.
- ch 3 [low] Section 3, energy integral equation: The upper limit of the energy integral is written as δ, the velocity layer thickness. The energy balance is taken over the thermal layer δ_t, which differs from δ whenever Pr ≠ 1.
- ch 3 [low] Figure, 'Momentum' branch note: The note reads 'inertia = μ ∂²u/∂y²', which drops the pressure-gradient term that the chapter itself keeps in the momentum equation. True only when dp/dx = 0.
- ch 4 [high] Lead: The lead says the experiment has 'seven inputs: one velocity, one length, and five fluid properties'. There are only four fluid properties (k, ρ, μ, cp); the seventh variable is h, which is the unknown output, not an input. This contradicts the list given in Section 1.
- ch 4 [high] Section 1: 'That is seven variables, and every one can be measured before the test' is wrong for h. h is the dependent variable the test is meant to find; it cannot be measured before the test.
- ch 4 [low] Section 2: The sentence 'With Pr  1 momentum spreads faster (oils, 100 to 10000)' has lost its comparison symbol, so the student cannot tell whether it means Pr much greater or much less than 1. The Pr ≪ 1 case (liquid metals) is also never stated in this sentence.
- ch 4 [low] Section 2: St is described as 'the fraction of the fluid's heat capacity flow that crosses the wall'. No heat capacity flow crosses the wall; St is a dimensionless heat transfer coefficient, a ratio of wall heat flux to the heat capacity flow per unit area.
- ch 5 [high] Quiz Q6: The numbers are right but the conclusion contradicts them. With laminar 590, turbulent 2073 and mixed 1300, the mixed value is 710 above the laminar value and 773 below the turbulent one, so it is slightly closer to the laminar value, not 'closer to the turbulent value'. A student copying this sentence in an exam loses the reasoning mark.
- ch 5 [low] Figure caption: The crossing of the two curves is at about Re = 1.5×10⁴, not 2×10⁴: solving 0.664 Re^0.5 = 0.037 Re^0.8 gives Re = (0.664/0.037)^(1/0.3) ≈ 1.5×10⁴. The plotted points also cross between 10⁴ and 2.2×10⁴, so the stated value does not match the graph.
- ch 5 [low] Section 2, mixed rule: The mixed correlation is quoted without saying it applies only when Re_L is above the transition value (Re_c = 5×10⁵); a reader could apply it at Re_L = 3×10⁵ and get a meaningless negative or too-small number.
- ch 6 [low] Quiz Q5: The arithmetic is slightly off: 0.70^0.4 = 0.867, not 0.871, so the final Nusselt number is 6.59, not 6.61. A student who checks the number on a calculator will think the method is wrong.
- ch 6 [low] Section 1 (Hilpert formula), worked example step 4, Quiz Q5: Exponents are written as plain characters, so the text reads 'NuD = C ReDm Pr1/3', 'ReD0.466 = 30770.466' and 'Pr0.4 = 0.700.4'. On a phone this is unreadable and a student can mistake 'ReDm' for ReD multiplied by m.
- ch 6 [low] Figure spec: The aria text says the tube-bank branch splits into 'staggered or in-line layout and the maximum velocity', but the only layout node drawn is 'Staggered'. A screen-reader user hears a node that is not in the tree.
- ch 6 [low] Section 2, first sentence: 'A sphere separates later than a cylinder because the flow is three-dimensional and the wake is smaller' states the effect but the reason is too loose to be useful, and the two clauses are the same fact repeated. A student cannot tell what 'later' means (later in angle, or at higher Re).
- ch 7 [high] Section 3, the Dittus–Boelter paragraph: The sensitivity statement is wrong. Because Nu ∝ ReD^0.8 and ReD ∝ U D, h = Nu k/D ∝ D^(-0.2) at fixed velocity (about 2 % error in h for 10 % error in D) or ∝ D^(-1.8) at fixed mass flow (about 18 %). No reasonable reading gives 8 % for a 10 % error in D. The 0.8 power applies to ReD, not to D.
- ch 7 [high] Section 3, the Gnielinski sentence: The sentence is garbled: 'Gnielinski covers 3000 D D = (f/8)(ReD − 1000) Pr / …' — the validity range is broken and the equals sign is attached to the range instead of to NuD. A student cannot read the formula or its limits.
- ch 7 [low] Section 3 Sieder–Tate sentence and Exam traps, third bullet, and Quiz Q4: The symbol μb is used for the viscosity at the wall temperature, but the subscript 'b' conventionally means bulk, and the chapter also says properties are taken at the bulk mean temperature Tm. A student can easily read μb as the bulk value and invert the correction.
- ch 8 [high] Section 3, sentence about horizontal cylinder vs vertical plate: The chapter says a horizontal cylinder loses heat slightly faster than a vertical plate at the same Ra. The chapter's own correlations show the opposite: cylinder Nu = 0.53 Ra^0.25 against plate Nu = 0.59 Ra^0.25 in the laminar range, and in the Churchill–Chu forms the leading constants are 0.60 (cylinder) and 0.825 (plate). At equal Ra the cylinder gives the lower Nu, so a student who remembers this sentence will pick the wrong surface.
- ch 8 [high] Section 3, bullet on hot plate facing down (or cold plate facing up): Two errors. (1) The single relation Nu = 0.27 Ra^0.25 is quoted for 10⁵ ≤ Ra ≤ 10¹⁰, not 'the same lower range' 10⁴–10⁷ borrowed from the upward-facing bullet. (2) There is no Nu = 0.15 Ra^(1/3) high-Ra branch for a downward-facing hot plate; the 0.15 Ra^(1/3) form belongs only to the upward-facing hot plate. Applying it below a plate would give an h far too large.
- ch 8 [low] Section 3, horizontal cylinder formula caption: The phrase 'where: L in Nu and Ra is the cylinder diameter D in m' is garbled and a student may read L as an independent length.
- ch 9 [high] worked example 1, steps 2 and 4 (same problem in section 2 and quiz Q3): Exponents lost their superscripts, so the printed expressions are wrong: 'Pr2/3 = 5.42/3 = 3.078' as written means 5.4 × 2/3 = 3.6, and 'Nu = 0.023 (3×10⁴)0.8 (5.4)0.4' means 24000 × 2.16. A student copying these reads the wrong formula, even though the numerical answers given are correct. The same happens with 'St = (f/2) Pr−2/3' (reads as a subtraction) and 'Pr2/3 = 0.72/3 = 0.788' in Q3.
- ch 9 [low] section 1: 'the heat flux qw (W/m²), which is packed into h (W/(m²·K))' does not say how h is obtained, so the link between the measured flux and the coefficient stays vague.
- ch 9 [low] worked example 1, step 4: Dittus–Boelter is used as the reference without its validity limits or the heating/cooling exponent rule, so a student may apply it outside its range (very viscous oils, short tubes, large wall-to-bulk temperature difference).
- ch 9 [low] section 3: The pressure drop used to get f must be the friction drop in the fully developed straight length only. A gauge reading across a real line includes entrance, exit, bend and fitting losses and any elevation change, which inflate f.
- ch 9 [low] quiz Q7: hm appears in the answer with no definition or units; readers may confuse it with h in W/(m²·K).
