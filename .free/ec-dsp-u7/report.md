# ec-dsp-u7: free-model run

- Book: `books/ece/ec-dsp/ec-dsp-u7.html`
- Status: ok
- Model calls so far: 27 (116,138 tokens in, 292,761 out), 5.0 minutes

## Checker

```
ec-dsp-u7.html: 9 chapters, 17728 words, 10 figures, 180 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [low] Worked example 1, step 1: The phrase "cutoff coefficient is 1/M = 0.25" is not a standard term and mixes two different quantities. 1/M = 0.25 is a ratio, while the cutoff is 0.25π radians/sample. A student can read this as cutoff = 0.25 radians/sample, which is a factor of π too small.
- ch 1 [low] Worked example 1, opening line: "A signal x[n] = ... is sampled at fs = 8000 samples/s" is loose. x[n] is already a discrete-time signal; sampling at fs produces x[n] from an analog signal.
- ch 1 [low] Section 3, anti-aliasing filter specification: "with a transition band placed just below π/M" is vague. It does not say which edge sits where, so a student cannot turn it into passband and stopband edges for a design problem.
- ch 1 [low] Figure caption and block note for ↓M: The note "keep n = 0, M, 2M" uses n, but in the text n is the output sample index and nM is the input index. The same letter means two different things.
- ch 2 [low] Section 1 (and Q2 answer): The exponents are not marked up: "Xu(z) = X(zL)" reads as X of z times L, and "X(ejω)" / "X(ejωL)" read as e times jω. In a phone-rendered page a student can misread the key upsampling identity.
- ch 2 [low] Section 3: "A FOH joins consecutive samples with straight lines: h[m] is a triangle spanning two sample intervals" does not say at which rate the intervals are counted (each interval is L high-rate samples), and the symmetric triangle from −L to L is noncausal, which conflicts with the following claim that both ZOH and FOH are causal.
- ch 2 [low] Exam traps, first bullet: The amplitude loss and the power loss are mixed in one explanation. Gain 1 makes the amplitude 1/L of the correct value (power 1/L²); the sentence "the zero insertion already reduced the average power by L" does not justify the amplitude error and can confuse the two quantities.
- ch 2 [low] Quiz Q5: "The images start at 2π/L" is imprecise. The images are centred at ±2πk/L; for a baseband-limited input the first image already occupies the band just above π/L, so a student may believe there is an empty gap between π/L and 2π/L.
- ch 3 [low] Section 1, DTFT statement: The expression is written as 'U(ejω) = X(ejωL)'. Without superscript markup, a phone reader sees e times j times omega, and the factor L is easily mistaken for a multiplier outside the exponent.
- ch 3 [low] Lead paragraph: 'The ratio of the two rates gives L and M in lowest terms' does not say which ratio. A student can read it as fold/fnew and swap L and M.
- ch 3 [low] Worked example, step 6, and the cutoff-slip trap: The symbol is typed as 'ω_c' with an underscore, while the rest of the chapter uses ω<sub>c</sub>. Inconsistent notation on a phone screen.
- ch 3 [low] Quiz Q5, answer: The working reads '48000/44100 reduces by gcd 300 to 160/147, so the new rate is the numerator side: L = 147'. The fraction 160/147 is fold/fnew, but L = 147 is the numerator of the other fraction, so the sentence contradicts its own number.
- ch 3 [low] Quiz Q4, answer: With the full 0–4 kHz band of an 8 kHz input, the passband edge at the 24 kHz intermediate rate is 2π × 4000 ÷ 24000 = π/3, which is exactly the ideal cutoff. The transition band is therefore zero wide, so no real filter can meet it; the answer as stated can mislead a student into thinking a practical design exists.
- ch 4 [high] Worked example 1, step 11 and answer: The multiplication count compares two different things. For the three kept samples v[0], v[3], v[6], the direct route and the branch form multiply exactly the same 10 nonzero coefficient-data pairs (1 + 4 + 5). The direct route is charged 3 × 6 = 18 only because zero-data terms are counted for it but not for the branches, so 'branch form uses only nonzero ... products' is presented as a property of polyphase, which it is not. A student concludes that polyphase saves multiplications inside one output, contradicting Section 2, which says polyphase still does N multiplies per output.
- ch 4 [low] Section 2, commutator model: 'The switch collects branch outputs in order and gives y[m].' A collecting switch is the interpolation picture. In the decimator the M branch outputs are added, and the sentence can make a student look for an output switch that is not there.
- ch 5 [high] Section 3, after the H(z) formula: The sentence 'For real signals Sdx = Sxd, so the order is harmless' is false. For real signals the cross power spectral densities satisfy S_dx(e^{jω}) = S_xd*(e^{jω}), not equality in general. The order in the numerator matters.
- ch 5 [high] Worked example 1, step 7: 'both values lie inside 0 ≤ J ≤ σ_d² = 1 as they must' is wrong. J(w) can exceed σ_d² for a non-optimal w; only J_min ≤ σ_d² is guaranteed.
- ch 5 [low] Section 3, spectral factorisation sentence and causal formula: L(z−1) is written without a superscript, so it can be read as L(z minus 1) rather than L(z⁻¹).
- ch 5 [low] Worked example 1, step 1: 'Real signals, so H becomes T' is ambiguous because H is also used for the filter transfer function H(z).
- ch 5 [low] Section 2, bullet list: The bullet 'Solve R w = p directly rather than forming R−1' writes R−1 without a superscript, inconsistent with R<sup>−1</sup> elsewhere.
- ch 6 [low] Section 1, operation count: The arithmetic does not match the words. 'Each tap costs one multiply-add' gives M operations, not 2M. In fact LMS needs two multiply-adds per tap per sample: M for the filter output y[n] and M for the tap update. So the stated 2M is only right if it means 2M multiply-adds (about 4M basic operations), which the sentence does not say.
- ch 6 [low] Section 2, time constants: The decay factor and the time constant belong to two different quantities. A mode of the tap-weight error decays like (1 − μλ_i)ⁿ, whose time constant is 1/(μλ_i). The figure 1/(2μλ_i) belongs to the mean-square-error learning curve, which decays like (1 − 2μλ_i)ⁿ for small μ. As written, the sentence pairs (1 − μλ_i)ⁿ with 1/(2μλ_i) and is off by a factor of two.
- ch 6 [low] Quiz Q2: The answer says λ_max is a property of the input signal, 'not the filter order'. That is wrong in general: λ_max is the largest eigenvalue of the M×M correlation matrix R, and for a correlated input the eigenvalues do change with M (they are bounded by the peak of the input power spectrum and approach it as M grows).
- ch 6 [low] Lead, Section 1, Section 3 and Beyond (cross-references): The chapter points to other chapters ('Chapter 7.5', 'Unit 6, Word Length Effects and DSP Processors', 'the FFT of Unit 3') but none of these is a link, so a student reading on a phone cannot jump to them.
- ch 7 [high] Section 2, stability paragraph ("For a stable, minimum-phase error filter every |km|m stays positive"): The sentence is garbled and, as printed, states no stability condition at all. It drops the key requirement |k_m| < 1, which is exactly what the recursion is used to check. A student reading this cannot tell when the filter is stable.
- ch 7 [high] Exam traps, stability bullet ("Stability: |km|k."): The trap is truncated to a meaningless symbol string, so the point of the trap (stability is checked one reflection coefficient at a time, not on the a_k) is lost.
- ch 7 [low] Exam traps, stability bullet, second sentence ("A stable filter can have |a1|>1"): For order 1 the single coefficient is a1 = k1, so stability forces |a1| < 1. Stated without an order qualifier, the sentence contradicts the order-1 case and can confuse a student who tests it on a first-order example.
- ch 7 [low] Section 2, "If some |km|≥1" and Section 2 final paragraph: Two small gaps. First, the case |k_m| = 1 is lumped with |k_m| > 1; at |k_m| = 1 the error power becomes exactly zero (a perfect, deterministic prediction), not merely negative, and the recursion cannot continue because later stages divide by E_m = 0. Second, the recursion and the figure speak of "lattice stages", but a lattice (forward/backward error pair, the two multipliers per stage) is never described anywhere in the chapter.
- ch 8 [high] Section 1, sentence after the biased-autocorrelation formula: It says windowing the data is the same as smoothing the autocorrelation. This is reversed. Windowing the data smooths the periodogram/spectrum; multiplying the autocorrelation by a lag window is what tapers the autocorrelation and smooths the periodogram.
- ch 8 [low] Section 3, Yule-Walker sentence: The vector r in R a = −r is not defined. Only r̂[k] is introduced, so a student may not know that r is the vector of autocorrelation lags.
- ch 8 [low] Section 3 and Quiz Q7: A(z) is called the 'model filter' and 'AR model filter', but standard terminology makes A(z) the prediction-error/whitening polynomial; the AR synthesis/model filter is 1/A(z). The PSD formula is correct, but the naming can mislead.
- ch 8 [low] Section 1 and worked example step 4: 'Power per cycle per sample' is nonstandard and can be read as per cycle and per sample. Since f is in cycles/sample, the unit should be power per unit normalized frequency.
- ch 9 [high] Section 4 (repeated in quiz Q7 answer): The LMS step-size bound is printed as "0 max", which is not a condition at all; the right-hand side and the symbol mu have been lost. The text also calls it a necessary condition, while the standard statement is a sufficient condition for convergence of the mean.
- ch 9 [high] Section 2, polyphase paragraph: The sentence "160 short branches run at 44.1 kHz, and 147 branches run at 48 kHz" describes a structure that does not exist and it contradicts the claim it is meant to support: 160 branches at the input rate still produce the full 7.056 MHz high-rate stream, so nothing has been saved yet.
- ch 9 [low] Section 2, second paragraph: "the decimator throws away 147 of them" is quantitatively wrong. The decimation factor is M = 147, so the decimator keeps one high-rate sample out of every 147 and discards 146; it never discards 147 out of the 160 computed per input sample.
- ch 9 [low] Section 1, subband and transform coders paragraph: "Both depend on the polyphase and filter-bank ideas of polyphase structures" repeats the word polyphase and is garbled, so the point of the cross-reference is lost.
