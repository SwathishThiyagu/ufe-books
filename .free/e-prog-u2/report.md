# e-prog-u2: free-model run

- Book: `books/common/e-prog/e-prog-u2.html`
- Status: ok
- Model calls so far: 21 (72,665 tokens in, 137,672 out), 3.2 minutes

## Checker

```
e-prog-u2.html: 8 chapters, 14339 words, 9 figures, 151 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [low] Beyond: The claim that gcc -Wall warns about "a possible division by zero" is not accurate. GCC's -Wdiv-by-zero is on by default (not added by -Wall) and it only fires on a constant, compile-time division by zero; it does not warn about a division that might become zero at run time.
- ch 2 [high] Lead: The list of bitwise operators is truncated and shows a relational operator instead of the two shift operators: "& | ^ ~ >". A student reading this learns a wrong set of bitwise operators, and the shifts used everywhere later in the chapter are missing from the list.
- ch 2 [high] Section 2, nested conditional example: The nested conditional expression is cut off mid-code ("int sign = (n > 0) ? 1 : (n ."), so the example cannot compile and the point about nesting is lost.
- ch 2 [low] Section 3, operator table: The vertical bar is the OR operator and is also the table's column separator, so the rows for &, |, ^ and << break apart when the table is drawn; the OR row shows an empty operator cell and the examples are split into extra columns. The bit patterns 110 and 011 are also printed without a marker that they are binary.
- ch 2 [low] Beyond: "x & (x - 1) clears the lowest set bit, which counts set bits in one pass per 1-bit" is compressed to the point of being unclear; the two ideas (clearing the lowest set bit, and using that to count set bits) are run together.
- ch 2 [low] Section 4, sizeof: "sizeof(double) is 8" is stated as a fact, but the C standard does not fix it; only sizeof(char) is fixed at 1.
- ch 3 [high] Section 1 precedence table (ranks 5 and 6) and Quiz Q1 answer: The relational operators are shown as two separate ranks: rank 5 is only '>' and rank 6 is only '>= '. The operators < and <= are missing, and splitting them into two ranks wrongly suggests that > binds tighter than >=. In C all four relational operators <, >, <=, >= share one precedence level, which sits below shift and above equality.
- ch 3 [low] Section 2, first paragraph, and Quiz Q7 answer: An lvalue is defined as an expression that 'can be assigned'. That is not true of all lvalues: a const variable, an array name or a struct member of a const object designates storage but cannot be assigned. The text later speaks of a 'modifiable lvalue', which clashes with this definition.
- ch 3 [low] Section 1, final paragraph: 'C guarantees left-to-right for &&, ||, ?: and comma' can be read as saying all three operands of ?: are evaluated in order. In fact only the condition is evaluated first, then exactly one of the two branches; the other branch is not evaluated at all.
- ch 3 [low] Lead paragraph: 'These rules let one expression give the same result on every compiler' overstates the guarantee. Precedence and conversions fix the grouping and the types, but an expression with unsequenced side effects, such as i++ + i++, can still give different results on different compilers, as the chapter itself says later about evaluation order.
- ch 4 [low] Section 1: "C has no separate Boolean value in this test" can be read as saying C has no Boolean type at all. Modern C (C99 onward) has _Bool and <stdbool.h>, which students will meet later, so the flat statement may confuse them.
- ch 4 [low] Section 2: "if there is no final else, no branch may run" is ambiguous: "may" can be read as permission rather than possibility.
- ch 4 [low] Section 2: "Order the tests from the narrowest or highest range to the lowest" is vague; "narrowest" is not a standard way to describe a range test and students may not see what to sort by.
- ch 5 [low] Section 1, first paragraph: Saying the value is 'compared with the labels in the order written' sets up a linear-scan model, and the next sentence ('never tests the rest, because the labels are jump targets') pulls against it. Students then think switch always does a chain of comparisons, which is not how it is defined and not what compilers do.
- ch 5 [low] Section 1, third paragraph: 'a named constant' is ambiguous in C. A student will write const int n = 3; case n: and expect it to compile, but a const-qualified variable is not a constant expression in C, so the compiler rejects it.
- ch 5 [low] Quiz Q5, answer: 'Only C is printed. C tests the labels first and jumps to case 3' — the second 'C' can be read as the language or as the printed letter, so the reason sentence is unclear.
- ch 5 [low] Figure after Section 3: The figure traces 'choice = 2 … prints Card', which belongs to the first code example in Section 1, but it is placed after the nested-switch example where the variables are menu and item and nothing prints Card. Students will look for Card in the code just above it.
- ch 6 [high] Section 1, sentence about the for header: The condition and update of the for header have been lost. The text reads "for (int i = 1; i  declares i inside the loop", which is not valid C and does not show the reader what the loop does.
- ch 6 [high] Section 2, counter loop bounds paragraph: Both bounds are missing: "i  runs for i = 1,2,3,4,5, five times. i  runs for i = 1,2,3,4, four times." The point of the paragraph, the difference between <= and <, has disappeared.
- ch 6 [high] Exam traps 1, 2 and 3: Each trap has lost its code: "for(i=0;i runs six times", "for(i=0;i makes the body run once", "while(i repeats forever". A student cannot see which header or condition is meant.
- ch 6 [high] Quiz Q3: The loop condition is missing: "for(int i=1;i, what is sum?". The stated answer 10 is correct only if the test is i <= 4 (or i < 5), and the question does not show that.
- ch 6 [high] Quiz Q5: The while condition is missing: "int i=0; while(i". The printed output 012 cannot be checked against the code shown.
- ch 6 [high] Quiz Q6: The for header is missing its test: "for(i=0;i". The question about six iterations does not display the code it asks about.
- ch 7 [low] Section 1 (Outer loop and inner loop roles): The sentence 'The inner loop does not remember its old j value' contradicts the Exam trap that says 'after the first outer pass j stays at its last value'. In C the variable does keep its last value; what resets it is the for-init running again. A student can read the two statements as opposites.
- ch 7 [low] Quiz Q1: 'which loop completes first for one outer step?' is ambiguous: it can be read as asking which loop finishes its whole life first, and 'completes first' is odd phrasing for the inner loop finishing before the outer advances.
- ch 8 [low] Worked example 1: The question snippet writes printf("%d ", i), which would print a trailing space ("1 2 4 "), but the code shown adds if (i != 4) printf(" "); so the 'exact output' 1 2 4 belongs to the code, not to the snippet in the question.
- ch 8 [low] Section 1: The sentence 'It does not leave the outer loop in a nested loop; it leaves only the inner loop that contains it' can be misread as 'break never leaves an outer loop', which is false when break is written directly in the outer loop.
