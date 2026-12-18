# Examples and exercises, NCERT Class 12 style (University free n easy)

An add-on to `WRITER.md` (18 Dec 2026). It changes only the worked examples and the practice in each book; everything else in `WRITER.md` still holds. Check a book written this way with `python check_book.py <book> <packet> --ncert --render`.

## Why

Exam papers were compared with our books (Calculus, Computer Organization, Digital Logic). Students lose marks mostly where a topic is taught but the book never works that *kind* of question. CBSE board questions feel "straight from the book" because the NCERT Class 12 books hold a solved example or an exercise for almost every kind of question the board asks. Our books should do the same for university exams: **every kind of question that keeps coming up in real papers has a solved example, or an exercise with its answer, in the chapter that teaches it.**

## Model to copy: the NCERT Class 12 books

Before writing, open two chapters of the NCERT Class 12 books in the owner's folder `D:\cbse`: Mathematics for a maths or numerical subject, Physics for a science or engineering subject, Biology for a descriptive subject (MBBS). Copy their **structure and pacing only. Never copy NCERT text, examples or numbers.**

How those books teach, and what it means here:
- **Size.** An NCERT chapter is about one of our units, and an NCERT section is about one of our chapters. Class 12 Mathematics has 296 solved examples in 13 chapters, about 23 a chapter, and an exercise after almost every section (the continuity and differentiability chapter alone has about 144 exercise questions). So a unit of ours should end up with roughly 40 to 60 examples and 80 to 120 exercises.
- **Short explanation, then an example at once.** Each section starts from what the student already knows (school or an earlier chapter), often with an everyday case or a graph, gives the definition or rule in a few paragraphs, and moves straight to examples. Explanation, examples, exercise; then the next idea.
- **Examples climb in small steps.** The first applies the definition directly; later ones add one twist each (a piecewise function, a special case, a condition to check); the last is a full exam question. A Note or Remark after an example points out the subtle step.
- **Exercises mirror the examples.** Most exercise questions are the same kinds as the section's examples with new numbers, so a student who followed the examples can do them; the last few go a little further, and the last one or two are multiple choice.
- **Mixed practice at the end.** Miscellaneous examples and a miscellaneous exercise join the sections of the chapter.
- **Answers, not full solutions.** The answers to exercises are given so students can check themselves; the working is theirs to do.
- **Proofs only where they teach.** Key theorems are proved in the text; others are stated, and their proofs said to be beyond the book.
- **Ends with a summary**, and in Physics with a table of the chapter's quantities and units, "Points to ponder" on the usual confusions, and a set of harder additional exercises.
- **Why it works for CBSE:** the board's papers are drawn from these examples and exercises. University papers are not drawn from our books, so we do the reverse: we collect the kinds of question real papers ask, and make sure the book holds an example or exercise for each.

## Before writing: the list of question kinds

For each chapter, list the kinds of question it can be asked, as short ids with a line each (`mvt-find-c`: "find c in the mean value theorem for a given f on [a, b]"). Sources, in this order:
1. real exam papers for the subject, where a comparison report exists (`IIT-vs-book.csv`, `<sid>-NIT-SRM-vs-book.csv` in the "UFE reports" Drive folder; the `topic` and `book match / gap` columns);
2. the exam question bank and check-yourself questions already in the book;
3. the exercises of standard textbooks for the subject (kinds only, never their text).

