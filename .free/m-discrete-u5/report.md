# m-discrete-u5: free-model run

- Book: `books/common/m-discrete/m-discrete-u5.html`
- Status: ok
- Model calls so far: 22 (78,582 tokens in, 211,284 out), 7.3 minutes

## Checker

```
m-discrete-u5.html: 7 chapters, 12314 words, 8 figures, 128 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [low] Exam traps, third bullet ('A lattice must have a bottom and a top'): The trap gives no example of an unbounded lattice, and the reason 'only a bounded lattice has 0 and 1' just repeats the definition. A careful reader will also remember your earlier line in Section 1 that every finite nonempty lattice has all finite joins and meets, which means every finite nonempty lattice does have a bottom and a top. The two statements can look contradictory.
- ch 1 [low] Section 3, fourth paragraph ('Figure 1 shows n = 12 ...'): The text calls the picture 'Figure 1' but the caption below it starts with 'Figure:', so the numbering does not match the text.
- ch 2 [high] Beyond: The claim that sub-contexts in formal concept analysis give sublattices is false. The concepts of a subcontext are not necessarily concepts of the original context, so they do not form a sublattice of the original concept lattice.
- ch 3 [high] Exam traps, fifth trap: The trap says "Plain bounded-lattice homomorphisms may move 0 and 1", but Section 3 defines a bounded lattice homomorphism as one that sends 0_L to 0_M and 1_L to 1_M. So the sentence contradicts the chapter's own definition and the standard one; the constant map is an example about plain lattice homomorphisms, not bounded ones.
- ch 3 [low] Section 3, constant map verification: The check shows the equations for only one pair, x=0, y=1, but the claim is that h(x)=c satisfies the identities for all pairs. A student may think that checking one pair proves the general statement.
- ch 4 [high] Section 3, bullet 'N5 shows distributivity can fail without a two-complement example': The claim is false. N5 is complemented: 0 pairs with 1, a pairs with b (a ∧ b = 0, a ∨ b = 1), c pairs with b (c ∧ b = 0, c ∨ b = 1), and b pairs with both a and c. So N5 does contain a two-complement element, and a student will conclude the opposite of what is true.
- ch 4 [low] Section 2, divisor-lattice paragraph: The symbols α, β and γ appear in min(α, max(β, γ)) without being defined; a student cannot tell what they stand for.
- ch 4 [low] Worked example 1, step 2: Writing 'so 0 = 1' and 'so 1 = 12' reads as false arithmetic (0 = 1, 1 = 12). The meaning is that the lattice bottom, written 0, is the number 1.
- ch 5 [high] Section 1 (definition) and Section 2 (domination proof), Q3, Q7: The chapter claims associativity is not an axiom because it follows from the four listed laws. It does not: associativity is independent of commutativity, distributivity, identity and complement, and the standard Huntington list includes it. The chapter also uses associativity without saying so — the domination proof regroups a + (a + a′) into (a + a) + a′ in one step, and Q7's answer does the same. So the proof leans on a law the text says is free.
- ch 5 [low] Section 1 heading, Section 1 last paragraph, Q3 answer: The heading says 'six laws' and the text says 'the six laws above', but the list contains four pairs of laws (eight identities). Q1 asks for 'the four pairs of laws', so the chapter contradicts itself and a student may hunt for two laws that are not there.
- ch 5 [low] Section 4, two-element algebra bullet: B2 is called 'the smallest Boolean algebra'. The one-element set {0} with 0 = 1 also satisfies every law listed, so it is smaller; the definition given never says 0 and 1 must be distinct.
- ch 6 [low] Quiz Q2: The explanation says the output column has 2ⁿ binary choices. A column with 2ⁿ entries has 2^(2ⁿ) possible fillings, not 2ⁿ choices. The final formula is correct, but the sentence is misleading.
- ch 7 [low] Worked example 1, parts (ii)–(iii): The codomain of h is never stated. If h is read as a map B → B, then h(X′) = h(X)′ is false (take X = {1}: h(X′) = ∅ but h(X)′ = {2,3}). The example only says 'in P({1})' halfway through step 3, so a student may read the map wrongly and think the homomorphism check fails.
- ch 7 [low] Section 2, injectivity criterion paragraph: The criterion 'h(a) = 0 forces a = 0' uses 0 for two different elements: the 0 of B on the left of the implication and the 0 of A on the right. Students can miss that these are different zeros, and the same happens in the kernel definition {a : h(a) = 0}.
- ch 7 [low] Section 1, examples of sub-Boolean algebras: The claim 'For any nonempty X, {∅, X} is a sub-Boolean algebra of P(X)' leaves out X = ∅. For X = ∅, P(X) = {∅} and {∅} is itself a (one-element) sub-Boolean algebra, so the word 'nonempty' suggests a restriction that does not exist.
