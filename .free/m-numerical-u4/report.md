# m-numerical-u4: free-model run

- Book: `books/common/m-numerical/m-numerical-u4.html`
- Status: ok
- Model calls so far: 24 (100,056 tokens in, 238,847 out), 7.1 minutes

## Checker

```
m-numerical-u4.html: 7 chapters, 11826 words, 8 figures, 145 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [high] Section 2, error paragraph: It says that for three equally spaced nodes the first-derivative error is O(h²) near the centre but only O(h) at an end node. With three nodes the error is O(h²) everywhere in the interval, at the end nodes as well: the three-point endpoint formula has error −(h²/3)f‴(ξ), and the central formula has −(h²/6)f‴(ξ). Only the constant is larger at the end; the order does not drop to O(h). A student would write the wrong order in an exam.
- ch 1 [high] Section 3, units paragraph: The conversion is inverted. With x in minutes the derivative is per minute; a value of 120 km per minute is 2 km per second, which is 120/60, not 120×60. Multiplying by 60 turns per-second into per-minute, not the reverse.
- ch 1 [low] Figure: The y-axis minimum is set to 0, but P(x)=3x²−2x is negative between the first two nodes (about −0.33 near x=0.33), so the P curve is cut off below y=0 and the reader cannot see it dip under f.
- ch 2 [high] Worked example 2, step 4: The sign of the leading error term is wrong and contradicts step 3. The estimate 13 is above the exact 12, so the error is +1. The chapter writes the leading term as −(h²/6)f‴(ξ) and says it gives −1.
- ch 2 [low] Section 2, backward derivative formulas: The formulas use <span class="x">n</span>, which is not in the allowed inline tag set and may not render as intended.
- ch 2 [low] Section 1, first paragraph after the forward formulas: The symbol s is used without definition in this chapter.
- ch 2 [low] Worked example 1, step 1: The chapter says the fourth difference is 0, but with only four tabulated points the table does not contain Δ⁴y₀. It is true only because f is known to be a cubic.
- ch 2 [low] Section 2, “The two sets are mirror images…”: The phrase “flip the signs” can mislead. The backward f′ series has all plus signs; it is not obtained by simply flipping every sign in the forward series.
- ch 3 [low] Figure (trapezoidal weights table), weight×f row: The weight×f row is rounded inconsistently. For x = 0.25 the cell shows 2.57, which comes from the unrounded 2 × 1.2840 = 2.568, but the displayed height in that column is 1.28, and 2 × 1.28 = 2.56. Similarly 2 × 2.12 = 4.24, yet the cell shows 4.23. A student who multiplies the printed f column by the weights gets a different last digit and a column total of 13.82 (giving 1.7275), not the 1.7272 quoted.
- ch 4 [high] Quiz Q7 answer: The answer is garbled: 'Error bound = (b−a)h⁴e/180  11.1.' The inequality and the solving steps are missing, so the jump to n = 12 cannot be followed and the number 11.1 appears from nowhere.
- ch 4 [high] Beyond: The sentence 'Romberg integration uses the h⁴ error of these rules to cancel it' contradicts the standard definition. Romberg integration is Richardson extrapolation applied to the composite trapezoidal rule, and it cancels the h² term first; the h⁴ term is what Simpson's rule already removes.
- ch 4 [low] Section 2: 'the 2 sits on indices that are multiples of 3' is loose: the last node n is also a multiple of 3, but it carries weight 1, not 2. A student may put weight 2 on fn.
- ch 5 [low] Section 1, line describing the halved-step equation: "2p is the factor by which the leading error shrinks" literally reads as 2·p. The factor is 2^p (which is 4 when p = 2). A student with p = 1 would wrongly think the factor is 2 from the symbol 2p rather than 2^1.
- ch 5 [low] Section 1, first formula and its gloss: The general pattern is written as A(h) = I + C h^p + O(h^{p+2}). That next order (p+2) is only right when the error expansion is in even powers, as for the trapezoidal or Simpson rule. For a general method (for example a forward-difference derivative, where the error is C1 h + C2 h² + …) the next term is O(h^{p+1}), so the stated form is not general.
- ch 5 [low] Section 1 gloss, Section 2 gloss, worked example step 5 and answer, Exam traps, quiz answers: Powers are written without superscript marks whenever they fall in ordinary prose: "O(hp+2)", "The C hp terms cancel", "4j−1", "2k−1", "1.0 × 10−6", "10−5". On a phone these read as products or subtractions (for instance "10−6" looks like ten minus six, and "2k−1" like 2·k − 1).
- ch 5 [low] Quiz Q5: The three values are called "last-column values", but only 1.718283 is in the last (third) column. 1.718861 is R22 and 1.718319 is R32, and both sit in column 2. The last-column entries of rows 1, 2, 3 are 1.859141, 1.718861, 1.718283.
- ch 5 [low] Figure (Romberg table): Every entry is rounded to two decimals, so the second and third rows both show 1.72 in the improved positions. The table therefore hides the whole point, that each column improves the value.
- ch 6 [high] Section 1, bullet 'The nodes are not equally spaced' (and the Lead's 'not spaced evenly'): This is stated as always true, but the chapter's own three-point rule uses the nodes −0.774596669, 0, 0.774596669, which are equally spaced (gaps of 0.774596669). A student reading the table right after the bullet sees the statement contradicted.
- ch 6 [low] Lead, last sentence: 'The nodes and weights must be transformed' is misleading; the weights are not transformed. Only the nodes are mapped, and the whole weighted sum is multiplied by (b−a)/2.
- ch 6 [low] Exam traps, fifth bullet: 'Using the two-point rule with weights 1/2 and 1/2' is confusing: on [0,1] the correct rule is I ≈ 0.5[f(x₁) + f(x₂)], so the effective weights there really are 1/2 each. The bullet does not say on which interval the mistake happens, so it reads as an error when it is not.
- ch 6 [low] Quiz Q6 answer: 'A single global polynomial fit is poor across the jump' describes a wrong mental model: Gauss quadrature evaluates f at the nodes and does not fit a polynomial through them.
- ch 7 [low] Quiz Q1: The phrase "a 2×2 grid" is ambiguous. A 2×2 grid of nodes has only four points and no interior node, so the answer "interior 4" cannot come from it. The question really means two panels (three nodes) in each direction.
- ch 7 [low] Section 2, last sentence: "The area multiplier is always h_x h_y divided by the one-dimensional multipliers 4 or 9" is misleading: 4 and 9 are not one-dimensional multipliers. They are the products 2×2 (trapezoidal) and 3×3 (Simpson), the one-dimensional multipliers being 2 and 3.
- ch 7 [low] Figure: The caption and aria text say edge nodes carry weight 2 and the centre 4, but only the four corners are marked in the figure, so a reader cannot see which nodes are the edge (weight 2) and centre (weight 4) nodes.
