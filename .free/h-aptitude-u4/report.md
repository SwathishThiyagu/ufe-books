# h-aptitude-u4: free-model run

- Book: `books/common/h-aptitude/h-aptitude-u4.html`
- Status: ok
- Model calls so far: 24 (74,711 tokens in, 175,216 out), 4.2 minutes

## Checker

```
h-aptitude-u4.html: 9 chapters, 14858 words, 10 figures, 148 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [low] Section 3, odd one out tie-break paragraph: The advice for a tie is circular: 'If two properties each leave one term out ... choose the property that is true for all the other terms.' If a property leaves exactly one term out, it is already true for all the other terms, so this test cannot separate the two candidates. A student will not know what to do when two properties both eliminate a single (different) term.
- ch 1 [low] Section 3, list of properties to test for numbers: 'digit sum' and 'parity' are used without definition, though the chapter defines every other term it introduces. A reader whose English is weak may not connect 'digit sum' with adding the digits of a number.
- ch 2 [high] Section 2, bullet list ('Find k from one plain–code pair: k = code position − plain position'): This shortcut fails exactly in the wrap case the section warns about. For Y coded as B with k = 3, code position − plain position is 2 − 25 = −23, not 3, so a student following the bullet gets a wrong shift and then a wrong answer for every later letter.
- ch 2 [low] Section 1, opening definition: The definition says a code 'replaces each letter by another letter using a rule that never changes', but the same section lists rearrangement (same letters, new order, or reversal) as a rule family. A rearrangement does not replace any letter, so the definition contradicts a family it is meant to cover.
- ch 2 [low] Quiz Q6, answer: The answer concludes 'the second is a substitution' from a single pair (SUN → MQK). One pair with unequal differences only proves it is not a constant shift; it does not prove a substitution table, which needs repeated letters cross-checked.
- ch 3 [low] Section 2, direction rules: The rules for x=0 and y=0 do not cover the case x=0 and y=0 together. A student can then get two conflicting directions or no direction, although the final point is the start.
- ch 3 [low] Section 3, reverse-check sentence: 'but not B is son unless B is male' is awkward and can be misread as saying B is not a son.
- ch 3 [low] Section 3, sentence before Figure: It says 'The figure above shows the mechanism', but the figure is placed after this sentence, so the reference is wrong.
- ch 4 [high] Section 1 (linear rows): 'The immediate left of seat k is seat k−1; the immediate right is seat k+1' is stated as a general rule, but it is true only when the row faces north. In a south-facing row the person's left is on paper's right, so the immediate left of seat k is seat k+1 and the immediate right is seat k−1. A student who applies the sentence as written to a south-facing row gets the row reversed.
- ch 4 [high] Section 3 (double rows, bullet list): 'Opposite rows: use the column directly across, not the same seat number' contradicts the way the chapter tells you to draw. If both rows are numbered left to right on paper, as in a linear row, then the seat directly across has the same paper position, which is the same seat number. The bullet tells students to avoid exactly the number that is correct, and it gives no alternative numbering rule.
- ch 4 [low] Lead: 'left and right change when people face south or face the centre of a circle' is loose: at a circle, whether left is clockwise or anticlockwise depends on whether people face the centre or face outside, not on the circle itself. As written it suggests facing the centre is the case where directions flip.
- ch 5 [low] Section 2 and the Figure after Section 3: Section 2 says 'The figure shows five students A, B, C, D and E', but the figure spec is placed after Section 3, whose content (at least/at most/either-or) is unrelated. The reader meets the reference before the figure, and the Section 3 caption repeats the flow already described in Section 2.
- ch 5 [low] Section 3, figure caption: 'The flow fixes C first, then removes A with B, then forces D with E' can be read as removing A along with B, not as banning the pair.
- ch 5 [low] Quiz Q7: Q7 needs two methods the chapter never teaches: turning a rank from the bottom into a rank from the top (it only gives rb = T − rt + 1, the other direction) and counting the people between two known positions. A student meets an untaught step for 4 marks.
- ch 5 [low] Quiz Q4: The condition 'B and C cannot be together' can never apply: the team has two members and A must be in, so B and C are never both selected. The question does not test the ban it states.
- ch 5 [low] Chapter title and lead: The title and lead promise 'ordering' problems (arranging people in a row from clues), but no section or example actually does an ordering/arrangement question; ranking, grouping and selection are the only ideas worked.
- ch 6 [high] Section 1, drawing rules for 'Some A are B': The rule 'Make A and B overlap for Some A are B' tells the student to draw a partial overlap. The chapter itself said a moment earlier that 'Some flowers are red' is also true when every flower is red. A partial overlap is only one of the allowed diagrams, and a student who draws only that will miss the diagram where A sits wholly inside B, and can then accept a conclusion that is not definite.
- ch 6 [low] Quiz Q5: Option (d) 'Some tools are pens' is never discussed. Under the chapter's own rule that 'All A are B' has no valid conversion it is not forced, but many exam answer keys accept it when pens are assumed to exist, so the student is left guessing why (d) is dropped.
- ch 6 [low] Section 2, conversion table, row for 'Some A are not B': The reason given, 'The A outside B need not be B', is trivially true and explains nothing. The real reason is that the only guaranteed element is an A outside B, and that element cannot witness 'Some B are not A', which needs a B outside A.
- ch 6 [low] Section 2, table row for 'All A are B': Saying 'All A are B' has no valid conversion is correct in strict logic, but many exam answer keys accept 'Some B are A' (conversion by limitation) whenever A is known to exist, so students meeting such a key will think the chapter is wrong.
- ch 7 [low] Section 2, opening paragraph: It says a clue either forces a cell or forbids a cell. Three lines later the method lists a third kind of clue, order relations such as 'above' or 'before'. A student meets two different classifications of the same clues in one page.
- ch 7 [low] Exam traps, first bullet: The stated reason, that a corner cube is already counted among the 8 three-face cubes, explains why the edge count is 12(n − 2) rather than 12n, but not why the one-face count is 6(n − 2)² rather than 6n². For a face count the excluded cubes are the edge and corner cubes on the boundary of that face.
- ch 7 [low] Section 1, note after the n = 3 example: 'Do not use these formulas for n = 1; a single painted cube has six painted faces, not three' can be misread as saying corner cubes have six painted faces, since the two sentences sit next to the corner discussion.
- ch 8 [low] Section 2, stacked bar rule: "For a stacked bar, never read a segment from zero" is stated as a blanket rule, but the bottom segment does start at zero; the rule only matters for segments above the first one, and a student may be confused about how to read the lowest piece.
- ch 8 [low] Section 1, worked figure reference: Section 1 says "In the figure, units are 200, 250, 300 and 350", but that figure is placed later in the chapter, after Section 3, so a reader on a phone meets the reference before the table.
- ch 9 [high] Section 1, method bullets: "Stop at the first sufficient statement" is a wrong method. If statement I alone is sufficient you still have to test statement II, because when both are individually sufficient the correct choice is D (either alone), not A. Stopping at I would make the student mark A and lose the mark.
- ch 9 [low] Exam traps, first trap: "If I alone gives a unique answer, stop at I" repeats the early-stopping error and hides the need to check II for choice D.
- ch 9 [low] Section 3, free-symbol rule: "If any symbol other than the target remains free, the statement alone is not sufficient" is stated as a general rule but holds only for 'find the value' questions. In a yes/no target, a free symbol can still force one answer: for the question 'Is R more than 20?', the statements R = S + 5 and S greater than 20 leave S free, yet R is certainly more than 20, so the statement is sufficient.
- ch 9 [low] Lead paragraph and Figure: "then repeat on the previous step" and the figure label "I: Ravi +5" are ambiguous; a student can read the first as redoing the same step and the second as a bare number rather than an equation.
