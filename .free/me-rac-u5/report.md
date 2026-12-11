# me-rac-u5: free-model run

- Book: `books/mech/me-rac/me-rac-u5.html`
- Status: ok
- Model calls so far: 18 (65,459 tokens in, 150,964 out), 4.4 minutes

## Checker

```
me-rac-u5.html: 5 chapters, 11080 words, 6 figures, 114 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [low] Section 1: The text calls the vapour content a 'mass fraction' but gives it in kg per kg dry air. A mass fraction is kg vapour per kg of mixture, so the term and the unit disagree and a student may confuse the two bases.
- ch 1 [low] Quiz Q2: The answer jumps from p_v ≤ p_sat(DBT) to DPT ≤ DBT without saying that p_sat rises with temperature. The conclusion does not follow from the inequality alone for a student meeting this for the first time.
- ch 2 [high] Quiz Q4, answer: The answer says the lower pressure 'changes saturation pressure'. The saturation vapour pressure of water depends only on temperature, not on the total pressure of the moist air. What changes at altitude is the humidity ratio at saturation, because W_s = 0.622 p_ws/(P − p_ws) contains the total pressure P. As written, a student learns a wrong physical fact.
- ch 2 [low] Section 1: 'Curves of constant φ bow upward and meet the saturation curve at the top' reads as if the φ curves touch the saturation curve at a definite point. They only approach it (converge towards it) as the dry-bulb temperature rises; they never cross or join it at a finite temperature.
- ch 3 [high] Section 3, formula and the sentence after it: The bypass factor formula is inverted. BF = (t₁ − t₂)/(t₁ − t_ADP) is the contact factor, not the bypass factor. Bypass factor is the fraction of air that is untreated, so it must vanish when the leaving air reaches the ADP and equal 1 when the air leaves unchanged. The formula as printed gives BF = 1 for zero cooling, which contradicts the definition given two paragraphs later ('the fraction of air that slips past the fins untreated') and contradicts the coil-depth figures (0.05–0.2 for a deep coil).
- ch 3 [high] Quiz Q4: The answer uses the inverted bypass factor formula, so both numbers are wrong. With entering 30°C, leaving 18°C and ADP 10°C, the printed BF = 12/20 = 0.6 is actually the contact factor.
- ch 3 [low] Figure caption/note: 'the mixed humidity ratio 0.00867 kg/kg is not a plain average by temperature' is confusing and can be read as saying the moisture balance is not a weighted average. In fact W₃ is exactly the dry-air-mass-weighted average of the two humidity ratios; only the temperature is not a plainer average.
- ch 3 [low] Quiz Q5: 'the coldest achievable leaving temperature is t₂ = t_ADP + BF(t₁ − t_ADP) = 14.4°C' mislabels the result. With a fixed BF and ADP the leaving temperature is simply 14.4°C; the coldest achievable is the ADP itself, 12°C.
- ch 3 [low] Quiz Q7 answer: The mention of 'density of moist air' is a distraction; density plays no part in this balance and a student may think it must be corrected for. The real reason is that enthalpy depends on both t and W.
- ch 4 [high] Lead: The lead says engineers fold 'the first four' factors — dry-bulb temperature, humidity, air speed and mean radiant temperature — into effective temperature. Section 2 then correctly says ET combines only dry-bulb temperature, humidity and air movement. Plain ET does not see radiation; only CET does, and CET needs globe temperature as an extra input. A student who reads only the lead will define ET wrongly.
- ch 4 [low] Section 1, first paragraph: 'the skin near 35 °C' is on the high side. Comfort corresponds to a mean skin temperature of roughly 33–34 °C; 35 °C is close to the point where regulatory sweating starts, so the number sits badly with the same paragraph's claim of 'no visible sweat'.
- ch 5 [high] Exam traps, trap 4 (units in the contaminant balance): The direction of the error is stated backwards. If a student puts G in mg/h into Q = G/(C_in − C_out) with concentrations in mg/m³, the answer comes out in m³/h, which is numerically 3600 times larger than the m³/s value, not 3600 times smaller. As written, a student would misjudge which way the mistake goes.
- ch 5 [low] Figure caption and spec: The caption says outdoor air (80 L/s) is mixed with return air and then 'supplied to a 90 m³ room at 80 L/s', while also saying the rest of the return air is exhausted. If return air is recirculated, supply air must be more than 80 L/s, so a student cannot tell whether 80 L/s is the supply flow or the outdoor-air flow. The 3.2 ACH figure only holds if 80 L/s is the outdoor air.
- ch 5 [low] Section 2, ACH definition: The sentence 'Air changes per hour (ACH) is the number of times the outdoor-air volume equal to the room volume enters in one hour' is tangled and can be misread as a volume rather than a count.
