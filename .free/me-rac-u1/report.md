# me-rac-u1: free-model run

- Book: `books/mech/me-rac/me-rac-u1.html`
- Status: ok
- Model calls so far: 12 (40,861 tokens in, 117,133 out), 3.5 minutes

## Checker

```
me-rac-u1.html: 4 chapters, 8704 words, 5 figures, 94 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [low] Figure (spec and aria): The edge from the compressor to the condenser is labelled 'W', so the figure shows work travelling along the pipe into the condenser. The compressor node note itself says 'work W in', which contradicts the edge label. A student can read this as W being delivered to the condenser together with the refrigerant, which muddles the Q_H = Q_L + W balance.
- ch 1 [low] Section 3, conversion rules: 'Whenever a temperature enters a ratio — Carnot COP, efficiency, temperature lift — convert it first' lists temperature lift as a ratio. A lift is a temperature difference, not a ratio; a difference in °C equals the same difference in kelvin, so no conversion is needed.
- ch 1 [low] Section 2, last paragraph: 'Cooling a vapour down to liquid inside the dome removes mostly latent heat' is loose. A vapour is outside the dome; inside the dome the refrigerant is already a wet mixture. Desuperheating (vapour to saturated vapour) is sensible heat, and only the condensation part inside the dome is latent.
- ch 1 [low] Section 1 (enthalpy definition) and Quiz Q1: Lowercase h with the unit kJ/kg is specific enthalpy; enthalpy itself is H = U + pV in kJ. Calling h 'enthalpy' throughout and then asking students to 'define enthalpy and give its unit' invites the answer kJ for what the chapter has defined as kJ/kg.
- ch 2 [low] Section 2 and Quiz Q1: The chapter defines 1 TR as the heat to melt one tonne of ice in 24 hours and then states the value as 3.5 kW. Melting a metric tonne (1000 kg) of ice at 335 kJ/kg needs about 335 000 kJ in 86 400 s, which is about 3.87 kW, not 3.5 kW. The 3.5 kW figure comes from the older short ton of 2000 lb with 144 Btu/lb latent heat (2000 × 144/24 = 12 000 Btu/h ≈ 3.5 kW). A student who checks the arithmetic with 1000 kg and 335 kJ/kg will think the chapter is wrong.
- ch 4 [high] Exam traps, first bullet (ignoring expander work): The direction of the error is stated backwards. If the expander work is ignored, COP = q_L/w_c = 98.6/146.5 = 0.67, which is about one-third of the correct 2.06, not nearly three times it. A student who remembers the sentence will think the wrong answer is too big when it is too small.
- ch 4 [high] Section 3, regenerative heat exchanger paragraph: The paragraph contradicts the chapter's own ideal cycle. Section 1 fixes T3 = T1, and the cold air leaves the cold chamber and returns to the compressor at T1. Both regenerator streams are then at the same temperature, so no heat can flow and no pre-cooling can happen. The claim that regeneration 'raises q_L and COP' is also not generally true: with a cold space genuinely colder than T3, the regenerator does make the air entering the cold chamber colder and raises q_L per kg, but the compressor then takes in warmer air and w_net rises more, so the ideal COP falls; the real gain is reaching lower temperatures (or needing less bleed air) at the same pressure ratio.
- ch 4 [low] Section 3 and Quiz Q5 (dense air cycle): The definition says only that the air is recirculated in a closed loop. It does not explain the word 'dense', which is the point of the name: the closed loop runs above atmospheric pressure, so the same mass flow occupies a smaller volume and the ducts and machinery are smaller.
