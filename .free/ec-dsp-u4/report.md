# ec-dsp-u4: free-model run

- Book: `books/ece/ec-dsp/ec-dsp-u4.html`
- Status: ok
- Model calls so far: 29 (140,023 tokens in, 334,405 out), 6.7 minutes

## Checker

```
ec-dsp-u4.html: 8 chapters, 15918 words, 9 figures, 167 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [high] Section 1 (frequency symbols), Exam traps, Worked example 1, Quiz Q5: The symbol fs is used for two different things in the same chapter: the stopband edge frequency (low-pass stopband is f ≥ fs; transition ratio = fs/fp = 1.5 in the worked example) and the sampling frequency (ω = ΩT = 2πf/fs; Q5 computes 2πfp/fs with fs = 10 kHz). A student cannot tell which fs is meant and may divide by the wrong quantity.
- ch 1 [high] Section 2 (definition of N) versus Section 3 (symmetry formula): Section 2 defines N as the filter order, that is the filter length minus one, for an FIR filter. Section 3 then writes the symmetry condition as h[n] = ±h[N − 1 − n], which is correct only when N is the filter length, not the order. The same symbol N carries two contradictory meanings one paragraph apart.
- ch 1 [low] Section 3, sentence on exact linear phase: The formula h[n] = ±h[N − 1 − n] lumps the symmetric and antisymmetric cases together as 'exact linear phase'. An antisymmetric impulse response gives a generalized linear phase with an extra 90° phase shift and always has a zero at z = 1, so it can never realize a low-pass filter. The sentence as written suggests the minus sign is a free choice for any design.
- ch 1 [low] Section 1, band-stop bullet: 'Band-stop: stops fs1 to fs2, passes outside fp1 and fp2' is vague — 'outside fp1 and fp2' can be read as outside the pair of points rather than below fp1 and above fp2.
- ch 2 [high] Quiz Q6: The answer contradicts itself and gives the wrong end of the window. Raising Ωc to fix a missed passband can go on only until the stopband spec is just met, which is the upper (right) end of the window, not the 'bottom'. The bottom/left end is the passband-tight boundary; reaching it would not break the stopband, it is the point where the passband becomes exactly met.
- ch 2 [low] Section 2, paragraph on group delay: 'The group delay peaks near Ωc' is loose. For N = 2 the delay maximum is at Ω ≈ 0.64Ωc, clearly below the corner, and for all orders the peak sits below Ωc rather than at it.
- ch 2 [low] Section 1, maximally-flat paragraph: The justification 'No filter of order N can make more of them zero there, because the first 2N−1 Taylor coefficients are already those of a constant' is circular: it restates the fact instead of giving the reason.
- ch 2 [low] Section 1, Section 2 and Section 3 running text: Exponents lose their superscripts outside the displayed formulas: '(Ω/Ωc)2N', '(Ω/Ωc)2N grows', '1/(1 + xN) = 1 − xN + x2N', 's2N = (−1)N+1Ωc2N', '(Ωp/Ωc)2N', '(Ωs/Ωc)2N', '10Ap/10 − 1', '10As/10 − 1'. Read literally, 'xN' and '(−1)N+1' look like products, and '10Ap/10' cannot be read at all.
- ch 2 [low] Worked example 1, step 6: The loss is written as '10 log₁₀(0.8552) = 0.68 dB', but 10 log₁₀(0.8552) = −0.68 dB. The number is right, the sign of the expression is not.
- ch 3 [high] Section 1, Section 2, worked example steps 2–3, quiz Q1 and Q3: Several exponents lost their superscript markup, so the formulas as printed are numerically wrong. In Section 1 'ε = √(100.1 − 1) = 0.5088' literally means 100.1 − 1, and 20log10 of the result is not near 1 dB. In step 2 '√(101/10 − 1)' reads as √(10.1 − 1) ≈ 3.02, not 0.5088. In step 3 '1040/10 − 1 = 104 − 1 = 9999' is arithmetically false (104 − 1 = 103). Section 2's '10As/10', Q1's '10Ap/10' and Q3's '√(100.05 − 1)' have the same defect.
- ch 3 [high] Section 3, and worked example step 6 and answer: The saving is described as 'three second-order sections' and 'three fewer multipliers'. Order and section count are not the same thing: one second-order section holds two poles, so an order difference of 3 is about one and a half biquads (order 8 needs four biquads, order 5 needs two biquads plus one first-order section). Multiplications also depend on the realisation, so they do not drop one-for-one with order.
- ch 3 [low] Section 2, third paragraph: 'There is no −3 dB point inside the passband; Ωp marks where the ripple ends' is true only while Ap < 3 dB. If a specification asks for Ap = 3 dB or more, the response at Ωp is already below −3 dB and a −3 dB frequency does exist inside the passband.
- ch 4 [high] Quiz Q5 answer: The direction of the order argument is inverted. In the prototype low-pass order formula (passband edge 1 rad/s), a mapped stopband edge Ω's that is LARGER than assumed means the stopband starts further from the passband and needs a LOWER order. The answer says a larger mapped value needs a higher order than 3.
- ch 4 [low] Quiz Q2 answer: 'The substitution reuses the same order and pole pattern' contradicts Section 1 and the exam traps, which say band-pass and band-stop double the order to 2N.
- ch 4 [low] Section 1, first paragraph: It says 's = jΩ is the complex frequency variable'. That is wrong: s is complex, s = σ + jΩ, and jΩ is only its value on the imaginary axis.
- ch 4 [low] Section 2: The sentence 'its two passband edges map close to the prototype edge' is misleading: both passband edges map exactly to 1 rad/s by construction, for every band width. Only the stopband edge moves nearer to 1 as the band gets wider.
- ch 5 [low] Section 2, pole/zero mapping paragraph: It says 'analog frequency Ω maps to digital angle ΩT' with no caveat. Read alone, this suggests a one-to-one mapping and clashes with Section 3, where Ω and Ω + 2π/T land on the same digital angle. A student can miss why aliasing exists at all.
- ch 5 [low] Section 1, partial-fraction derivation: The derivation silently assumes H_a(s) is strictly proper (numerator degree below denominator degree). If H_a(s) has a direct term, sampling h_a(t) also produces a T δ[n] term (a straight feed-through from input to output) that the sum Σ T rᵢ/(1 − e^(pᵢT) z⁻¹) does not contain.
- ch 5 [low] Quiz Q6 answer: 'scale H(1) if dc must be exact' is compressed to the point of being ambiguous; it can be read as 'scale the number H(1)' rather than 'rescale the whole transfer function'.
- ch 6 [high] Worked example 1, step 3: The comparison is stated the wrong way round. 0.3π/0.2π = 1.5 is smaller than the prewarped ratio 1.568, so the unprewarped ratio is narrower, not wider. The sentence 'which is wider' contradicts the numbers and contradicts its own conclusion that the order comes out too small.
- ch 6 [low] Figure caption (and Exam traps, first bullet): The caption says the curve rises far above the line 'once ω passes about 0.3π', but at ω = 0.3π (0.942 rad/s) the curve is only about 7% higher (1.013 rad/s). The same looseness appears in the trap that calls the error 'huge' above 0.3π. A student may expect a large gap far too early.
- ch 7 [high] Lead; Section 1; Section 2; Worked example 1; Exam traps; Quiz Q7: The forward-difference sign is wrong. The formula dy/dt ≈ (y[n+1]−y[n])/T gives s=(z−1)/T, not s=(1−z)/T. The chapter uses the negative of the forward difference. This flips the pole map: p maps to z=1+pT, not 1−pT. Forward Euler is conditionally stable, not never stable. With H_a(s)=1/(s+2), T=0.1 s, the standard forward rule gives H(z)=0.1 z⁻¹/(1−0.8 z⁻¹), pole z=0.8, dc gain 0.5, and it is stable. The table, figure, example, trap and Q7 are therefore wrong.
- ch 7 [high] Section 2, backward-rule stability paragraph; Quiz Q3 answer: The condition 'Re p  1' is incomplete and false as written. It does not imply |z|<1. The proof needs Re p < 0.
- ch 7 [high] Section 3; Quiz Q4; Quiz Q6: The relation ω=arctan(ΩT) comes from mapping the analog jΩ axis to the interior circle z=1/(1−jΩT). That point is not on the unit circle, so its angle is not the digital frequency response. The digital response is H(e^{jω})=H_a((1−e^{-jω})/T). Therefore the claimed cut-off values and Q6's answer 5.463 rad/s are wrong as digital cut-offs.
- ch 7 [low] Section 3, third paragraph: The mapped jΩ axis is a semicircle of diameter 1, not a quarter circle. Only the argument at the origin sweeps from 0 to π/2.
- ch 8 [high] Quiz Q8: The parallel-form output is not the sum of the section outputs plus the constant C. C is a feedthrough gain, so the input x[n] is multiplied by C. The answer omits x[n] and can be read as adding a fixed DC offset.
- ch 8 [high] Exam traps, bullet 2: The delay line in direct form II stores w[n−1] … w[n−N], not w[n]. w[n] is the current adder output before the first delay. The tap multipliers read w[n] and the delayed w values.
- ch 8 [low] Beyond: MATLAB’s dsp.IIRFilter is a general IIR System object, not the second-order-section cascade object. Naming it as using SOS is factually wrong.
