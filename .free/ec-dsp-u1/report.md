# ec-dsp-u1: free-model run

- Book: `books/ece/ec-dsp/ec-dsp-u1.html`
- Status: ok
- Model calls so far: 34 (131,922 tokens in, 311,155 out), 11.4 minutes

## Checker

```
ec-dsp-u1.html: 8 chapters, 13424 words, 9 figures, 162 KB
OK
```

## For the reviewer

- chapter 1: the figure cannot be drawn: tree is too wide (5 leaves); use fewer leaves or shorter labels
- chapter 1: the figure could not be drawn; a plain box diagram stands in for it

## Reviewer notes (after any revision)

- ch 1 [high] Section 2, Exam traps and Q6 answer: The text has lost the '<' comparisons. It reads 'Causal: x[n]=0 for n0', 'Non-causal: has at least one nonzero sample for nBounded', 'Causal means zero for n0', and Q6 'nonzero at n0'. A student cannot read the causal/non-causal definition or the bounded definition, and 'nBounded' merges two separate terms.
- ch 1 [high] Section 3, real exponential: The growth and decay conditions are incomplete: 'If |a|1 it grows; a=1 is constant; a=-1 alternates.' The decay case for |a|<1 is missing, and the growth condition is malformed.
- ch 1 [high] Quiz Q6: The question explicitly asks whether the sequence is causal, anti-causal, non-causal, even or odd. The answer omits the anti-causal classification. A sequence that is nonzero only at n=-1 has zero samples for n>0, so it is anti-causal as well as non-causal.
- ch 1 [low] Section 3, complex exponential: 'ejωn' is missing the superscript; a reader may read e, j, ω and n as separate factors.
- ch 2 [low] Section 2, first two paragraphs on compression and expansion: The descriptions say x[Mn] 'keeps samples at original indices 0, M, 2M, ...' and x[n/M] 'places x[n] at n=0, M, 2M, ...'. Both lists leave out negative indices, even though y[n]=x[Mn] and y[n]=x[n/M] are defined for every integer n, so samples at negative multiples of M are also kept or placed. A student with a nonzero sample at, say, n=-2 could wrongly conclude x[2n] throws it away. The wording also does not clearly separate the original index from the output index.
- ch 2 [low] Section 2, sentence 'For M=2 this doubles the index spacing': The sentence is ambiguous. In x[2n] the kept samples appear at consecutive output indices n=0,1,2,..., as the figure shows; what doubles is the step in the original index (2 per output sample). A student may read it as the output spacing doubling, which is the opposite of what x[2n] does.
- ch 3 [high] Quiz Q2 answer: The answer is corrupted and unreadable: "If |x[n]| ≤ Bx y x and By finite numbers that do not depend on n." The implication, the output bound and the definition of Bx/By are all lost, so a student revising from this answer learns nothing correct.
- ch 3 [high] Section 3, stability test paragraph: "To test, take the worst bounded input — usually x[n] = 1 for all n, or a unit step — and see whether the output stays finite" is a wrong test. Checking one bounded input can only disprove stability; it can never prove it. Counter-example: y[n] = x[n] + n(x[n] − x[n−1]) gives y[n] = 1 for x[n] = 1, yet x[n] = (−1)ⁿ (bounded by 1) drives the output to grow with n. This also contradicts the chapter's own exam trap that stability asks about every bounded input.
- ch 3 [low] Lead paragraph: "Each test compares two outputs of the same rule" is only true of linearity and time invariance. Causality compares input and output indices; stability compares an input bound with an output bound.
- ch 3 [low] Section 3, stability paragraph: "y[n] = n, which passes every number as n grows" is unclear English for an unbounded sequence.
- ch 3 [low] Worked example 1, part (b), steps 3–4: The shift test uses x1[n] = 1, which is unchanged by a delay, so the delayed input and the original input look identical. The verdict is correct, but a student may not see that a delay was actually applied.
- ch 4 [high] Exam traps, first trap: The trap says y[1] is '1×2+2×1, not 2×1', but no student gets 2×1 from index-by-index multiplication; the pointwise product at index 1 is x[1]h[1] = 2×2 = 4, which is not 2×1. Worse, 2×2 = 4 coincidentally equals the true y[1] = 4, so the example chosen does not show the error at all and the sentence confuses instead of warning.
- ch 4 [low] Section 3, first paragraph: 'If the first nonzero samples are at n=nx and n=nh, the output starts at nx+nh; only the length formula is unchanged' reads as if something else does change, and 'only ... is unchanged' is unclear.
- ch 4 [low] Section 3, frequency response sentence: The exponents lost their superscripts: 'H(ejω) = Σ h[n] e−jωn' reads as e times j times ω, and the same happens in |H(ejω)| and ∠H(ejω). Everywhere else the chapter uses <sub>/<sup> correctly, so this looks like a typo to the student.
- ch 4 [low] Section 1 (x[n] = Σk=−∞∞ x[k] δ[n−k]) and Worked example step 1 (Σk=02): The summation limits are run together with the index ('Σk=−∞∞', 'Σk=02'), so the upper and lower limits cannot be read; the reader cannot tell Σ from k = 0 to 2 versus k = 02.
- ch 4 [low] Worked example step 6: 'n3: no overlap' is garbled; the condition symbol is missing and a student cannot tell which n values are meant.
- ch 4 [low] Quiz Q7 answer: The absolute-sum part of the answer is garbled into 'u[n]=0 for nn=0∞|a|n=1/(1−|a|)', which mixes the causality reason and the geometric-series sum into unreadable text.
- ch 5 [high] Section 3, stability from the roots: The key sentence is garbled: it reads "If every root satisfies |αi|in decays as n grows, and the system is stable." The condition (<1) and the words connecting it to the decaying mode are missing, so a student cannot tell that the stability test is |αi|<1 and that this makes each mode αi^n decay.
- ch 5 [low] Section 2, two causes two responses: The sentence about naming suggests ZIR = natural response and ZSR = forced response. In standard textbooks the natural response is the homogeneous part of the total response, with constants fixed by the total initial conditions, so it does not generally equal the ZIR. In this chapter's own worked example the natural response is zero while the ZIR is (0.5)^n.
- ch 5 [low] Section 1, Section 3, Worked example, Exam traps and Quiz: Every exponent appears on the baseline instead of as a superscript: "try y[n]=αn" should be y[n]=α^n, "ciαin" should be ciαi^n, "(0.5)n" should be (0.5)^n, "Σk=0n(0.5)n−k" should show the limits k=0 to n with exponent n−k. A student copying these may read αn as α times n.
- ch 6 [high] Section 2 (lag sign) and Exam traps (Lag sign): The alternative formula Σ x[n+l]y[n] is not a different lag convention. By changing the dummy index it equals rxy[l]=Σ x[n]y[n−l], so it does not mirror the lag plot. The mirrored convention is Σ x[n]y[n+l] (equivalently Σ x[n−l]y[n]), which equals rxy[−l].
- ch 6 [low] Figure: The caption says the cross-correlation values are lower, but at lags ±2 the plotted cross value equals the auto value (1). The statement is only true near lag zero.
- ch 6 [low] Section 3, Echo detection: The zero-lag auto-correlation peak is not the direct sound alone. It is the overall self-similarity/energy of the recording, and the echo also contributes to it. The echo appears as secondary peaks at lags ±D, not only one positive-lag peak.
- ch 6 [low] Section 3, Radar and sonar: The peak lag is a round-trip delay. Converting it to range needs the propagation speed and a factor of 1/2.
- ch 6 [low] Section 3, Pitch detection: The auto-correlation peak gives the pitch period, not the pitch frequency directly.
- ch 6 [low] Beyond: Cross-correlation in the frequency domain is not plain multiplication. Under this chapter's convention it needs a conjugate or time reversal, e.g. DTFT of rxy is X(e^{jω})Y*(e^{jω}).
- ch 7 [low] Section 3, first line: The blanket statement 'When fs ≤ 2fmax the copies overlap' is imprecise at the equality. At fs = 2fmax the spectral copies only touch; a strictly band-limited signal (no component exactly at fmax) is still reconstructable, and only a component sitting exactly at fmax is lost. This sits awkwardly with the later trap that correctly calls fs = 2fmax a boundary, not an overlap.
- ch 7 [low] Figure (sampling and reconstruction path): The block diagram feeds the sampler straight into the reconstruction lowpass, with no digital-to-analog converter or zero-order hold shown. Section 1 lists 'Convert back with a DAC' and Section 4 makes the hold central, so a student can misread the sampler's output as an analog staircase.
- ch 8 [low] section 3 (only a band of frequencies is unique): "The highest digital frequency is near π rad/sample" is vague; the highest unique digital frequency is exactly π rad/sample, not merely near it. A student may read "near π" as allowing values slightly above π, which would then fold back to a different (lower) frequency.
