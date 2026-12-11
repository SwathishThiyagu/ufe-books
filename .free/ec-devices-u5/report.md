# ec-devices-u5: free-model run

- Book: `books/ece/ec-devices/ec-devices-u5.html`
- Status: ok
- Model calls so far: 27 (95,857 tokens in, 269,600 out), 5.7 minutes

## Checker

```
ec-devices-u5.html: 9 chapters, 15664 words, 10 figures, 169 KB
OK
```

## For the reviewer

- chapter 7: the figure cannot be drawn: note "2DEG channel" runs off the right edge; shorten it

## Reviewer notes (after any revision)

- ch 1 [high] Section 3, source-follower sentence: It says the output follows the gate voltage, 'shifted by VGS'. For an n-channel JFET, VGS is negative, so this reads as a downward shift. In a source follower the source actually sits higher than the gate by |VGS|: VS = VG − VGS.
- ch 1 [low] Section 2, triode formula 'where' line: The 'where' field is malformed: it starts with 'Valid' instead of a symbol and defines k = 2IDSS/VP2 even though the formula already contains 2IDSS/VP² and does not use k. Also 'VP2' looks like a separate symbol rather than V_P².
- ch 2 [low] Section 2, first paragraph of the depletion discussion: "The curve is in depletion while φ_s < φ_F" includes negative φ_s, which is the accumulation region. Read literally, a student can conclude that accumulation is also 'depletion'.
- ch 2 [low] Figure (spec points and caption): The curve leaves C_ox around V_G ≈ -0.6 V, which means flat band sits near -0.6 V. The text's reference case is the ideal structure with V_FB = 0, where the curve must stay at C_ox until V_G = 0. The figure silently contradicts the ideal description.
- ch 2 [low] Section 3, last paragraph: "Stretch-out" is used as if already defined, but it never is. A first-time reader cannot tell what is being read from it.
- ch 3 [high] Section 2: It says the voltage drop across the depletion layer is Qdep/Cox. Qdep/Cox is the voltage across the oxide caused by the depletion charge; the depletion layer itself supports the band bending 2φF at threshold.
- ch 3 [high] Section 3: The sentence 'for VT = −0.5 V, it turns on for VGS 5.4' is garbled and gives no valid turn-on condition. It contradicts Q5, which correctly says VGS < −0.5 V.
- ch 3 [high] Section 3: The magnitude check |VT| = |VFB| + 2|φF| + |Qdep|/Cox is not generally valid for a p-MOSFET. VFB can be positive and oppose the other terms, so adding absolute values gives the wrong magnitude. A p+ poly gate p-MOSFET is a common case with positive VFB and negative VT.
- ch 3 [low] Worked example 1 and Quiz Q3: Powers of ten are written without superscripts: 1017, 1010, 10-12, 10-19, etc. On a phone these read as ordinary numbers, so 'NA = 1017 cm-3' is not '10^17 cm-3'.
- ch 4 [high] Section 2, triode formula: The validity condition is garbled: 'valid for VDS GS − VT' is missing the inequality sign, so students cannot tell the region and may apply the triode equation in saturation.
- ch 4 [high] Section 3, table row 'n-channel control': The D-MOSFET entry 'VGS P cuts off' has lost its inequality, so the key control rule of the depletion device is unreadable.
- ch 4 [low] Section 1, second paragraph: Typo 'during lie' — a nonsense word where the fabrication step is meant; a reader may not understand when the channel is added.
- ch 4 [low] Section 3, first paragraph: 'one resistor sets a higher or lower current' overstates what a single source resistor does. Self-bias makes V_GS negative, so a source resistor can only reduce I_D below I_DSS; raising it above I_DSS needs a positive gate supply.
- ch 6 [high] Section 3, cutoff and triode sentences: The inequalities are missing or corrupted: 'VGS T' and 'VDS GS − VT' are not valid conditions. A student cannot tell the cutoff and triode conditions correctly.
- ch 6 [high] Lead: It says one transistor works as an analog transmission gate. A standard CMOS transmission gate uses an nMOS and a pMOS in parallel; a single device is a pass transistor or switch.
- ch 6 [low] Section 2, after the gain formula: The approximation Av ≈ −gmRD drops the load RL. It is valid only when RL is also much larger than RD, or when there is no load.
- ch 7 [low] Section 2, body thickness sentence: "typical values are tens of nanometres or less" is too loose to be useful; bodies of tens of nanometres are only just fully depleted at light doping, and real UTB/FD-SOI bodies are far thinner. A student may take 50-90 nm as a design target.
- ch 7 [low] Section 3, MESFET current sentence: "Current saturates above pinch-off" is ambiguous: it does not say whether 'above' means gate voltage beyond V_P or drain voltage beyond saturation, and these are different conditions.
- ch 7 [low] Section 4, first paragraph: Saying the wider-gap layer is doped and supplies the electrons fits AlGaAs/GaAs but not AlGaN/GaN, where most of the 2DEG comes from polarization charges at the interface and deliberate doping is not needed. The text lists AlGaN/GaN as an example, so the statement is incomplete for one of its own examples.
- ch 7 [low] Section 4, comparison table: The column is headed "Gate control" but the UTB row answers with body thickness ("thin fully depleted body"), which is not a gate-control feature; the row does not match its own column.
- ch 8 [low] Section 2 (noise margins) and the VTC figure: The chapter defines V_IL and V_IH correctly as the points where the VTC slope is −1, but then gives them as 0.6 V and 2.7 V. Those are the input levels where the nMOS turns on and the pMOS turns off; at those points the slope of the drawn curve is 0, not −1 (between them the straight-line sketch has slope about −1.57). So the numbers do not match the definition just stated, and the noise margins 0.6 V come out smaller than the true ones. A student who follows the definition and reads the real slope −1 points off a VTC will get a different (larger) answer.
- ch 8 [low] Section 3 (power-delay product): PDP = P_dyn × t_p is a figure of merit in joules, not literally the energy of one switching event. The energy for one 0→1 output transition is C_L V_DD² (the 1→0 transition takes the same again from the supply through the pMOS). PDP and C_L V_DD² differ by the factor α f t_p, so calling PDP 'energy per switching event' without qualification can mislead.
- ch 9 [low] Section 2, Hot carriers and punch-through: The sentence 'some carriers enter the oxide, and thin oxides leak by tunneling' links oxide tunneling to hot-carrier damage. Tunneling gate leakage is a separate small-geometry effect caused by a thin oxide under a vertical field, not by impact ionization or carriers entering the oxide.
- ch 9 [low] Section 3, Design responses: Halo (pocket) implants are grouped with lightly doped drains as ways to 'spread the peak field'. An LDD does spread the drain field, but a halo works by raising the doping near the source and drain inside the channel, which narrows the drain depletion region and stops it reaching the source.
- ch 9 [low] Section 2, Channel-length modulation: The expression I_D = ½ μ_eff C_ox (W/L)(V_GS - V_T)²(1 + λV_DS) is the long-channel square law, yet the section is about short channels and the exam traps tell students not to use the square law there. A student can carry the wrong core current into a short-channel numerical.
- ch 9 [low] Figure and its caption: The caption says 'the slope of the falling line is DIBL'. That line falls with V_DS, so its slope is about -31.6 mV/V, while DIBL as defined in Section 1 is the positive number 31.6 mV/V. The sign can confuse a student reading the graph.
