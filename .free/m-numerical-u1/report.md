# m-numerical-u1: free-model run

- Book: `books/common/m-numerical/m-numerical-u1.html`
- Status: ok
- Model calls so far: 35 (131,638 tokens in, 270,307 out), 6.9 minutes

## Checker

```
m-numerical-u1.html: 9 chapters, 14126 words, 10 figures, 164 KB
OK
```

## For the reviewer

- chapter 3: the figure cannot be drawn: tree is too wide (8 leaves); use fewer leaves or shorter labels
- chapter 2: the figure cannot be drawn: tree is too wide (5 leaves); use fewer leaves or shorter labels
- chapter 2: the figure could not be drawn; a plain box diagram stands in for it
- chapter 3: the figure could not be drawn; a plain box diagram stands in for it

## Reviewer notes (after any revision)

- ch 1 [low] Section 3, rounding rule: The rule 'if the first discarded bit is 1, add one to the last kept bit' is round-half-up. The text then says the stored value 'moves to the nearest representable number', which is false exactly on a tie (first discarded bit 1, all later bits 0), where the value is halfway between two representable numbers. Real hardware (IEEE 754 default) breaks ties to even.
- ch 1 [low] Figure 'Exact value to stored value': The figure runs 'binary form → keep p bits → stored x* = 0.6667', which suggests the p-bit binary stored value of 2/3 equals the decimal 0.6667. Cutting a binary mantissa never gives a terminating decimal like 0.6667; the double-precision value is 0.66666666666666663…. A student can read the figure as saying binary storage produces 0.6667.
- ch 1 [low] Worked example 1, step 1: 'Write the exact value to ten digits: x = 0.6666666667' — 0.6666666667 is not exact, it is 2/3 rounded at the tenth decimal place, so the label 'exact' contradicts the number shown.
- ch 1 [low] Quiz Q4: The answer says twice as many steps means 'roughly twice the accumulated round-off', but Q5 correctly says rounding errors in a long sum grow like the square root of their count. The two answers contradict each other.
- ch 2 [low] Section 1, significant digits paragraph: 'A relative error near 10^(−k) means about k reliable decimal digits' mixes two conventions, and the quiz (Q5) says 'significant digits' for the same rule, so a student may think 10⁻⁶ gives six places after the decimal point.
- ch 2 [low] Figure, 'Relative' node: The note 'Δx/|x|' shows the denominator as the computed value, while the chapter defines relative error as |e|/|x*| with the true value in the denominator. The figure contradicts the definition it is summarising.
- ch 2 [low] Beyond: 'Automatic differentiation computes derivatives exactly' overstates it; the derivatives are exact with respect to the code's arithmetic, i.e. accurate to machine precision, not mathematically exact.
- ch 3 [high] Section 1 (third paragraph) and Section 2 (second paragraph): The exponential is printed as "ex" instead of e^x. As written, "ex = 3x" reads as e times x = 3x, which is a linear equation, not a transcendental one; similarly "sin x, cos x, ex and log x" reads as e·x. A student can take the wrong meaning.
- ch 3 [low] Section 2, step list: "Choose two x values a and b where f is continuous" suggests continuity only at the two points, but the intermediate value theorem and the bracket rule need continuity on the whole closed interval [a, b].
- ch 3 [low] Section 3, bisection/false position paragraph: "The interval length goes to zero, so the root is squeezed" is too strong for false position. In false position one endpoint often stays fixed while the other creeps towards the root, so the bracket can shrink extremely slowly and look stalled.
- ch 3 [low] Section 1 formula line and Section 3, fixed point sentence: Formatting is inconsistent: the formula uses a<sub>0</sub>, a<sub>1</sub> but the 'where' line writes a0, ..., an; the iteration is written "xn+1 = g(xn)" with no subscripts, and the base is written "log10 x" with no subscript.
- ch 3 [low] Worked example, step 7: "cos 1" is taken as 0.5403, which is correct only in radians. The chapter never states the angle unit, and a student using degrees gets cos 1 ≈ 0.99985 and the wrong sign.
- ch 4 [high] Exam traps, item 3: The sentence reads "A valid start needs f(a)f(b)0 and bisection cannot start." The inequality is broken, so the trap states a condition that no student can read correctly and loses the point that the sign change must be missing (positive product).
- ch 4 [low] Worked example 1, steps 2-5: The outer step labels are repeated inside the text ("step 2: Step 1: c=..."), so each line carries two different step numbers and the reader cannot tell which numbering the table uses.
- ch 5 [high] Worked example 1, step 4: The printed cube does not match the stated value. 1.462687³ = 3.129348, not 3.129331, and the line as printed gives 3.129331 − 1.462687 − 2 = −0.333356, not the −0.333339 shown. A student rechecking the arithmetic finds two different answers on the same line.
- ch 5 [low] Section 2 (algorithm), with Exam trap 5 and Q6: The algorithm stops when f(c) = 0 or |f(c)| is below tolerance, which contradicts the later warning that a small |f(c)| alone is not a safe stopping test on a flat curve.
- ch 5 [low] Section 1, last sentence: "bisection as the special case of equal function values" sits right after the rule that f(a) and f(b) have opposite signs, so a reader can read it as f(a) = f(b), which no bracket can have.
- ch 6 [high] Section 2, convergence test paragraph: The sentence reads "If |g′(x*)|1, errors grow and the iteration diverges." The comparison sign is missing, so the key divergence condition is garbled and a student cannot read it as a mathematical statement.
- ch 6 [low] Worked example 1, step 3: Step 3 tests the convergence factor at the starting value 1.5, while the stated criterion is |g′(x*)| < 1 at the root. A student may copy the habit of testing at x₀, which the exam traps then contradict.
- ch 7 [high] Section 3 (Convergence, cost and stopping): The sentence "Stop using both a step test and a residual test: ..." reads as an instruction to abandon both tests, the opposite of what is meant. A student can misunderstand it.
- ch 7 [low] Section 3 (Convergence, cost and stopping): The same symbol ε is used both for the step in x and for the residual f(x). These have different units, so a single number cannot be correct for both.
- ch 7 [low] Section 1 (Newton-Raphson: follow the tangent): "If f′(xₙ)=0, the tangent is horizontal. It never cuts the x-axis" is not quite right: when f(xₙ)=0 as well, the horizontal tangent is the x-axis itself, so the point is already a root (a multiple root).
- ch 7 [low] Worked example 1, answer line: "Newton's estimate is closer to the root after one step" is true but cannot be checked from the chapter, which never gives the root.
- ch 8 [high] Quiz Q7, answer: The explanation for why a small ‖Δ‖ misleads is technically wrong. A nearly singular Jacobian usually makes the correction large, not small, and 'stiff' is an ODE term, not a term for an ill-conditioned linear system. The real danger is a badly scaled or ill-conditioned J, where the bound ‖F‖ ≤ ‖J‖‖Δ‖ is weak: a tiny step can sit next to a large residual.
- ch 8 [low] Section 2, note under the formula J(xₖ)Δ = −F(xₖ): 'All three are evaluated at the old point' is false for Δ. F and J are evaluated at xₖ; Δ is the unknown being solved for, not evaluated.
- ch 8 [low] Exam trap 1: The wording 'reuse the old Jacobian row for the next' is unclear; rows of the Jacobian are not updated one variable at a time, and students may read it as a row-by-row update procedure.
- ch 9 [low] Section 2 (Graeffe's root-squaring), magnitude formula: The formula |αᵢ| ≈ |bᵢ/bᵢ₋₁|^(1/2^m) is only meaningful if the roots are listed in order of decreasing magnitude, because index i must match the i-th coefficient ratio. The chapter never states this ordering, so a student cannot tell which root the formula gives.
- ch 9 [low] Section 2, 'current coefficients b₀xⁿ+…+bₙ, b₀=1': Setting b₀=1 holds only when P is monic (a₀=1). For a general P with leading coefficient a₀, the squared polynomial has leading coefficient b₀=a₀², so a student using P(x)=2x³… would get b₀=4, not 1.
- ch 9 [low] Section 1 vs Section 2, coefficient notation: Section 1 writes P(x)=aₙxⁿ+…+a₀, so a₀ is the constant term. Section 2 writes P(x)=a₀xⁿ+…+aₙ, so a₀ is now the leading coefficient. The same symbol changes meaning between sections and can confuse a reader on a phone.