Mark each kind **often** (in three or more papers, or in most syllabi's exam pattern) or **sometimes**. Keep the list in `work/<unit>/kinds.md`; it is the plan for the examples and exercises.

## In every chapter

1. **Examples, inside the teaching.** Put each example right after the idea it uses, not all at the end. Heading `Example 1`, `Example 2` … (numbering starts again in each chapter; never `Example 3.4`).
   - At least **5** examples a chapter, usually 6 to 8. A short chapter may have fewer but never under 4; say why in your hand-back.
   - **Descriptive subjects** (most MBBS chapters, management, theory chapters): an example is a **model answer** to a question kind that exams set (a 5-mark short note, a 10-mark essay with its labelled diagram and its applied or clinical part), written the way a top answer script would be, with the points an examiner looks for in bold. Numerical kinds still get worked examples.
   - **Every kind on the list gets at least one example; every "often" kind gets one example and two exercises.**
   - Easy to hard. The first is a direct use of the definition or formula; the last is a full exam question at the marks it usually carries.
   - Each example: the question as an exam would set it, with all givens and units, and its marks; then the solution step by step with intermediate values; the final answer in bold. Long examples may use a table or a small figure.
   - Vary the examples: different kinds, functions, numbers and settings. Two examples of the same kind must differ in something a student must think about (a sign, a case, a condition), not only in the numbers. Indian and everyday settings are welcome.
2. **Check yourself** stays as it is: 5 to 8 short questions straight after the teaching.
3. **Exercises**, at the end of the chapter, before the traps: 10 to 20 questions in three groups, each question with its marks:
   - *Short answer* (1 to 2 marks): definitions, one-step results, 3 to 5 multiple-choice or fill-in-the-blank items;
   - *Problems* (4 to 8 marks): the kinds above, new numbers;
   - *Long answer* (8 to 16 marks): full exam questions, derivations and proofs, at least one joining two ideas.
   - Every exercise has its answer: the final value for a numerical, the key points for a theory question, the main steps or a hint for a proof.
4. **Points to ponder**: three to five short notes after the exercises on what students get wrong or wonder about (a sign convention, a condition people forget, how two ideas differ). Write them inside the existing `<div class="traps">` box under an `<h4>Points to ponder</h4>`, so the look does not change.

## At the end of the unit

Add a section `<section id="mixed">` with `<h2>Mixed examples and exercises</h2>` before the exam question bank: 4 to 6 examples that join two or more chapters, then 10 to 15 exercises with answers in the same three groups. The exam question bank stays.

## Markup (same look as now)

Reuse the existing boxes so nothing new needs styling:

```html
<div class="example" data-kind="mvt-find-c" data-marks="4"><h4>Example 3</h4>
  <p>question …</p> <p>solution …</p> <p><b>Answer:</b> c = 3/2.</p></div>

<div class="quiz exercises"><h4>Exercises</h4>
  <h5>Short answer</h5>
  <details class="q" data-level="remember" data-kind="mvt-statement"><summary><span class="lvl">Remember</span> <span>question</span> <span class="marks">2 marks</span></summary><p>answer</p></details>
  …
  <h5>Problems</h5> …  <h5>Long answer</h5> …
</div>
```

- Every exercise is a `<details>` inside `div.quiz.exercises`, with `data-level`, `data-kind` and the marks; the answer is the content after the `<summary>`.
- Wrap the question text in a `<span>` inside the summary (the summary is a flex row; code, sub- and superscripts overflow at phone width otherwise).
- No chapter numbers anywhere: no `Exercise 5.3`, no `Example 3.4`, no "see 2.5"; refer to a chapter by its title.

## Facts and numbers

- Every number in every example and answer is computed in Python (SymPy for algebra and calculus, NumPy for matrices and tables) before it is written. Keep the script in `work/<unit>/`.
- Check each answer by a second route where one exists: differentiate an integral back, substitute a root, verify a circuit by power balance, recount a cache trace by hand.
- Givens are complete and unambiguous, with units; the numbers give a clean or sensibly rounded answer.
- Questions are paraphrased with new numbers, never copied from a paper or a textbook. A standard statement such as "State and prove Rolle's theorem" is fine.
- No college or university names, no "asked in … university", no count of papers. "A common exam question" is allowed only for a kind marked often.

## Length

With examples and exercises, a chapter is usually 2,500 to 4,500 words; `--ncert` accepts up to 5,000. The teaching text itself stays 900 to 1,600 words: the extra length is examples and exercises, never padding.

**Descriptive subjects (MBBS and the like): a model answer is written out in full for its marks, never as an outline.** A 10-12 mark essay or case is 320-450 words, a 7-9 mark answer 230-320, a 4-6 mark short essay 150-220, a 1-3 mark answer 60-120 (words in the steps and the answer). The DeepSeek pipeline counts them and sends back any answer under 280 / 200 / 130 / 50 words (18 Dec 2026, after the Upper Limb pilot's 10-mark answers came out at about 190 words). To keep the chapter under 5,000 words, the teaching sections shrink to 700-1,100 words (the answers carry the detail), a chapter has 6 or 7 examples with 2 or 3 long ones, and exercise answers are key points (about 1,000 words for the whole set).

## Hand-back

Per chapter: the number of kinds listed, how many are often, examples, exercises (by group), any kind without an example and why. For the unit: the checker's last line, and the share of often kinds with an example (it must be 100%).
