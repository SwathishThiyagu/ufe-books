# ec-devices-u6: free-model run

- Book: `books/ece/ec-devices/ec-devices-u6.html`
- Status: ok
- Model calls so far: 48 (175,811 tokens in, 389,995 out), 11.8 minutes

## Checker

```
ec-devices-u6.html: 8 chapters, 14668 words, 9 figures, 152 KB
OK
```

## For the reviewer

- chapter 6: the figure cannot be drawn: note "MOS gate + bipolar" runs off the right edge; shorten it
- chapter 4: the figure cannot be drawn: note "3.2 eV" runs off the right edge; shorten it
- chapter 1: the figure cannot be drawn: note "fast; low drop" runs off the right edge; shorten it
- chapter 5: the figure cannot be drawn: note "both directions" runs off the right edge; shorten it
- chapter 1: the figure could not be drawn; a plain box diagram stands in for it
- chapter 4: the figure could not be drawn; a plain box diagram stands in for it
- chapter 5: the figure could not be drawn; a plain box diagram stands in for it

## Reviewer notes (after any revision)

- ch 1 [high] Section 3 (Schottky diode) and Exam trap 3: The text says an ohmic contact 'has no barrier'. Standard textbooks define an ohmic contact by its linear, symmetric I-V curve and negligible contact resistance; a metal-semiconductor ohmic contact made by heavy doping still has a barrier, but the depletion layer is so thin that carriers tunnel through it easily. 'No barrier' contradicts the standard definition and the tunnelling idea the book already used for the tunnel diode.
- ch 1 [low] Section 3, barrier height values: The text names aluminium and platinum, then gives 0.5 eV to 0.8 eV. Aluminium on n-type silicon gives about 0.6 eV to 0.7 eV, but platinum on n-type silicon gives about 0.8 eV to 0.9 eV, so the upper end of the range does not fit the example metal named.
- ch 2 [low] Section 1 formula for ηext, worked example 1, exam trap 4, quiz Q4: The ratio Popt/(IF VF) is defined here as 'external efficiency'. In most standard texts the name 'external efficiency' (or external quantum efficiency) means photons out per electron in, a different quantity. The power ratio is usually called power conversion efficiency or wall-plug efficiency. The chapter does define its term and warns about it in the trap, so a reader is not misled inside the chapter, but a student meeting the standard usage in an exam could confuse the two.
- ch 3 [low] Section 1, responsivity paragraph: The sentence says 'For an ideal detector' but then gives the general relation containing η. An ideal detector has η = 1, so the wording can mislead.
- ch 3 [low] Section 2, applications sentence: A phototransistor is not the input side of an optocoupler; it is the detector/output side. The LED is the input side.
- ch 4 [low] Section 2, SiC paragraph: The chapter gives a single value SiC: E_g = 3.2 eV and then says 4H-SiC and 6H-SiC are common polytypes. The bandgap depends on polytype: 4H-SiC is about 3.2 eV, but 6H-SiC is about 3.0 eV, and 3C-SiC is lower still. A student may think all SiC has 3.2 eV.
- ch 4 [low] Figure / tree specification: The caption says the tree groups materials by bandgap and gap type, and the other compound nodes say 'direct' or 'indirect'. The Si node says only 'Si' with note '1.12 eV', so the figure omits that silicon is indirect-gap. This makes the tree inconsistent with its stated purpose and with Section 1.
- ch 4 [low] Exam traps, third bullet: The line 'GaN and SiC work in the ultraviolet' is ambiguous. SiC has a bandgap corresponding to near-ultraviolet, but it is indirect-gap and is not used as an efficient ultraviolet LED. A student may read this as saying SiC works as a UV light emitter.
- ch 5 [high] figure: The root label 'Thyristor family' includes the UJT and the DIAC. The text defines a thyristor as a latching switch, and the UJT is not a thyristor; the DIAC is a trigger diode, not a latching switch. This contradicts the chapter's own definition and standard usage.
- ch 5 [high] Section 4: It says gate current of either polarity 'relative to MT2' can fire the TRIAC. Standard TRIAC triggering modes are defined by the gate polarity relative to MT1, together with the polarity of MT2 relative to MT1. Referencing the gate to MT2 is incorrect and can mislead students about gate drive.
- ch 5 [low] Section 2: The period formula T ≈ RC ln(1/(1 − η)) neglects V_D but also assumes the capacitor starts from 0 V. In practice the capacitor discharges only to the valley voltage, not to zero, so the formula also neglects the valley voltage.
- ch 6 [high] Section 3: The chapter states that an IGBT's VCE(sat) has a slight negative temperature coefficient and falls as the device heats. This is not universally true. In standard IGBT behaviour the temperature coefficient depends on collector current: it is negative at low current and becomes positive at high or rated current in many devices. Using the negative coefficient to say the hottest IGBT always takes the most current is therefore misleading.
- ch 6 [high] Exam traps: The trap says temperature raises RDS(on) but lowers VCE(sat) slightly, presenting the two coefficients as always opposite in sign. This repeats the incorrect universal negative temperature coefficient for IGBT VCE(sat).
- ch 6 [high] Quiz Q8: The answer says paralleled IGBTs do not self-balance because VCE(sat) falls slightly with temperature, so the hotter one takes more current. This is not true for all IGBTs and can be wrong at rated current, where VCE(sat) often has a positive temperature coefficient and aids current sharing.
- ch 6 [low] Quiz Q1: The answer phrase 'Once supplied, no further input holds it on' is ambiguous. A student may read it as saying the base current latches the BJT on, which contradicts the need for continuous base current.
- ch 7 [low] lead: 'An LED display is a matrix of light-emitting diodes that produces its own light, scanned row by row and column by column.' A reader may think the panel is scanned in both directions at once. Scanning selects one row at a time; the column lines only carry the data for that row.
- ch 7 [low] section 1 (LCD stack): 'The rear glass carries a thin-film transistor (TFT) and a transparent pixel electrode for each pixel' conflicts with section 2, which correctly places one TFT at every subpixel. Each pixel has three subpixels, so it has three TFTs.
- ch 7 [low] section 1 (LCD operation): The text says a voltage is applied across the cell but never says the drive must be alternating with zero average (DC) value. A steady DC voltage across a liquid crystal causes electrochemical degradation and image sticking, so practical drivers invert the voltage every frame.
- ch 7 [low] section 3 (CCD readout): 'Repeating the clocks moves all packets together down the array, column by column, into a serial register at the edge' suggests the whole image pours into the serial register at once. The serial register holds only one row, so each parallel shift of one row must be followed by a full serial readout of that row.
- ch 8 [low] Section 3, LDR voltage divider bullets: The text says the divider node voltage rises in darkness, which is true only when the LDR is the ground-side element. The previous bullet does not say which position the LDR takes, so a student who wires the LDR to the supply rail gets the opposite result and a lamp that switches in daylight.
- ch 8 [low] Section 2 and exam trap 3: 'When ICRC exceeds VCC' ignores the small voltage the saturated transistor itself holds, so the boundary stated is slightly off.
- ch 8 [low] Quiz Q4: The answer gives VCE ≈ 0.3 V and calls the device active. That sits right at the edge of saturation (the chapter itself quotes VCE(sat) ≈ 0.2 V, and real parts reach 0.3–0.4 V), so the yes/no conclusion is marginal and a student could reasonably answer either way.
