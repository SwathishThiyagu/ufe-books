# m-numerical-u3: free-model run

- Book: `books/common/m-numerical/m-numerical-u3.html`
- Status: ok
- Model calls so far: 30 (124,067 tokens in, 292,910 out), 7.4 minutes

## Checker

```
m-numerical-u3.html: 9 chapters, 15000 words, 10 figures, 180 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [high] Quiz Q6: The point count is wrong. Five data points give only one entry in the Δ⁴ column, so a student cannot see that the fourth difference is constant, nor read a fifth difference at all. A student following the answer would write 5 and lose marks.
- ch 1 [high] Quiz Q7, second part: The central difference is evaluated at the wrong centre. The midpoint of xᵢ and xᵢ₊₁ is xᵢ + h/2, so the two values a half step either side of it are xᵢ and xᵢ₊₁. The answer writes f(xᵢ + h/2) − f(xᵢ − h/2), which is centred on xᵢ and is not equal to yᵢ₊₁ − yᵢ.
- ch 1 [low] Section 2, degree test: The rule omits that the constant nth difference must be nonzero. If Δⁿyᵢ = 0 the data fit a polynomial of degree at most n − 1, yet the stated implication would call it degree n.
- ch 1 [low] Section 2, last paragraph: The sentence defining a diagonal difference table does not match the figure described just above it, where every column is vertical. A student may think the shown table is a diagonal table.
- ch 1 [low] Section 1 and Quiz Q2, symbol μyᵢ₊₁/₂: The subscript prints as 'i+1/2', which can be read as (i+1) divided by 2 instead of i plus one half.
- ch 2 [low] Exam traps, bullet 1: The bullet says 'For backward interpolation, x₀ must be the last point xₙ, not the first.' This clashes with the chapter's own notation: x₀ is defined as the first point, and the backward formula uses no x₀ — its base is xₙ with p = (x − xₙ)/h. A student can read this as 'rename x₀ to xₙ' and then be unsure which symbol to use in p.
- ch 2 [low] Section 2, note on signs: The note says the factors p(p+1), p(p+1)(p+2), … are used 'because p is usually negative when x is left of xₙ'. The factors come from expanding about xₙ; their form does not depend on the sign of p. As written, a student may think the formula changes to p(p−1)… when p is positive (extrapolating to the right of xₙ).
- ch 3 [high] Section 2 (Stirling's formula): The fourth term is written as p⁴/4! δ⁴y₀. The standard Stirling coefficient for δ⁴y₀ is p²(p²−1)/4!, not p⁴/4!. With the printed term the formula is wrong for quartic and higher data (for y = x⁴ at x = 2.5 it gives 39.3125 instead of the true 39.0625), although the cubic worked example hides the error because δ⁴y = 0 there.
- ch 3 [low] Quiz Q4: With x₀ = 1 the Stirling cubic term needs the average of δ³y at x = 0.5 and x = 1.5. The printed table shows δ³y only at 1.5 and 2.5, so δ³y at 0.5 (which needs y at x = −1) cannot be read off the table; the answer simply states the average is (6+6)/2 = 6 without saying where the left value comes from.
- ch 3 [low] Section 1, last sentence of the Gauss paragraph: "Both are exact for polynomials up to the number of terms used" is too vague for a student to apply; it does not say what the count is counted in.
- ch 4 [high] Section 2, the paragraph on when a divided difference is zero: The rule is stated in a form that cannot be seen in the table it points to. With n+1 points, the data always lie on a polynomial of degree at most n, so saying 'the (n+1)-th divided difference is zero' is vacuous, and the instruction 'in the table, that is the entry just after the highest needed coefficient' is wrong: an (n+1)-point table stops at order n, so there is no such entry. It also contradicts the figure, where the zero sits on the order-3 coefficient itself (the last one used in the formula, giving P(x) = x² + 1), not on an entry after it. A student will look for a missing column and will not learn how to read the degree off the table.
- ch 5 [high] Exam traps, second bullet: The claim that reversing all signs in the denominators 'changes the basis by a sign' is wrong in general. Each flipped factor contributes one minus sign, and there are n factors, so reversing every denominator multiplies Li by (−1)^n. With three nodes (n=2) the sign cancels and the basis comes out identical, which will confuse a student who tests the rule on the chapter's own example.
- ch 5 [low] Section 3, cost paragraph: The count is understated. With n+1 nodes each basis has n factors, and each factor carries one division, so the divisions alone are n(n+1). Adding the n−1 multiplications per basis brings the total to about 2n(n+1) operations, not n(n+1).
- ch 6 [high] Section 2, paragraph 2 (and repeated in exam trap 2): The requirement is stated backwards: 'Inverse interpolation needs one y-value per x in the searched range, so duplicate y-values are fatal.' One y per x is the ordinary function condition and is always true for tabulated data. The condition that makes the inverse work is one x per y. As written, the sentence contradicts the correct statement two sentences earlier ('each y in the searched range comes from one x') and gives the wrong reason why duplicate y-values break the method.
- ch 6 [high] Exam trap 2: Same swapped quantifier: 'A unique inverse needs one y per x in the range.' This repeats the error in Section 2 and would teach a student the wrong criterion for a unique inverse.
- ch 6 [low] Section 1, last sentence: 'The x-values must be distinct and the y-values must be distinct. Without that, two x-values can share one y and no unique inverse exists.' The justification covers only the y-values; the x-distinctness condition comes from the table being a function, not from invertibility, so the sentence reads as if both conditions have the same reason.
- ch 7 [low] Section 1, 'Why bother?' paragraph: The claim 'changing one yᵢ disturbs only the pieces next to it' is true exactly for the linear spline, but not for quadratic or cubic interpolating splines. Their Mᵢ (or cᵢ, dᵢ) come from one coupled tridiagonal system, so changing a single yᵢ changes every piece a little; the change just dies away fast as you move away from knot i. A student can carry away the wrong idea that a cubic spline is strictly local.
- ch 7 [low] Exam traps, fourth bullet: 'Using xᵢ − xᵢ₊₁ flips the sign of every chord slope and of every Mᵢ' is half wrong. The chord slope (yᵢ₊₁ − yᵢ)/hᵢ does flip sign. But in the knot equation hᵢ₋₁Mᵢ₋₁ + 2(hᵢ₋₁ + hᵢ)Mᵢ + hᵢMᵢ₊₁ = 6[…], a negative h changes the sign of both sides, so the solution Mᵢ is the same (in the worked example you still get M₁ = −3). What actually breaks is the formula for S(x), which then no longer gives S(xᵢ) = yᵢ.
- ch 8 [low] Section 2, general degree-m formula and polynomial definition: The exponent notation has lost its sub/superscripts: 'f(x)=a₀+a₁x+⋯+amxm' and 'Σj=0m aj Σ xij+k = Σ yixik' read as 'a m x m' and 'x i j plus k'. On a phone a student can easily misread the general normal equation, which is the one thing in this section worth memorising.
- ch 8 [low] Section 2 (end) and Exam traps (last but one): 'see Chebyshev approximation' and 'see Lagrange interpolation' are plain text, so a student reading on a phone cannot jump to those chapters even though the book gives links for exactly this.
- ch 9 [low] Section 3, economisation paragraph: The definition is muddled: 'Economisation replaces high Chebyshev terms by lower-degree combinations' is not what the method does, and it clashes with the very next sentence, which correctly says the high terms are dropped. The worked example also drops T₃/4; it never replaces anything by a lower-degree combination. A student will not know which operation to perform.
- ch 9 [low] Exam traps, item 4: The last clause 'after scaling it changes' is wrong as written. After mapping [a,b] to [−1,1] by x=(2t−a−b)/(b−a), the dropped term is aⱼTⱼ(x(t)) and |Tⱼ|≤1 still holds for every t in [a,b], so the bound |aⱼ| is unchanged on [a,b]. What actually changes under scaling is the coefficient values, not the bound.
