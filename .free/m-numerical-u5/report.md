# m-numerical-u5: free-model run

- Book: `books/common/m-numerical/m-numerical-u5.html`
- Status: ok
- Model calls so far: 21 (78,303 tokens in, 184,490 out), 6.0 minutes

## Checker

```
m-numerical-u5.html: 7 chapters, 11607 words, 8 figures, 133 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [low] Lead: The lead says 'With p terms the step is accurate to order hᵖ'. For a single step the error is O(hᵖ⁺¹), as Section 1 itself states (R = O(hᵖ⁺¹)); O(hᵖ) is the global error over a fixed interval. A student reading the lead and then Section 1 meets two different orders for the same step.
- ch 1 [low] Worked example 1: The question asks for four decimal places, but the answer is given as 1.11034, which is five decimal places (four would be 1.1103). The quoted error 1.7 × 10⁻⁷ also cannot be checked from the printed values: 1.110342 − 1.11034 looks like 2 × 10⁻⁶.
- ch 1 [low] Section 3: 'Order p costs p derivatives of f' overcounts by one: the series needs y′, y″, …, y⁽ᵖ⁾, and y′ = f, so order p needs p − 1 extra differentiations of f beyond f itself. As written it suggests Euler (p = 1) already needs one differentiation of f.
- ch 2 [low] Figure: The figure shows the numbers y₁ = 1 + x + x²/2 and y₂ = 1 + x + x² + x³/6 but never says which initial value problem or starting point they belong to. A reader cannot check the numbers, and they only match Worked example 1 by coincidence of reading order.
- ch 2 [low] Section 2: "It also gives a formula for the error" promises something the chapter never states. A student will hunt for a formula that is not there.
- ch 2 [low] Section 2 (Lipschitz definition): In |f(x,u)−f(x,v)| ≤ L|u−v| the symbols u and v are not defined, and "for all points in the rectangle" can be misread as all pairs of points (x,y) in the rectangle, which is a much stronger condition than the textbook one.
- ch 3 [high] Section 3, stability paragraph: The text says modified Euler has a larger stability region 'so a somewhat larger step is allowed'. For the decay test problem y′ = −λy just discussed, Heun/modified Euler has the same real-axis stability interval as Euler, hλ ≤ 2. So a student will wrongly believe a bigger step is safe for a stiff real problem.
- ch 3 [low] Section 2, last paragraph of the section: 'A second-order method is covered in 5.4' contradicts Section 3, which says 5.4 covers fourth-order Runge-Kutta. The sentence also points to nothing specific.
- ch 3 [low] Exam traps, first bullet: 'Using the old y gives back Euler' is not exact. Putting yₙ in the right-hand slope gives yₙ₊₁ = yₙ + (h/2)[f(xₙ,yₙ) + f(xₙ₊₁,yₙ)], which is a different scheme and not second order; for the example it gives 1.105, not Euler's 1.1.
- ch 3 [low] Section 2, naming paragraph: Some Indian textbooks use the name 'modified Euler method' for the iterative (repeated-corrector) Euler-Cauchy scheme, not for Heun's method. The chapter does not warn about this, so a student may think the textbook definition is wrong.
- ch 4 [high] Section 3, cost and comparison paragraph: The Euler side of the comparison uses the wrong order. Euler's global error is O(h), so four Euler steps of size h/4 over an interval of length h give error of order (h/4)·h = h²/4, not '(h/4)² scale per unit of x' — that would be second order and contradicts the table two lines earlier, which correctly lists Euler as O(h). The quoted number 6 × 10⁻³ also does not follow from any consistent reading: h²/4 = 2.5 × 10⁻³ for h = 0.1, and the RK4 side compares an error over one step with a per-unit-x error.
- ch 4 [low] Section 2, third paragraph, and Q2 answer: 'so terms in y″, y‴, y⁗ cancel out' and 'the weights 1, 2, 2, 1 over 6 cancel the h³ and h⁴ terms' suggest the method removes derivative terms. RK4 does not cancel them; its Taylor expansion reproduces them without ever being told them, and the local error only starts at h⁵. A student can misread the sentence as saying those derivatives disappear from the answer.
- ch 5 [high] Lead, against the Figure and Worked example step 5: The lead says the predictor-corrector cycle gives fourth-order accuracy 'with two slope evaluations per step'. The worked example and the figure spend only one: f₄ is evaluated once at the predicted point, used in AM4, and is not re-evaluated at the corrected y₄ before the next step (the figure even says 'only f₄ is new at this step'). A student cannot tell whether the cost of a step is one new slope or two, and memorising 'two' conflicts with the only step shown in the book.
- ch 5 [low] Section 2 and Quiz Q4: 'The difference between corrector and predictor estimates the error' reads as if the difference equals the error. The difference is only proportional to the corrector's local truncation error: for AB4-AM4 the corrected value's error is about 1/14 of y_corrected − y_predicted (the factor is 1/29 for Milne-Simpson). In the example the difference is 9.84 × 10⁻⁶ while the actual error of the corrected value is about 2.9 × 10⁻⁶.
- ch 6 [high] Exam traps, second trap: The trap claims that defining the boundary error as β−y(b;s) instead of y(b;s)−β 'changes the secant update'. It does not. If every φ in the secant formula is multiplied by −1, the update s₂ = s₁ − φ(s₁)(s₁−s₀)/(φ(s₁)−φ(s₀)) is unchanged, because the minus sign cancels between numerator and denominator. Only the sign of the reported error changes, not the new slope.
- ch 6 [low] Section 2: The sentence 'y(b;s)=A+Bs' uses the symbols A and B without saying what they are.
- ch 7 [low] Figure title/aria, Worked example 1 step 2, Section 2 formula: The symbol a is used for two different things. In the lead, Section 1 and Quiz Q6, a is the left end of the interval [a,b] (for example a=0 in the worked example). In step 2 and the figure, a is set to 2+h²=2.0625, so a student reading 'h = 0.25, a = 2.0625' next to a problem on [0,1] can confuse the grid endpoint with the diagonal size.
- ch 7 [low] Figure caption: The caption says the known end values 0 and 1 'move to the right side', but the three displayed rows still show the boundary columns (the 1 in column x=0 of row i=1 and the 1 in column x=1 of row i=3), and there is no right-hand-side column at all. The picture therefore does not match its own caption.
- ch 7 [low] Lead and Beyond: The list of applications (steady heat flow in a rod, beam deflection, steady cable shapes) appears twice, almost word for word, in the lead and in the closing Beyond paragraph.
