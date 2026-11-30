# m-numerical-u2: free-model run

- Book: `books/common/m-numerical/m-numerical-u2.html`
- Status: ok
- Model calls so far: 38 (152,181 tokens in, 391,440 out), 9.3 minutes

## Checker

```
m-numerical-u2.html: 9 chapters, 14815 words, 10 figures, 159 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [high] Section 3 (cost counting): The operation count is wrong. Forward elimination needs about n³/3 multiplications and about n²/2 divisions, so multiplications plus divisions together come to about n³/3, not 2n³/3. The figure 2n³/3 is the total of all arithmetic operations (multiplications/divisions plus additions/subtractions), which is a different quantity from the one the sentence claims to be counting.
- ch 1 [low] Section 1 (step list): The four-step procedure in Section 1 describes plain elimination: it never mentions the row swap, yet the chapter is about elimination with partial pivoting, so a student following the numbered steps alone would not pivot and could divide by zero.
- ch 2 [high] Section 3, cost paragraph and formula W ≈ n³: The cost statements contradict one another. The text says Gauss-Jordan costs about n³/2 multiplications and divisions, but then gives W ≈ n³ and says that for n = 100, W is about 1 million. For one system, n³/2 at n = 100 is about 0.5 million, not 1 million. If W is meant for forming A⁻¹ by sweeping [A | I], the count is about 3n³/2 (about 1.5 million for n = 100), not n³. The formula is therefore wrong or at least not the stated Gauss-Jordan cost.
- ch 2 [high] Section 3, cost paragraph: The sentence 'For large n that is roughly twice Gauss elimination' is wrong. Gauss elimination costs about n³/3 and Gauss-Jordan about n³/2, so Gauss-Jordan is about 1.5 times as expensive, not twice. Quiz Q6 gives the correct factor 1.5, so the chapter contradicts itself.
- ch 2 [low] Exam traps, third bullet: The statement 'The pivot must be 1 before you subtract multiples of that row from the others' is too strong. Mathematically you can clear column k using the unnormalised pivot with row_r ← row_r − (a_rk/a_kk) row_k, then scale the pivot row to make the pivot 1. Normalising first is the standard procedure in this chapter, but it is not a mathematical requirement.
- ch 2 [low] Section 3, 50-bus power network example: The example says the matrix is fixed and one inverse serves all 24 hourly solves. In AC power-flow calculations the Jacobian changes with the operating point, so this is not true for a power-flow code. It is true only for a linearised (DC) power flow or a fixed linear network model.
- ch 3 [high] Exam traps, second bullet (zero pivot): The bullet says 'A nonzero pivot needs a row interchange'. That is backwards: a nonzero pivot is exactly the case where no interchange is needed. As written, a student learns the opposite of the rule, and the sentence also contradicts Section 2, which correctly says a zero pivot stops the method.
- ch 3 [high] Section 3 (Crout), sentence beginning 'Crout runs column by column': The described order is wrong and also contradicts the formulas printed just above it. In Crout, after the pivot lᵢᵢ you compute the rest of column i of L (the entries below the pivot) and then row i of U (the entries to the right of the diagonal). There are no 'entries above it in U' to compute — those were finished in earlier steps. Also, the two Crout formulas as printed are row-indexed (lᵢⱼ with j ≥ i gives row i of L, then uᵢⱼ with j > i gives row i of U), so they are a row-wise sweep, not the column-wise sweep the table claims.
- ch 3 [low] Section 1 bullets, Section 4 inverse cost, Quiz Q2 answer: The counts are labelled 'multiplications' but they are total arithmetic operations. Standard counts are about n³/3 multiplications (plus n³/3 additions) for the factorisation, i.e. about 2n³/3 operations, and about n²/2 multiplications per triangular solve, i.e. about n² operations. As printed the figures are twice the true multiplication count, and Q2 tests that doubled figure.
- ch 4 [high] Section 3 (Cost and when it is safe): The operation count for the forward sweep is wrong. The sweep does two divisions per row (one for c′ᵢ, one for d′ᵢ), plus one multiply and one subtract for den and one multiply and one subtract for d′ᵢ — that is about 2n divisions, 2n multiplications and 2n subtractions. The text says 'n divisions and about 3n multiplies and subtracts', and then says back substitution adds n−1 of each, which gives about 9n, not the 8n stated.
- ch 4 [high] Quiz Q5: The 2×2 matrix with b₁ = 1, c₁ = 1, a₂ = 1, b₂ = 1 has determinant 1×1 − 1×1 = 0, so it is singular: the two equations are the same equation in disguise. The sweep breaks because of this singularity, and the stated fix 'pivoting or reordering the equations' cannot work — no row interchange gives a solution or a nonzero pivot den. A student learns the wrong lesson (that pivoting cures any zero pivot).
- ch 4 [low] Quiz Q4: Q4 says 'Same data', but Q3 gave only a, b and c, never d. The quoted values c′₂ = 0.2222, d′₂ = 0.4444 and d′₃ = 0.5625 come from a right-hand side the student has not been shown, so they cannot be checked.
- ch 4 [low] Section 3, last sentence: 'Functions that band solvers handle are left to Chapter 2.5' is garbled — 'functions' is not what a band solver handles.
- ch 4 [low] Section 1: Section 1 says 'The augmented matrix below is the worked example', but the matrix figure is printed only after Section 3, three sections later, so the reader looks for a figure that is not there.
- ch 5 [high] Quiz Q3, answer: The answer is cut off: it ends 'normally ρ(BGS) J).' The comparison symbol and the rest of the sentence are missing, so the answer is unreadable and, as printed, wrong.
- ch 5 [low] Section 3, convergence paragraph: 'e(k) = Bke(0)' shows the power of B without a superscript; a student can read 'Bk' as a matrix called Bk.
- ch 5 [low] Section 3, spectral radius line: 'ρ(B) = maxi|λi(B)|' loses the subscripts, so 'maxi' and 'λi' do not read as max over i and the i-th eigenvalue.
- ch 5 [low] Quiz Q7, answer: Comparing a sparsity-aware Jacobi sweep (2500 multiplications) with dense elimination (n³/3) overstates the gap: elimination on a banded or sparse matrix is also cheaper than n³/3, roughly O(n·b²) for bandwidth b, though fill-in still makes it grow faster than one sweep.
- ch 6 [high] Section 2, final line: The line 'Test ρ(Bω) < 1; diagonal dominance or SPD are sufficient checks' tells the student that strict diagonal dominance is enough to guarantee SOR convergence. That is false for ω > 1, and it directly contradicts Quiz Q4, which correctly says diagonal dominance does not guarantee convergence at ω = 1.5. Diagonal dominance is a sufficient condition only for Jacobi, Gauss-Seidel (ω = 1) and SOR with 0 < ω ≤ 1.
- ch 6 [low] Section 2, optimal ω formula: The term is written 'ρJ2', which a student reads as ρJ × 2 or as ρJ₂. It must be ρJ squared. The formula is also only meaningful when ρJ < 1, and that condition is not stated.
- ch 6 [low] Section 1, sentence on ω ranges: 'Values outside (0, 2) normally fail' is too weak for the symmetric positive definite case, where convergence holds exactly for 0 < ω < 2 and the method diverges outside that interval. 'Normally' suggests there may be exceptions when there are none in that case.
- ch 7 [low] Section 3 and Exam traps bullet 1: The counterexample cI is stated without requiring c ≠ 0. At c = 0 the matrix is singular, so κ(cI) = ∞, not 1.
- ch 7 [low] Section 2 formula note: The reference to Chapters 2.8 and 2.9 is plain text; chapter references should be links so students can jump to them.
- ch 8 [high] Worked example 1, step 4 (Rayleigh check): The Rayleigh quotient is computed from a wrong value of x³ᵀAx³. With x³ = (1, 0.928571)ᵀ, Ax³ = (2.928571, 2.857143)ᵀ, so x³ᵀAx³ = 2.928571 + 0.928571×2.857143 = 5.581633, not 5.214286. The quotient is 5.581633/1.862245 ≈ 2.997, not 2.8. The printed pair (5.214286, quotient 2.8) is self-consistent but does not come from x³, so the student sees a 'check' that wrongly matches m₃.
- ch 8 [low] Figure caption: 'The gap shrinks by about one third each step' does not match the plotted numbers: the gaps to 3 are 1, 0.5 and 0.2, so the first shrink is a half and the second is 0.4. The factor only tends to |λ₂/λ₁| = 1/3 in the limit.
- ch 8 [low] Quiz Q3: The answer x¹ = (1,1)ᵀ is identical to x⁰, which looks like a mistake to a student. It happens because (1,1)ᵀ is already the exact eigenvector for λ = 5.
- ch 9 [low] Lead: The sentence 'Givens rotations and Householder reflectors make the first reduction cheap' is misleading. The reduction to Hessenberg or tridiagonal form itself costs O(n³); what it buys is cheapness of the later QR iterations, and the sentence never says that.
- ch 9 [low] Section 2: The reflector vector v = x + sign(x₁)||x||₂e₁ is undefined in practice when x₁ = 0, because sign(0) = 0 gives v = x and then Hx = −x, which is not a multiple of e₁. A student who tests a column with a zero first entry gets a wrong result and no warning.
- ch 9 [low] Section 3 (last line): 'Some syllabi spell Givens as Given's' is not a real spelling variant. The name is Wallace Givens; 'Given's' is simply a misspelling, and the sentence teaches students a wrong form.
- ch 9 [low] Quiz Q5: The answer says further steps 'reveal eigenvalue 2', but after the single step the diagonal already reads 5 and 2; the only thing left is the subdiagonal entry 1, which must be driven to zero so the 2×2 splits into two 1×1 blocks. As written the student may think 2 is still hidden.
