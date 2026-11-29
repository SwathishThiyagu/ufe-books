# ee-renew-u2: free-model run

- Book: `books/eee/ee-renew/ee-renew-u2.html`
- Status: ok
- Model calls so far: 29 (106,579 tokens in, 212,290 out), 6.5 minutes

## Checker

```
ee-renew-u2.html: 7 chapters, 13442 words, 8 figures, 142 KB
OK
```

## For the reviewer

- chapter 3: the figure cannot be drawn: note "mirror field" runs off the right edge; shorten it
- chapter 3: the figure could not be drawn; a plain box diagram stands in for it

## Reviewer notes (after any revision)

- ch 1 [low] Section 1, air-mass formula: The formula m = 1 / cos θz is presented with no limit of use. Because it treats the atmosphere as a flat layer, m runs to infinity as the Sun reaches the horizon, and students may compute absurd air masses at low Sun. The real air mass at the horizon is finite, roughly 38, because of Earth curvature and refraction.
- ch 1 [low] Section 2, tilted-surface formula: The diffuse term Gd(1 + cos β)/2 assumes the sky is equally bright in all directions (isotropic sky), but this assumption is never stated. Students will apply it to clear days and wonder why measured values differ.
- ch 1 [low] Section 2, first paragraph: "Some syllabi call global radiation total insolation" clashes with the chapter's own strict separation of irradiance (W/m²) and irradiation (kWh/m²). In most usage insolation means the energy per unit area over time, that is, irradiation, not irradiance.
- ch 1 [low] Figure caption and aria text: "A tilted surface receives the global component" is misleading. The tilted plane does not receive the horizontal global value; it receives the projected beam, the sky diffuse, and the ground-reflected part, as the formula above shows.
- ch 2 [low] Section 3, efficiency equation: The efficiency line writes η = Qu/(AcG) = FR[(τα) − UL(Ti − Ta)/G], but the Qu given in Section 2 uses the mean plate temperature Tpm and no FR. A student who substitutes that Qu into the efficiency line gets a different, inconsistent expression, because the FR form of the equality needs Qu written with Ti.
- ch 2 [low] Quiz Q1 answer: The selective coating is listed as one of the five main parts, but it is a surface treatment on the absorber, not a separate component; many flat-plate collectors use plain black paint instead. A student may treat the coating as a mandatory part.
- ch 2 [low] Quiz Q7 answer: "A concentrator needs beam radiation from the Sun's direction" is stated too broadly. It is true of high-concentration systems, but low-concentration designs such as compound parabolic concentrators accept a wide angle and some diffuse light, so the flat contrast is overstated.
- ch 3 [low] Lead: The lead says you meet concentrating collectors in solar thermal power plants in Rajasthan and Gujarat. Concentrating solar thermal plants in India are concentrated in Rajasthan; Gujarat's large solar parks are almost all photovoltaic, so naming Gujarat invites a factual challenge.
- ch 3 [low] Section 3, second paragraph: "Radiation loss ... grows as the fourth power of receiver temperature" is ambiguous: if a student inserts Tr in °C the numbers are nonsense. Only absolute temperature may be used.
- ch 3 [low] Section 3, paragraph after the formula: "A hotter receiver makes the power cycle more efficient, but the loss term grows faster than the gain" is confusing, because the collected power ηo Gb Aa does not grow with temperature at all; there is no gain term for the loss to overtake.
- ch 3 [low] Exam traps, bullet 2: "The aperture is always the larger area in a concentrator" contradicts the chapter's own table, which gives compound parabolic concentrators C = 1–10; at C = 1 the two areas are equal.
- ch 3 [low] Figure caption: The caption says line-focus types need one tracking axis, but the chapter's table lists the compound parabolic concentrator as line focus with no tracking. A student reading both will be unsure which statement holds.
- ch 4 [low] Figure (Solar thermal loop): The diagram draws the return straight from the hot-water load to the collector, which skips the tank. The text says return water enters low in the tank, and Section 3 says the collector, storage and load loops are distinct. The auxiliary edge also points into the tank, while the text puts the auxiliary heater at the tank outlet or top, on the supply side.
- ch 4 [low] Exam traps, trap 5: 'The auxiliary energy is in the denominator' is cryptic on its own; a student can read it as saying auxiliary energy is excluded from F.
- ch 4 [low] Quiz Q2: 'If the tank were below, the flow could reverse' is vague — reverse circulation is a night-time effect that can occur even with the tank above the collector, so the wording mixes two different points.
- ch 4 [low] Section 3, first paragraph: 'In a thermosyphon heater the loops are not separate pieces of equipment' is unclear to a first-time reader.
- ch 4 [low] Lead paragraph: The lead promises only sensible and latent storage, but Section 2 also covers thermochemical storage.
- ch 5 [high] Section 1, absorption rules, first bullet: The first rule has lost its inequality sign: it reads 'E g: the photon is not absorbed at all'. As printed it is not a rule at all, and a student can read it as 'E greater than Eg', which is the opposite of the intended meaning.
- ch 5 [low] Quiz Q3 (and its contrast with Section 3 and Quiz Q7): Q3 says a 400 nm photon produces the same current as a 700 nm photon, but Section 3 states the spectral response is weaker in the blue, and Q7 asks the student to explain a reduced response at 400 nm. Read together the two answers look contradictory.
- ch 5 [low] Section 2, diode-current formula: The sign convention of I is not stated. With I drawn positive in the forward diode direction, the formula gives I = −Iph at V = 0, so a student may conclude that the short-circuit current is negative, while Section 3 quotes Isc as a positive number.
- ch 6 [low] Quiz Q2 (answer) and Section 1 formula: The answer says the illuminated curve is the dark diode curve 'shifted down by IL'. That is true only in the usual diode sign convention (I = I0[exp(qV/nkT) − 1] − IL), where the power quadrant is the fourth quadrant. This chapter uses the opposite convention, I = IL − I0[exp(qV/nkT) − 1], with current positive when the cell delivers power, so under that equation the illuminated curve is shifted UP by IL. As printed, the quiz answer contradicts the chapter's own equation and will confuse a student about which way the curve moves.
- ch 6 [low] Section 2: The lead promises a comparison of cell types, but the section only says 'highest efficiency', 'slightly lower efficiency' and 'lower efficiency' without any numbers. A student revising from this cannot answer a marks question that asks for typical efficiencies or rank the technologies.
- ch 7 [high] Quiz Q3, model answer: The answer says a lead-acid battery 'stratifies on overcharge'. This is backwards. Acid stratification (strong acid settling at the bottom) happens when the battery is never fully charged, because the gassing that mixes the electrolyte never occurs. Overcharge causes gassing, water loss, heating and grid corrosion, not stratification.
- ch 7 [low] Section 3, MPPT efficiency formula and typical value: Pout is defined as the DC power delivered to the bus, so the definition already contains the converter's conversion loss. The worked example uses a 95% converter, yet the quoted typical range is 0.97 to 0.99, which a converter-based definition cannot reach. Standard texts define tracking efficiency on the array side, Ppv at the operating point divided by Pmax, and keep converter efficiency separate.
- ch 7 [low] Section 2, net metering paragraph: 'Every kilowatt the array makes during the day goes into the grid' is misleading. In a rooftop net-metered system the home's own loads consume the generation first; only the surplus flows out through the meter, and import is recorded only when the load exceeds generation.
- ch 7 [low] Section 3, perturb and observe bullet: 'Nudge the duty cycle so the array voltage rises' gives the impression that the sign is fixed. Whether a larger duty cycle raises or lowers the array voltage depends on the converter topology (buck, boost or buck-boost), so a student may carry a wrong sign into an exam.
- ch 7 [low] Section 2, anti-islanding paragraph: Only IEEE 1547 is named. For an Indian reader the governing documents are the CEA connectivity regulations for distributed generation and IEC 61727; IEEE 1547 is the US standard.
