# ec-devices-u1: free-model run

- Book: `books/ece/ec-devices/ec-devices-u1.html`
- Status: ok
- Model calls so far: 19 (80,311 tokens in, 156,101 out), 3.1 minutes

## Checker

```
ec-devices-u1.html: 7 chapters, 13563 words, 8 figures, 149 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [high] worked example 1 (steps 2–4 and answer); also quiz Q3 answer; also the fmin formula line: The powers of ten are typed as plain text, so the shown numbers are wrong on the page: "2.66 × 1014 Hz", "1.33 × 1015 Hz", "3.2 × 10−19 J", "6.626 × 10−34 J·s", "4.83 × 1014 Hz". A student reads 2.66 × 1014 Hz (about 3 kHz, impossible for a photon) instead of 2.66 × 10¹⁴ Hz, and 10−19 instead of 10⁻¹⁹.
- ch 1 [low] Section 2 table, Copper row: Listing Eg = 0 eV for copper suggests copper has a band gap of zero. A conductor has no band gap at all; its bands overlap and the band is partly filled, so the gap concept does not apply.
- ch 1 [low] Section 3, classification ranges: The ranges given leave 3–4 eV undefined: semiconductor is called 0.5–3 eV and insulator "roughly above 4–5 eV". A material with Eg = 3.5 eV falls in neither group, though real materials near that value exist and are usually called insulators.
- ch 1 [low] Section 2 table: The abbreviation GaAs is used in the table before the name gallium arsenide appears (Section 3).
- ch 1 [low] Quiz Q1, answer: The definition "the highest band normally filled at 0 K" only holds for semiconductors and insulators; in a conductor that band is only partly filled.
- ch 2 [low] Section 1, E(k) formula: The formula E(k) ≈ E_c + ħ²k²/(2m*) is only valid when k is measured from the band-edge wave vector k₀ (k = 0 at the minimum). For silicon the conduction-band minimum is not at k = 0, so a student can plug in a zone-centre k and get nonsense.
- ch 2 [low] Section 1 and Exam trap 4: 'The slope only gives velocity' / 'The slope gives velocity' is off by the factor ħ. The slope dE/dk equals ħ times the group velocity, so a student may set v = dE/dk and drop the ħ.
- ch 2 [low] Section 1 and figure caption: 'Steep' normally describes a large slope, while the point being made is about curvature (the second derivative). The wording invites the very confusion the trap warns against.
- ch 2 [low] Quiz Q2 answer: The answer says an external field 'changes the electron's wave vector as if the electron were free with mass m*'. In the semiclassical model ħ dk/dt = F does not depend on m*; m* only sets how k maps to velocity and acceleration. A student can read this as dk/dt = F/(ħm*), which is wrong.
- ch 2 [low] Section 3, heavy and light holes: 'Many valence bands have two branches near the top' is loose phrasing; it is the valence band of most semiconductors that splits into heavy-hole and light-hole branches, and the two branches touch at the valence-band maximum (k = 0). The degeneracy at the top is the point students are usually asked about.
- ch 3 [low] Section 1, the 300 K table: The powers of ten are written without superscripts: '1.5 × 1010', '2.4 × 1013', '1.8 × 106'. On a phone a student can read 1.5 × 1010 as 1.5 times one thousand and ten, which is a completely wrong carrier concentration.
- ch 3 [low] Section 1, sentence after the table: 'roughly one mobile carrier per 10¹² atoms' is off by a factor of about 3. With 5 × 10²² atoms cm⁻³ and ni = 1.5 × 10¹⁰ cm⁻³ the ratio is 5 × 10²² ÷ 1.5 × 10¹⁰ ≈ 3.3 × 10¹².
- ch 3 [low] Section 3, the charge-neutrality formula legend: The unit of NA− is printed as 'cm³' instead of 'cm⁻³'. A concentration must carry a per-volume unit; as written the symbol looks like a volume.
- ch 3 [low] Lead and Section 2, doping levels: The lead says doping is 'often one per million or fewer' impurity atoms, but Section 2 puts the heavy end at one impurity per 5000 silicon atoms, which is 200 times more than one per million. The two statements contradict each other.
- ch 3 [low] Beyond: The main text caps useful doping at about 10¹⁹ cm⁻³, but the Beyond note says modern flows go to 10²¹ cm⁻³. 10²¹ cm⁻³ is also above the solid solubility of common dopants in silicon, so it is a misleading upper figure.
- ch 4 [high] Section 1 and Figure (text, caption and aria description): The text says 'Both valence-band maxima are at k = 0' and the figure caption says 'Both valence-band maxima are at k = 0', but the figure spec plots only two conduction-band parabolas (x² and (x−1)²). No valence band is drawn. A student looking for the valence-band maxima, or for the gap itself, will not find them, and the claim that 'the first conduction curve has its lowest point at k = 0, so the gap is direct' cannot be read off the plot without the valence-band edge.
- ch 4 [low] Section 3: 'Both numbers are real' is vague: it is unclear whether it means the wavelengths are physically meaningful or that they have been observed in practice.
- ch 5 [high] Section 3, second paragraph: The text says the g(E)f(E) product is largest 'a few kT above Ec' in lightly doped material. For non-degenerate material the product g(E)f(E) ∝ √(E − Ec)·exp[−(E − EF)/kT] peaks at E = Ec + kT/2, which is only about 0.013 eV above Ec at 300 K, not several kT. A student will place the peak of the electron distribution wrongly.
- ch 5 [low] Figure and its spec: The x axis is labelled (E − EF)/kT, but two temperatures are plotted on it. If kT meant each curve's own kT, both curves would be identical; the 600 K curve only looks broader because the axis is fixed to the 300 K kT. As written the axis label contradicts the plot.
- ch 5 [low] Lead paragraph: 'Multiply the two and you get the electron concentration at that energy' is loose. g(E)f(E) is the concentration per unit energy at E, not the concentration itself.
- ch 6 [low] Section 1, Nc and Nv formulas: The formula Nc = 2(2π m*e kT/h²)^(3/2) with m*e in kg, h in J s and k in J/K returns a density per cubic metre, but the numbers quoted for silicon (2.8 × 10¹⁹ cm⁻³, 1.04 × 10¹⁹ cm⁻³) are per cm³. The conversion is never shown, so a student who plugs in numbers will be off by 10⁶.
- ch 6 [low] Section 1, Nv line and Quiz Q6 answer: The exponent 3/2 is written as plain text (…h²)3/2 in both Nv = 2(2π m*h kT/h²)3/2 and in the Q6 answer, so it reads as multiplication by 3/2 instead of a power.
- ch 6 [low] Lead: 'when nothing disturbs the crystal' can be read as 'nothing is happening'. At equilibrium thermal generation and recombination continue at equal rates; only the net concentrations are steady.
- ch 6 [low] Section 2, mass action law: np = ni² is stated as an unconditional equilibrium law. It is exact only while the Boltzmann approximation holds, that is in non-degenerate material; at heavy doping (roughly above 10¹⁹ cm⁻³) the Fermi-Dirac integrals must be used and the simple product fails.
- ch 6 [low] Quiz Q2 answer: 'Adding donors raises n, so recombination lowers p' gives the wrong mechanism. In a doped crystal held in the dark, the hole concentration falls because the Fermi level moves up toward Ec, which lowers the probability that valence-band states are empty of electrons; recombination of the added donors' electrons is not what sets p.
- ch 6 [low] Section 3, low-temperature range: Saying EF 'sits near the donor level' in freeze-out is only roughly right. As T falls in the freeze-out range EF climbs toward the donor level Ed, and as T → 0 it settles near (Ec + Ed)/2.
- ch 7 [low] Section 2, the sentence on finite wells: "ψ leaks into the barrier, which begins tunnelling" is misleading. An electron in a bound state of a single finite well does not tunnel out; penetration into the barrier only matters when a second well or a contact is nearby.
- ch 7 [low] Section 2, final sentence: "Bandgap differences make such wells in heterostructures" is garbled and gives the wrong mechanism. It is the band offset (the conduction-band or valence-band step) that forms the well, not the bandgap difference by itself.
