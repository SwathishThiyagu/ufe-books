# ce-struct-u7: free-model run

- Book: `books/civil/ce-struct/ce-struct-u7.html`
- Status: ok
- Model calls so far: 24 (96,812 tokens in, 204,082 out), 4.4 minutes

## Checker

```
ce-struct-u7.html: 8 chapters, 14353 words, 9 figures, 159 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [low] Section 2: An unbalanced machine is given as the example of a periodic load that 'need not be harmonic'. In the standard treatment a rotating unbalanced mass produces a sinusoidal force m e ω² sin(ωt), so it is the classic harmonic case. A student may learn the example with the wrong category.
- ch 1 [low] Section 1: 'Static analysis uses only p' is too strong. Static analysis also needs the stiffness k (to get deflections); the intended contrast is about load description, not about all inputs.
- ch 1 [low] Figure: Harmonic and periodic are drawn as separate sibling branches, although harmonic is a special case of periodic. The text and the exam trap say this, but the tree contradicts it.
- ch 2 [low] Section 1, the 'where' list under p(t) − k u − c u̇ − m ü = 0: The chapter defines the inertia force as −mü two paragraphs earlier, but the term list says 'm ü is the inertia force in N'. A student may carry +mü as the inertia force into the free body diagram and get the sign wrong.
- ch 2 [low] Quiz Q6: The question says the sign of the inertia force changes when it is moved across the equals sign. The physical inertia force does not change; only the term in the written equation changes sign when transposed. Phrased this way it can confuse a student about what the force actually does.
- ch 3 [high] Section 2, sentence just after ζ = c/(2√(km)) definition: The sentence reads 'ζ=0 is no damping, 01 is overdamped.' The text '01' is garbled and the case ζ=1 is never defined here, so a student cannot tell what critical damping means even though the table and later formulas use it.
- ch 3 [high] Section 3, reading the response (last lines): The claim 'Zero crossings need not be evenly spaced when v₀≠0' is wrong. For any underdamped system u(t)=e^(−ζω_n t)(C cos ω_d t + D sin ω_d t), and the exponential factor is never zero, so the zeros are those of a pure sinusoid: exactly π/ω_d apart, whatever u₀ and v₀ are. Peaks are the quantities that shift slightly, not zero crossings.
- ch 3 [low] Exam traps, first trap: The second sentence says 'The decay uses ω_d=ω_n√(1−ζ²)'. The decay envelope is e^(−ζω_n t) and is set by ζ and ω_n; it is the oscillation that uses ω_d. As written it reverses the point of the trap.
- ch 3 [low] Section 3, last sentence (and quiz Q6 answer for ζ=1.5): 'When ζ≥1 the system returns without crossing zero' is only true for release from rest, or for mild negative v₀. If u₀>0 and v₀ is large enough negative, a critically damped or overdamped system crosses zero once before returning. Stated without a condition it contradicts the general formulas given earlier in the section.
- ch 4 [low] Section 2, paragraph on converting units: The sentence "The method does not stop the machine and averages many cycles" is garbled and can be misread as a claim that the shaker is not running. The intended point is that a forced-vibration test avoids stopping the structure and averages many cycles.
- ch 4 [low] Section 3, viscous damping bullet: "Use a step-response fit or the time to first zero instead" is not usable advice for critical and overdamped systems. Released from rest, those responses never cross zero, so a first-zero time does not exist and no ζ can be read from it.
- ch 4 [low] Quiz Q3: Q3 uses 30 mm and 12 mm, and the ratio 30/12 is again 2.5, so δ and ζ are exactly the numbers already worked out in Worked example 1 (20 mm and 8 mm). A student can copy the example answer without doing any new work.
- ch 5 [high] Section 2, sentence 'Isolation means TR√2, about 1.414': The sentence is garbled: a relation between TR and √2 is missing, so it reads as 'TR times √2', which is false and contradicts the next sentence. A student would not know that isolation requires TR below 1 and that this needs r above √2.
- ch 6 [low] Lead: "it is the starting point of every time-step program that computes an earthquake response" overstates the case; many response-history programs are built on Newmark-type step-by-step recurrence, not on evaluating Duhamel's integral directly, as the Beyond paragraph itself says.
- ch 6 [low] Section 3: "Direct integration by constant or linear acceleration assumes the load varies linearly over each step" names the wrong assumed quantity. The constant/linear acceleration assumption applies to the acceleration response; the load inside the step is usually interpolated linearly as well, but that is a separate, secondary assumption. A student may think the method is defined by the load variation.
- ch 6 [low] Quiz Q4: The answer gives f0 = −204 N as the term of the sum, but in the trapezoidal rule shown in Section 3 the first integrand enters halved, as f0/2 = −102 N. As worded, a student cannot tell whether the halving is already included.
- ch 7 [low] Section 3 vs Worked example step 3: The symbol s is defined twice with different meanings. Section 3 uses s = ω² (units rad²/s²), while step 3 redefines s = 1000ω² (units kg·rad²/s²). A student who carries the Section 3 formula forward with s = 1000ω² will get the wrong roots.
- ch 7 [low] Section 2, sentence starting 'The sign is physical': The sentence mixes force with motion: a displacement at m₁ does not 'push m₂ in the negative direction'; it produces a force at coordinate 2 in the negative direction, which is what K₂₁ = −k₂ records.
- ch 7 [low] Worked example, steps 6 and 7: The squared frequencies are quoted without units: 'For ω₁² = 763.9' and 'For ω₂² = 5236.1'. The readers are told that numbers carry units, so the missing rad²/s² is a slip.
- ch 8 [high] lead: The lead says natural frequencies and mode shapes are the eigenvalues and eigenvectors. For Kφ=ω²Mφ the eigenvalues are λ=ω², not the natural frequencies ω; only the mode shapes are eigenvectors. This contradicts the later definition and the exam trap.
- ch 8 [low] worked example 1, step 4: The step writes 1.618×0.618 = 1, but those rounded numbers give 0.999924. The exact golden-ratio values are φ=(1+√5)/2 and 1/φ, whose product is 1.
- ch 8 [low] exam traps, last bullet: It says the dot-product check can fail when M is non-diagonal. The real condition is that M is not the identity; even a diagonal M≠I makes φiTφj different from φiTMφj.
