# m-discrete-u1: free-model run

- Book: `books/common/m-discrete/m-discrete-u1.html`
- Status: ok
- Model calls so far: 30 (107,444 tokens in, 216,655 out), 6.1 minutes

## Checker

```
m-discrete-u1.html: 9 chapters, 14615 words, 10 figures, 157 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [high] figure (Section 3): The table title says 'Truth table for the five connectives', but the table only has four connectives: AND, OR, implication and biconditional. Negation (¬) is not shown, and XOR (⊕) introduced in Section 2 is also not shown, so the count of five is wrong and students will look for a missing column.
- ch 1 [low] lead: 'iff' is used in the lead before it is defined; readers meeting the word for the first time may not connect it to the biconditional.
- ch 1 [low] figure (Section 3), header row: The header row is labelled 'case' and then repeats 'p' and 'q' as cells, while the row labels 'T T', 'T F' etc. already carry the p and q values. The header label 'case' does not describe anything.
- ch 2 [low] Worked example 1, answer line: The trailing phrase 'values 1, 1 and 4' is garbled and will confuse a student; it does not say what the three values refer to. The correct facts are already stated in the sentence before it.
- ch 2 [low] Worked example 1, steps 5 and 6: The example promises to name every law, but step 5 uses ¬p ∧ p ≡ F while the negation law is stated as p ∧ ¬p ≡ F, and step 6 uses F ∨ X ≡ X while the identity law is stated as p ∨ F ≡ p. Both steps silently use the commutative law.
- ch 3 [low] Lead paragraph: "The full versions, PDNF and PCNF, use exactly one term per row" reads as if a 4-row table gives a 4-term PDNF. In fact a PDNF has one minterm per row where f = 1, and a PCNF has one maxterm per row where f = 0; the other rows contribute no term.
- ch 3 [low] Section 1, the formula note on lⱼ: The definition of lⱼ is written as one run-on clause: "lⱼ is pⱼ if pⱼ = 1 in that row for a minterm, and lⱼ is pⱼ if pⱼ = 0 in that row for a maxterm; otherwise lⱼ is the negated variable." The logic is right but the scope of "otherwise" is unclear, so a student can attach it to the wrong case.
- ch 3 [low] Section 3, algebraic conversion: The list of simplification laws omits the two laws that actually finish the job: a term containing x ∧ ¬x is F and is deleted, and a clause containing x ∨ ¬x is T and is deleted. Without them the stated method can leave a "full" term that is always false.
- ch 4 [low] Section 2: The gloss 'The turnstile ⊢ means "therefore"' is loose: ⊢ is a derivability/entailment symbol, not the plain 'therefore' (∴), and the rules table never shows ⊢ at all, so the gloss is never connected to anything the student sees.
- ch 4 [low] Worked example 1, step 8: The step asserts 'The truth table has 0 rows where all four premises are true and s is false' without showing the check, so the student cannot see why the count is zero.
- ch 4 [low] Beyond: Prolog does not search for proofs by modus ponens; its proof search is SLD resolution, a restricted form of resolution on Horn clauses.
- ch 5 [high] Section 1, first paragraph: The row count for a truth table is written as "2n rows", which reads as 2 times n rows. For n variables the number of rows is 2 raised to the power n. As written, the number is wrong for every n greater than 2.
- ch 5 [low] Section 2, first paragraph: CP and the deduction theorem are treated as the same thing. CP is the proof rule that lets you write P → Q inside a derivation; the deduction theorem is the meta-level result that Γ, P ⊢ Q exactly when Γ ⊢ P → Q. Saying they are the same name blurs a rule with the theorem that justifies it.
- ch 6 [high] Section 2 (first negation law): The accompanying note for ¬∀x P(x) ≡ ∃x ¬P(x) says 'The left side is false exactly when some allowed value fails P'. This is backwards: the left side ¬∀x P(x) is TRUE exactly when some allowed value fails P; it is false when no value fails P (i.e. when the universal holds). A student reading this will invert the meaning of the negation.
- ch 6 [high] Section 2 (second negation law): The note for ¬∃x P(x) ≡ ∀x ¬P(x) says 'The left side is false exactly when every allowed value fails P'. Wrong truth value: ¬∃x P(x) is TRUE exactly when every allowed value fails P, and false when at least one value satisfies P.
- ch 7 [low] Section 1, definitions: The chapter defines 'even' (n = 2k) but never defines 'odd' or 'prime', yet the worked example, a counterexample and three quiz questions all rely on those words. A second-language reader has to guess that odd means n = 2k + 1.
- ch 7 [low] Section 2, 'Difference' paragraph: 'contradiction can assume more and reach any impossible pair' is ambiguous: 'any' suggests the prover may pick which pair, and 'impossible pair' is not defined for a first-time reader.
- ch 8 [high] Section 1, inequality example (2ⁿ > n): The superscripts are dropped in the inductive step, so the notation contradicts itself. It reads 'Assume 2k > k. Then 2k+1 = 2 × 2k > 2k = k + k ≥ k + 1', where 2k sometimes means 2·k and sometimes is meant to be 2ᵏ / 2ᵏ⁺¹. As printed, '2k > k' is trivially true and the chain does not prove 2ᵏ⁺¹ > k + 1; a student cannot follow the step.
- ch 8 [high] Exam traps, first bullet: The collinear-points example is described wrongly. The false proof that any n points are collinear does not 'survive the step and die at n = 1 or n = 2'; its base cases n = 1 and n = 2 are true, and the step itself is what fails, at the passage from k = 2 to k = 3. This also contradicts the correct analysis given in Quiz Q7, where the same style of argument is said to break at k + 1 = 2.
- ch 8 [low] Exam traps, first bullet: '"n < 3" style claims' does not illustrate a missing base case: for n < 3 the inductive step fails (k = 2 gives k + 1 = 3, which is not < 3), so the example shows the opposite failure.
- ch 8 [low] Section 3, after the axioms: 'Axioms 1 to 4 give ordinary arithmetic: counting, addition, order' overstates what the first four axioms give. Addition and multiplication are not consequences of those axioms; they are defined recursively, and even the existence of such definitions relies on the induction axiom.
- ch 8 [low] Section 3, 'it is the one that pins ℕ down': Pinning ℕ down (no extra chains) is true of the second-order induction axiom, which is the form stated here, but not of the first-order axiom schema mentioned in the Beyond note, which has non-standard models. As written the two statements sit side by side without that distinction.
- ch 9 [high] Quiz Q5: The example in the answer does not show the point being tested. The set {P(a)} with {¬P(b)} shares no variable, so there is nothing to rename apart, and no resolution step is possible on P(a) and ¬P(b) because a and b do not unify. The set is satisfiable and no empty clause can ever appear. The answer therefore fails to explain why predicate clauses must be renamed apart.
- ch 9 [high] Section 3 and Exam trap 3: The claim that resolving P(x) with ¬P(x) from two different clauses is an error is wrong. In clause form both clauses are universally quantified, so {P(x)} together with {¬P(x)} means ∀x P(x) and ∀x ¬P(x), which is genuinely unsatisfiable; the empty clause does follow. So 'calling it a contradiction' would not prove any statement. The real risk of not renaming apart is that unification becomes over-restrictive (occurs-check failures such as P(x) with P(f(x))) or that a substitution is applied to one atom only.
- ch 9 [low] Exam traps, second trap: The two sentences contradict each other. 'r ∨ r is r' says duplicate copies of a literal merge into one; the next sentence says 'do not drop a literal just because it repeats', which says the opposite. 'Do not cancel a literal with itself' is also unclear, since cancellation is between opposite literals p and ¬p, never between p and p.
- ch 9 [low] Lead paragraph: Two loose statements. 'Resolution is one inference rule that decides whether a set of formulas can all be true' overstates it: in predicate logic resolution is a semi-decision procedure, it can run forever on an unsatisfiable-free set. 'Write every formula as a clause, a disjunction of literals' is wrong for a general formula: the formula becomes a conjunction of clauses (CNF), and each clause is one disjunction of literals.
- ch 9 [low] Section 1, resolution rule formula spec: The description of the pivot is incomplete (it says only that p 'occurs negated in the second clause', without saying it occurs un-negated in the first), and the rule omits the condition that the resolvent is kept only when it is not a tautology.
- ch 9 [low] Section 3, definition of clause and of most general unifier: 'A clause holds atomic formulas' is inaccurate, since the section's own example ¬P(x) ∨ Q(x) contains a negated atom. 'The simplest such substitution' is vague; the standard idea is that every other unifier is an instance of it.
