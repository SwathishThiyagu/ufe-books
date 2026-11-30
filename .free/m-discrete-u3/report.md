# m-discrete-u3: free-model run

- Book: `books/common/m-discrete/m-discrete-u3.html`
- Status: ok
- Model calls so far: 23 (82,103 tokens in, 181,871 out), 5.0 minutes

## Checker

```
m-discrete-u3.html: 8 chapters, 13981 words, 9 figures, 149 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [low] Section 2, product rule formula block: The product-rule formula is shown only as 'm₁ × m₂ × ⋯ × mₖ' with no left-hand side, so a student cannot see what the product equals or what symbol names the total.
- ch 1 [low] Section 3, first paragraph: 'then subtracts from the whole finite set U' reads as if you subtract a number from a set; the subtraction is from the size |U|, not from U.
- ch 2 [low] Sections 2 and 3, and the figure labels: Exponents are written as plain digits, so several statements read as false: 'Σr=0n nCr = 2n' (2n is 2×n), 'the count is nr' and 'a PIN of 4 digits ... has 104 = 10,000 possibilities' (104 is one hundred four). A student copying these will lose marks.
- ch 2 [low] Section 3, necklace sentence: The count (n − 1)! / 2 for a flippable necklace only holds for n ≥ 3 distinct beads. For n = 2 the formula gives 0.5 and the true answer is 1, so the rule as stated is wrong at the small end.
- ch 3 [low] Worked example 2, question line: The question asks for 'the largest number of keys that must land in one slot'. Read as 'the largest possible slot load' that is 100, not 15, so the phrasing invites the wrong answer even though the worked steps compute the correct guaranteed bound.
- ch 3 [low] Worked example 2, output: The output prints two numbers, 15 and 99, but the question asks only one thing; 99 is an intermediate boundary check and a student may read it as part of the answer.
- ch 3 [low] Lead, Section 1 and Worked example 2: The word 'drawer' is used for a hole in the lead and again in the exam trap ('which month, slot or drawer'), but in Worked example 2 'a drawer holds 100 keys' makes the drawer the source of pigeons. The same word plays two opposite roles.
- ch 3 [low] Quiz Q6 answer: The 'No' justification jumps straight to '4 per month account for 48 students, which is more than 41'. The needed intermediate step, that a placement of 41 students with no month reaching 5 actually exists, is not shown.
- ch 3 [low] Figure caption and node d: The conclusion node and caption say 'some month has 4', which can be read as 'exactly 4'. The principle only guarantees at least 4.
- ch 4 [high] Quiz Q6: The given data is impossible. A ∩ B ∩ C is a subset of A ∩ B, so |A ∩ B ∩ C| can never exceed |A ∩ B| = 5. The answer x = 8 therefore contradicts the data, and a sharp student will spot that no such sets exist.
- ch 4 [low] Exam traps, trap 2: The trap lumps floor(N/(2 × 3)) together with floor(N/2) × floor(N/3) as errors, but floor(N/6) is exactly the correct count for 2 and 3 (as Q7 says). A student will read this as saying floor(N/6) is wrong.
- ch 4 [low] Section 2, last sentence: "The next section uses these numbers" is wrong: the next section is on onto functions and forbidden positions, which never uses 6, 10, 15 or 30. They are used in Worked example 1.
- ch 4 [low] Figure: The caption promises that the figure shows pairwise overlaps and the triple overlap, but every listed number (2, 4, 8, 14, 3, 9, 21, 33, 5, 25, 35) belongs to exactly one circle, so no overlap region is ever illustrated.
- ch 5 [low] Worked example 1, part (c) and steps 8–11: Part (c) asks to check each closed form at n = 2 and n = 3, but the solution for part (b) is checked only at n = 2. The n = 3 check is missing, so the example does not fully do what it claims.
- ch 5 [low] Section 3, text after the particular-solution table: The table correctly says the guess is K·nᵐ·rⁿ when r is a root of multiplicity m, but the sentence after it says only 'multiply it by n'. A student who reads only the sentence will use n instead of nᵐ when the root is repeated.
- ch 5 [low] Section 3, first row of the table (constant forcing d, guess constant C): The table does not warn that a constant guess fails when 1 is a characteristic root (the recurrence aₙ = c₁aₙ₋₁ + … + d with c₁ + c₂ + … = 1). In that case C = C·(sum of coefficients) + d has no solution, and the guess must be C·n.
- ch 5 [low] Section 2, bullet 'Complex roots': 'an oscillating sine–cosine form; state it, no need to solve here' is unclear: it does not say what the form is, and a student cannot tell whether the exam needs it.
- ch 6 [low] Section 2, operations paragraph: The product rule is written as “if H=GF, then hₙ = Σ aᵢb_{n−i}”. “GF” is not defined anywhere and can be misread as the words “generating function”, so the condition on H is unclear.
- ch 6 [low] Section 1, definition of formal series: The chapter says formal means “we never substitute a numeric x”, but Section 3 and Quiz Q7 both substitute x=1 into (1+x)ⁿ to get Σ C(n,r)=2ⁿ. A careful student will see this as a contradiction.
- ch 6 [low] Exam traps, fourth bullet: The sentence “summing from n≥2 subtracts F₀+F₁x and x(G−F₀), not just G−x²G” mixes the two sides of the equation and is hard to follow.
- ch 7 [high] section 2 (first-order case): The closed form is written aₙ = 2n+1 − 1, which reads as 2n + 1 − 1 = 2n. That is not the solution: with a₀ = 1 the sequence is 1, 3, 7, 15, ... and 2n gives 0, 2, 4, 6.
- ch 7 [high] quiz Q3 answer: The answer states aₙ = 2n+1−1 and then a₃ = 2⁴−1 = 15. The formula as printed gives a₃ = 6, contradicting the number 15 given in the same line.
- ch 7 [low] exam traps (Catalan root): Choosing the plus root gives numerator 1 + √(1−0) = 2 at x = 0, so the expression is 2/0, not 1/0. The number printed is wrong even though the conclusion (division by zero, invalid) is right.
- ch 8 [low] Section 2, opening line and bullet list: The text says 'Four cases cover every exam question' but then lists five bullets. The fifth bullet (distinct items, distinct boxes, every box non-empty) is a variant of the first case, not a new case, and the student is left counting cases and finding five.
- ch 8 [low] Section 1, recurrence paragraph: 'If item j avoids position 1, the rest is a derangement of n−1 items' is not literally true: position j is already taken by item 1, so item j has no 'own' position left and the remaining n−1 items are not a derangement as the term was defined. The count is indeed !(n−1), but the sentence needs the relabelling argument or a student will object.
- ch 8 [low] Quiz Q3: The answer says 'the remaining terms alternate and are smaller than 1/2'. The individual terms are 1/(n+1)!, 1/(n+2)! and so on, far below 1/2; the bound of 1/2 applies to the whole tail multiplied by n!. As written the justification for rounding is imprecise.
