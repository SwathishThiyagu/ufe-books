# ec-dsp-u2: free-model run

- Book: `books/ece/ec-dsp/ec-dsp-u2.html`
- Status: ok
- Model calls so far: 25 (99,351 tokens in, 236,894 out), 3.9 minutes

## Checker

```
ec-dsp-u2.html: 8 chapters, 12908 words, 9 figures, 148 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [low] Exam traps, bullet 1: "Do not put Ω0T = 2π into a discrete-time formula without changing symbols" is confusing. It does not say which T (the signal period or the sampling interval), and Ω0T = 2π is correct only when T is the signal period. In discrete time the relevant relation is ω0 = Ω0Ts rad/sample.
- ch 1 [low] Exam traps, bullet 5: The sentence says a square wave "violates smoothness but still has a Fourier series". A square wave actually satisfies all three Dirichlet conditions (finite jumps, finite maxima and minima, finite area over one period). The Gibbs overshoot is not a failure of convergence, so the wording invites the wrong conclusion.
- ch 1 [low] Section 2, convergence sentence: "A finite-energy condition ∫|x(t)|² dt < ∞ is sufficient" is stated without qualification. Finite energy guarantees only mean-square convergence of the transform, not pointwise convergence; the two conditions are being mixed.
- ch 1 [low] Worked example 1, steps 1 to 7: Each line repeats the label: "step 1: Step 1: T = 2 ms ...". The doubled label reads like a formatting bug.
- ch 1 [low] Quiz Q7: Ω0 and Ωc appear only as symbols. The question reuses the square wave of Q3 but never states its Ω0, so a student cannot place the cutoff numerically.
- ch 1 [low] Quiz Q4: y(t) = x(t−2) gives the delay as a bare number. Students drop units in phase answers.
- ch 1 [low] Section 3, closing sentence: The text says "for the discrete counterpart see Chapter 2.2" and the Beyond box says "continue to the DTFT chapter", but neither is a link, so a phone reader cannot jump to that chapter.
- ch 2 [high] Section 1, ROC sentence for 0.5ⁿu[n]: The condition is printed as '|0.5z−1|0.5', which has no inequality and does not state the ROC. A student cannot tell whether it means <, >, or equality.
- ch 2 [high] Section 2, right-sided bullet: The bullet is garbled ('x[n]=0 for nr') and reverses the boundary point: for N<0 it is z=∞ that may be excluded, not z=0. It also omits the outside-circle ROC.
- ch 2 [high] Section 2, left-sided bullet: The ROC is printed as '|z|0' and the exclusion is reversed: for N>0 it is z=0 that may be excluded, not z=∞.
- ch 2 [high] Worked example 1, step 2: The geometric-series condition is printed 'for |r|−1' and the result as '|0.5z−1|0.5'; both are missing inequality signs, so the convergence condition and ROC are wrong or incomplete.
- ch 2 [high] Worked example 1, step 5: The sentence 'This converges when |z/0.5|−1).' is garbled and does not give the correct ROC |z|<0.5.
- ch 2 [high] Quiz Q3: The convergence condition is printed '|2z⁻¹|2', not a valid inequality, and the ROC |z|>2 is missing.
- ch 2 [low] Section 1, Section 3, Worked example 1, and quiz formulas: Several exponents are missing or written as ordinary characters, e.g. 0.5nu[n], (0.5z−1)n, z−n₀X(z), anx[n], ejω, e−jωn. They can be read as multiplication or subtraction.
- ch 3 [high] Section 1, the definition line after the first formula: The definition of the unit step is corrupted: it reads "u[n]=1 for n≥0 and 0 for n|a| is the exterior of a circle." Two sentences have run together, so the condition n<0 is missing and the ROC sentence about the exterior of a circle is fused into the u[n] definition. A student cannot tell what u[n] is at negative n or what the ROC sentence belongs to.
- ch 3 [low] Section 1, ROC reading paragraph: "outside the largest pole" and "inside the smallest pole" are loose: poles are complex numbers, so "largest" and "smallest" should mean largest and smallest in magnitude, otherwise a student may compare real parts.
- ch 3 [low] Section 3, finite-length sequence formula: The notation "z⁻ᴺ¹" and "z⁻ᴺ²" mixes a superscript letter with a subscript digit and is hard to read on a phone; the sum is also written with an ellipsis instead of a summation sign.
- ch 4 [high] Section 2, bullet on pole contribution to h[n]: The sentence is incomplete: 'If |p|1 it grows' — the decay case and the inequality sign are missing, so the rule reads as a contradiction and a student cannot use it.
- ch 4 [high] Section 3, first paragraph (and the causal ROC statement): The condition is garbled: 'A causal sequence has h[n]=0 for nr_max, where r_max is the largest pole magnitude.' Both the right-hand side of the time condition and the ROC inequality are lost, and r_min is used later without being defined.
- ch 4 [high] Quiz Q2 answer: The answer is truncated and never gives the ROC: 'A causal sequence h[n] is zero for nr_max, where r_max is the largest pole magnitude.' It does not answer why the ROC is outside the outermost pole.
- ch 4 [high] Quiz Q6 answer: The reasoning is garbled: '|±j0.9|=0.90.9 includes |z|=1'. The value 0.9, the comparison with 1, and the ROC inequality are run together, so the justification is unreadable.
- ch 4 [low] Section 3, example H(z)=1/(1−z⁻¹): 'has a pole at z=1 and a step response, which does not decay' mixes up the impulse response and the step response. The impulse response is u[n] (constant, not decaying); the step response is a ramp (n+1)u[n], which grows.
- ch 4 [low] Section 2 and Section 3, symbol A(z): A(z) is first defined as the denominator 'after clearing negative powers' (a polynomial in positive z), then in Section 3 as A(z)=1+a₁z⁻¹+…+a_N z⁻ᴺ (powers of z⁻¹). The same symbol means two different polynomials.
- ch 4 [low] Exam traps, fourth bullet: 'after multiplying by zN' is missing the exponent mark; students may read it as z times N, and N is also the denominator order.
- ch 4 [low] Figure: The unit circle is represented by a single node at (1, 0) labelled '|z|=1', so the drawing cannot show which poles lie inside or outside the circle, even though the caption relies on that comparison.
- ch 5 [high] Section 1 (Definition and convergence): A sentence is broken and unreadable: "Σ |x[n]| nu[n] satisfies it when |a| < 1, because the sum is 1/(1 − |a|)". The absolute-summability condition and the name of the geometric sequence have been lost, so the student cannot tell what is being summed or which sequence satisfies the condition.
- ch 5 [high] Worked example 1, step 3: Step 3 is garbled: "for |r| −jω and |r| = 0.5 jω) = 1/(1 − 0.5 e−jω)". The convergence condition |r| < 1, the substitution r = 0.5 e<sup>−jω</sup> and part of the formula are missing, so the step cannot be followed.
- ch 5 [low] Section 2 (Properties), multiplication/windowing bullet: It says x[n]w[n] gives "a periodic convolution of X and W" but omits the 1/2π scale factor, which students then drop in numerical problems.
- ch 5 [low] Exam traps, absolute summability bullet: "finite-energy sequences can have DTFTs that are not ordinary functions" is vague and can be misread as saying such sequences have no DTFT. They do; only the mode of convergence and the continuity of X change.
- ch 6 [low] Quiz Q7: The question gives a single pole at z = 0.9e^{jπ/2} with real coefficients implied everywhere else in the chapter. A real h[n] needs the conjugate pole at z = 0.9e^{−jπ/2} as well. With the pair, the peak gain is 1/(0.1 × 1.9) ≈ 5.3, not 10. Also 'no zeros' is not exact: H(z) = 1/(1 − p z^{−1}) has a zero at z = 0.
- ch 6 [low] Section 1, last paragraph: The sentence 'For real h[n], H(e^{−jω}) is the conjugate of H(e^{jω}), and H repeats every 2π' attaches 2π periodicity to real h[n]. Periodicity holds for every h[n]; only the conjugate symmetry needs real coefficients.
- ch 6 [low] Section 2, group delay and phase delay: Group delay and phase delay are defined without units, while the rest of the chapter is careful with units. A student may not know these are sample counts.
- ch 6 [low] Section 2, ideal filter list: The line 'Their impulse responses are two-sided sinc shapes' is loose for the ideal bandpass: its impulse response is a sinc multiplied by a cosine (two shifted sincs), not a plain sinc.
- ch 7 [low] Figure: The row labels and the caption use X[k], while the chapter defines the DFS coefficient as X̃[k]. A student can read X[k] as the DFT of one period (which the chapter elsewhere treats as a separate thing) and get confused about which symbol is which.
- ch 7 [low] Section 2, LTI paragraph: 'input e^{j2πkn/N} is multiplied by H(e^{j2πk/N})' has no clear subject; it reads as if the input itself gets multiplied before entering the system, not as if the system scales that eigen-component.
- ch 7 [low] Section 2, cosine pair: The cosine pair is stated only for 0 < r < N/2. The even-N case r = N/2, where the two exponentials coincide and X̃[N/2] = N, is never mentioned, so a student applying the N/2-at-both-bins rule there gets 2 coefficients instead of 1.
- ch 8 [low] Section 1, sentence explaining why |H_ap| = 1: The phrase 'the numerator is the complex conjugate of the denominator scaled by a' is imprecise. On |z| = 1 the numerator z⁻¹ − a equals z̄(1 − a z), which is z̄ times the conjugate of the denominator 1 − a z⁻¹; the factor is z̄ (unit modulus), not a. The identity printed after it, |1 − a e^{jω}| = |e^{jω} − a|, is correct, so only the wording misleads.
- ch 8 [low] Exam traps, fourth bullet: The bullet quotes H_ap(z) = (z⁻¹ − a)/(1 − a z⁻¹) and then says the zero is at 1/conj(a) for complex a. For that exact expression with complex a the zero is 1/a and the system is not all-pass at all; the conjugate appears only in the properly formed complex all-pass section.
- ch 8 [low] Section 3, first line: 'Any rational system H(z) can be written as H = H_min·H_ap' is stated too broadly. The construction needs a causal stable H with no zeros on the unit circle; a zero on the circle cannot be moved inside while keeping the same gain.
