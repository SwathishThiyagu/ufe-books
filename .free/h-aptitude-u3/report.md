# h-aptitude-u3: free-model run

- Book: `books/common/h-aptitude/h-aptitude-u3.html`
- Status: ok
- Model calls so far: 29 (105,996 tokens in, 195,893 out), 5.2 minutes

## Checker

```
h-aptitude-u3.html: 9 chapters, 15155 words, 10 figures, 158 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [high] Section 1, first sentence: "An integer is a whole number" is a wrong definition. Whole numbers are 0, 1, 2, 3, ...; integers also include the negatives, for example −3 and −12. A student reading this will believe a negative number is not an integer, and later statements such as 'every integer greater than 1' become confusing.
- ch 1 [low] Quiz Q1 answer: "Subtract and add digits alternately" does not say which group is subtracted from which, so students are unsure whether the sum of digits in odd places comes first. The sign of the result does not matter, but the answer should say so.
- ch 2 [low] Section 3, 'Estimate to check': The sentence 'A quick estimate 12 + 3 ≈ 15 agrees' is not an estimate of the original expression. After the bracket and square are done, the remaining work 12 + 3 is already exact, so writing it with an '≈' sign teaches the wrong idea of what an estimate is. The whole paragraph also repeats the worked example that follows instead of showing a genuine rough check.
- ch 2 [low] Section 2, 'Facts that save time': The text tells students to learn squares from 1² to 30², but the list starts at 11². The squares 1² to 10² (1, 4, 9, 16, 25, 36, 49, 64, 81, 100) are never given, so the instruction and the list do not match.
- ch 3 [low] Lead: The lead defines a ratio as comparing 'parts of the same whole', but Section 1 correctly says a ratio compares 'two quantities of the same kind'. Two quantities of the same kind need not come from one whole (for example, boys in one class compared with boys in another), so the lead sentence can mislead a student into thinking every ratio is a part-to-part split of a single total.
- ch 3 [low] Section 1 formula (where-line): The where-line says 'T is the total amount in rupees', yet the next line says 'one part has the same unit as T'. If T were in rupees the second line would be pointless, and if T can be in kg or metres the first line is wrong.
- ch 3 [low] Section 3: 'An average, also called the mean' should say arithmetic mean. Geometric mean and harmonic mean are also called means and are used for rates and growth, so the loose wording clashes with the later advice to use total distance ÷ total time for speeds.
- ch 3 [low] Section 3 formula (where-line): The where-line writes x_i and w_i with a plain underscore. The book's own convention is Unicode subscripts, and the reader sees 'x underscore i' rather than x₁.
- ch 4 [low] Section 3: The sentence 'Some syllabi call compound interest interest on interest' can mislead. In the worked example CI is ₹3,310, of which only ₹310 is literally interest earned on earlier interest; the rest is interest on the principal. A student may think CI means only the extra amount.
- ch 4 [low] Section 3, after the CI − SI line: 'Do not use SI × T for CI' is meaningless as written: SI multiplied by T is not a quantity anyone computes, so the warning does not stop the common mistake (taking CI for T years as T times the one-year SI).
- ch 4 [low] Figure caption and CI series: The CI series uses 10000 × 1.1^x at fractional years, so it is drawn as a smooth curve. With yearly compounding the amount is flat during the year and jumps at each year end, so the smooth curve overstates the amount between year ends (for example at 1.5 years it shows about ₹11,537 while the actual balance is still ₹11,000).
- ch 5 [high] Section 3, last paragraph on replacement: The formula and the numbers are mismatched and mislabelled. V(1 − r/V) gives the milk left only when the vessel starts with V litres of pure milk. Here the vessel starts with 40 L of milk in 50 L, so milk left after drawing 10 L and refilling is 40 × (1 − 10/50) = 32 L. The text computes 50 × (1 − 10/50) = 40 L and calls it milk 'before refilling', and then says 32 L is left 'after the water is counted out'. Both labels are wrong: removal leaves 32 L of milk, not 40 L, and adding water does not reduce the milk at all, so the 32 L is the amount after refilling, not after some further counting out. A student will conclude that filling with water removes milk.
- ch 5 [low] Section 2, third bullet: Listing 'speed' among the per-unit quantities the rule works for is misleading without a note. For two speeds u and v, the mean speed is a weighted average with the times as weights, so alligation on speeds returns the ratio of times spent, not the ratio of distances covered. A student who reads the ratio as a distance ratio gets a wrong answer.
- ch 6 [low] Section 1, second paragraph: "the combined time must always be smaller than the fastest single time" — "fastest time" is ambiguous for a reader whose first language is not English; a fast worker has a small time, but the phrase can be read as the largest time. Section 2 later uses the clearer "smallest single time", so the two statements look inconsistent.
- ch 6 [low] Section 1, second paragraph, and Section 4, first paragraph: The cross-references "Chapter 3.1 covers LCM" and "The ratio steps are the ones in Chapter 3.3" are plain text, not links, so a student reading on a phone cannot jump to those chapters as the book format intends.
- ch 7 [high] Exam traps, second bullet: The number given for the wrong conversion is incorrect. 54 × 18/5 = 194.4, not 150, so the trap as written contains a false arithmetic claim.
- ch 7 [low] Section 1, average speed paragraph: "A car doing 60 km for 2 h" can be read as a speed of 60 km/h for 2 h (which would be 120 km), so the student may not follow the calculation that follows.
- ch 7 [low] Section 4, after the 200 m race example: "A is faster by the ratio 10/9" is loose wording; a ratio of 10/9 means A's speed is 10/9 of B's speed, not that A is faster by 10/9.
- ch 8 [low] Lead: "A linear equation has one answer, a quadratic has two" is not always true: a quadratic can have two, one repeated, or no real roots, and the chapter itself says this later.
- ch 8 [low] Section 1, last bullet of the steps: "drop any root that breaks a condition such as a ≠ 0" mixes up a condition on the coefficient with a condition on the root. a ≠ 0 is required for the equation to be quadratic; no value of x can break it.
- ch 8 [low] Section 1, first paragraph: Roots are described as the points where the curve "crosses" the x-axis, but when D = 0 the curve only touches the axis at the repeated root and does not cross it.
- ch 8 [low] Section 2, second paragraph: "Equal slopes mean no meeting point, so no solution" is only true when the intercepts are also different. The very next sentence admits the same-line case, so the two sentences read as a contradiction.
- ch 8 [low] Section 2, last paragraph: Chapters 3.5 and 3.6 are named in plain text instead of being linked, so the phone reader cannot jump to them.
- ch 9 [low] Quiz Q5: The phrase '4-digit PIN' can make a student reuse the rule for 4-digit numbers (first digit cannot be 0) and compute 9 × 9 × 8 × 7 = 4536 outcomes, giving 1/9 instead of 1/10.
- ch 9 [low] Figure: The root node is labelled 'ABC', the same string as one of the six leaves, so the tree appears to start from a finished arrangement. The inner labels are partial strings (A, AB, AC, ...), not full arrangements.
