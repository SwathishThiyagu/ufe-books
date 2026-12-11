# ec-dsp-u5: free-model run

- Book: `books/ece/ec-dsp/ec-dsp-u5.html`
- Status: ok
- Model calls so far: 20 (78,319 tokens in, 167,448 out), 3.5 minutes

## Checker

```
ec-dsp-u5.html: 7 chapters, 11631 words, 8 figures, 142 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [high] Figure caption: The caption says 'only Type II is forced to zero at ω=π'. The chapter's own table and Section 2 say Type III also has H(π)=0, so the caption contradicts them and would teach the wrong forced-zero map.
- ch 1 [low] Section 1 and Quiz Q2: The phase is stated as φ(ω) = −αω (or −αω + π/2). This holds only while the real amplitude A(ω) is positive; where A(ω) changes sign the phase jumps by π. A student reading the flat statement may think the formula is exact everywhere.
- ch 2 [high] Quiz Q1, answer: The model answer is garbled: 'Hd(ω) = e−jωα for |ω| c, and 0 for ωc d[n] = sin(ωc(n−α))/(π(n−α))'. The '<' signs and the symbols ωc and hd were lost (unescaped '<' characters), so the two conditions on |ω| and the start of the hd[n] formula are unreadable. A student copying this answer writes a wrong definition.
- ch 2 [low] Section 3, bandpass formula: The band-edge constraint prints as 'with 0 c1 c2 < π'. The inequality signs and the ω symbols are missing, so the ordering of the two cutoffs is not actually stated.
- ch 2 [low] Section 2, convolution statement: H(ω) is said to be 'the convolution of Hd(ω) with W(ω)'. For DTFTs this is a periodic convolution scaled by 1/2π; dropping the factor gives a wrong amplitude relation and students later mis-scale the ripple argument.
- ch 2 [low] Section 2, 'A wider window reduces ripple width roughly as 1/N': 'Wider window' is ambiguous: it here means a longer window (larger N), but two sentences later 'later windows' means a different window type (Hamming, Kaiser). Students can read the two sentences as contradicting each other.
- ch 3 [low] Section 3, first bullet: The sentence 'Stopband ripple must be below the peak sidelobe' states the comparison in the wrong direction and a student will read it backwards. The requirement is that the window's peak sidelobe (in dB) be lower than the allowed stopband ripple, i.e. more negative than −A.
- ch 3 [low] Section 2, Kaiser formula (I0 series): The Bessel series is printed as I0(x)=Σk=0∞ (x/2)2k/(k!)², with the exponent 2k not raised. Students will read it as (x/2)·2k/(k!)². The other formulas in the chapter use superscript tags, so this is inconsistent.
- ch 3 [low] Figure caption: 'with Blackman closest to zero' is misleading: the Hanning window also reaches exactly 0 at n=0 and n=N−1 (the same as Blackman), as the Hanning plot and the exam trap both show. Only Hamming stops at 0.08.
- ch 4 [low] Figure caption (and aria): The caption says 'The two passband samples and the two stopband samples', but the table shows three passband entries (k = 0, 1, 4 all have |H[k]| = 1) and two stopband entries (k = 2, 3). A student counting the cells sees three 1s and the caption contradicts the picture.
- ch 4 [low] Figure caption: 'H[1]=H[4]' is stated for the complex samples, but after the linear-phase factor is applied H[1] = −0.8090 − j0.5878 and H[4] = −0.8090 + j0.5878. They are conjugates, not equal; the table row shows magnitudes only.
- ch 4 [low] Section 2, third bullet (and Exam traps, bullet 2): 'The linear-phase factor is not a plain sign there' is vague. At k = N/2 with N even, the factor is e^(−jαπ) = ±j, a 90° rotation. This is exactly why a nonzero |H[N/2]| cannot give a real symmetric h[n], so the sample must be 0 for Type II.
- ch 4 [low] Section 1, after the N=5 table: 'It is also the only data needed: all h[n] come from this table' is misleading. The magnitudes alone do not give the designed filter; the delay factor e^(−jα2πk/N) is also needed. The IDFT of the real table [1,1,0,0,1] gives h = [0.6, 0.3236, −0.1236, −0.1236, 0.3236], which is not symmetric about α = 2 and differs from the worked example.
- ch 5 [high] Section 2, cascade form: The sentence 'The total number of coefficients and delays stays the same unless a factor is trivial' is wrong about coefficients, and the next sentence ('a general cascade of first-order sections can use more multipliers than direct form') contradicts it. A first-order section carries two coefficients, so a factorization into small sections normally increases the coefficient count, not keeps it equal.
- ch 5 [low] Section 2, first formula: The transfer function is written H(z)=Σ h[k]z−k; the exponent on z is not shown as a superscript, so it reads as 'z minus k' and clashes with the z⁻¹ notation used everywhere else.
- ch 5 [low] Section 3, folded formula: The floor symbol ⌊ ⌋ in the summation limit ⌊N/2⌋−1 is used without explanation; a second-language reader may not recognise it or may confuse it with a bracket.
- ch 5 [low] Section 3 / Section 4, antisymmetric case: For an antisymmetric filter with odd N, the centre coefficient equals zero (h[(N−1)/2]=−h[(N−1)/2]), so the constant term c vanishes and the centre term needs no multiplier. The chapter never mentions this, so a student may count an unnecessary multiplier on the centre tap.
- ch 6 [low] Lead: "Both need the filter length N and the ripple limits" is not true of least-squares design. Least-squares needs N, the passband/stopband edges and a weight; there are no ripple limits to supply, and its resulting ripple is whatever the solution gives.
- ch 6 [low] Section 2, last sentence: "This design needs N and the four specs ωp, ωs, δp, δs" suggests all four can be fixed at once with N. For a given N, Parks–McClellan takes N, ωp, ωs and the weight ratio δp/δs; the absolute ripples δp and δs then come out of the solution. Specifying δp and δs independently with a fixed N usually has no exact solution.
- ch 6 [low] Section 3, cost J: The weight appears as W²(ω) here but as W(ω) in Section 1. A student may read this as a contradiction.
- ch 7 [high] Section 3 (Design and use), last line of the bullet/paragraph: The roles of the window and of N are swapped. It says 'Window choice sets the transition width; N sets the achievable ripple.' In window design the window type (Hamming, Blackman, Kaiser β) fixes the peak ripple/sidelobe level, and the filter length N fixes the transition width (Δω ≈ c/N). The sentence also contradicts the correct statement two sentences earlier ('a wider transition for lower ripple').
- ch 7 [low] Figure (Ideal magnitudes): The Hilbert series is drawn as 1 at ω=0, but the text states that at ω=0 the ideal Hilbert response is zero (sgn(0)=0), so DC is blocked. A student sees a flat line starting at 1 while reading that the value at ω=0 is 0.
