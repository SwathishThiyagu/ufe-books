# m-discrete-u2: free-model run

- Book: `books/common/m-discrete/m-discrete-u2.html`
- Status: ok
- Model calls so far: 25 (90,354 tokens in, 217,950 out), 5.2 minutes

## Checker

```
m-discrete-u2.html: 7 chapters, 13175 words, 8 figures, 129 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [high] Exam traps, fourth bullet (power set trap): The trap picks |A| = 4, where the wrong formula |A|² and the right formula 2^|A| give the same number, 16. So the sentence 'For |A| = 4 the power set has 16 elements, not 8 or 16 by squaring' contradicts itself and teaches nothing; a student cannot see which value is wrong.
- ch 2 [high] Section 1: The sentence 'A relation is not a function' is false. Functions are special relations; only a general relation need not be a function.
- ch 2 [high] Section 3: The statement 'A path ai→ak→aj of length two forces the transitive edge ai→aj' is false unless R is transitive. In an arbitrary digraph, a length-two path need not have the shortcut edge.
- ch 2 [low] Section 2 and Exam traps: The condition for being both symmetric and antisymmetric is stated as 'no pair a≠b appears in both directions.' That is only a necessary condition and can suggest one-way off-diagonal pairs are allowed. For both properties, no off-diagonal pair can appear at all.
- ch 3 [low] Section 3 invariant and Quiz Q4 answer: The invariant is stated as 'M[i,j]=1 exactly when there is a path from i to j whose intermediate vertices lie in {1,...,k}'. The 'exactly when' fails when i = j: the empty path from i to i has no intermediate vertices, so it satisfies the condition even though M[i,i] is still 0 when R has no cycle through i. For example, R={(1,2)} on {1,2} leaves M[1,1]=0 after k=2.
- ch 3 [low] Section 2, transitive closure formula: It says the closure is the OR of powers 1 through n but never says why powers above n are not needed, so the bound n looks arbitrary next to the earlier bound n² on the number of pairs.
- ch 3 [low] Figure spec: The marks keys look 0-based while show_index is true and index_from is 1, so the drawn column labels run 1 to 4. If marks are keyed by those labels, the highlights fall on the old 1s (column 2 in the k=2 row, column 3 in the k=3 rows) and on a 0 cell in the k=0 row, contradicting the caption, which says the new 1s are at column 3 after k=2 and column 4 after k=3.
- ch 3 [low] Section 3, last sentence before Exam traps: 'See Unit 6, Shortest path algorithms' is a plain cross-reference; house style wants cross-chapter pointers as links so the reader can jump to them on a phone.
- ch 4 [low] Section 2: The text announces 'Four facts follow in one line each', but eight bullets follow: the last four are steps of an algorithm for building classes, with no heading to separate them from the facts. A student reading straight through will think 'Check the three properties; if one fails, stop' is a fourth-style fact about classes.
- ch 4 [low] Section 2, 'Equal or disjoint' bullet: The inference as written is not valid: from 'a R c and b R c' you cannot conclude 'a R b' without first swapping b R c. The symmetry step is silently skipped, so the one-line proof is wrong as printed.
- ch 4 [low] Beyond: The claim that 'equal hashes are an equivalence class on strings' overstates it. Two different strings can share a hash (a collision), so hash equality is an equivalence relation that is coarser than string equality, not the same as it. Deduplication must confirm a full string comparison inside a bucket.
- ch 4 [low] Beyond: 'The classes of a subgroup carry a group structure of their own' is not true for every subgroup: the cosets form a group only when the subgroup is normal.
- ch 5 [low] Lead: The sentence 'A partial order ranks elements so that some pairs are comparable and others are not' reads as a definition, but a partial order need not have any incomparable pair — a total order is also a partial order. A student may take incomparability as required.
- ch 5 [low] Section 2, Hasse diagram definition: 'A Hasse diagram is the directed graph of cover relations' clashes with the standard picture, which is an undirected drawing with the upward convention. Calling it a directed graph before explaining the convention can confuse students about whether edges carry arrows.
- ch 5 [low] Quiz Q4 answer: The last clause says 'so two distinct maxima cannot both exist', which contradicts the hypothesis that the poset has two maximal elements. The intended point is that a greatest element would have to equal every maximal element.
- ch 6 [high] Lead: "Injective, surjective and bijective are three ways of asking how well the inputs cover the outputs" is wrong for injectivity. Injectivity is about distinct inputs giving distinct outputs; it does not look at the codomain at all. This contradicts the chapter's own Quiz Q2 answer ("injectivity... never looks at B") and pushes students towards the classic mistake of judging injectivity by counting outputs.
- ch 6 [low] Figure caption: "The next section names this a bijection" is confusing: the section before the figure already defined bijection, and the next block is a worked example, not a section.
- ch 6 [low] Beyond: "that is the inverse of 2.7" is unclear and literally false; decryption is an inverse function, not the inverse of a chapter.
- ch 7 [high] Section 1 (also Quiz Q1 answer): The chapter says 'The codomain of f must equal the domain of g, or the second step has no input.' Equality is too strong. The composition g∘f is defined whenever the range of f is contained in the domain of g, i.e. range(f) ⊆ domain(g). The codomain of f may be larger than the domain of g and the composition still works. Example: f: {1,2} → {1,2,3} with f(1)=1, f(2)=2, and g: {1,2} → {1,2}. Here codomain(f) = {1,2,3} ≠ {1,2} = domain(g), yet g∘f is defined. A student who writes the 'must equal' condition in an exam can lose marks.
- ch 7 [low] Worked example 1: All the numbers coincide: g⁻¹ = g, and g∘f = {(1,3),(2,2),(3,1)} is its own inverse, so (g∘f)⁻¹ and f⁻¹∘g⁻¹ both come out equal to g∘f itself. The check is correct but looks trivial, and a student may conclude that (g∘f)⁻¹ always equals g∘f, or that the order of the inverses never matters.
- ch 7 [low] Exam traps, last bullet: The sentence 'Writing (a,b) as (a,b) again is not the inverse' is confusing; the error being warned against (forgetting to swap) is not actually shown.
- ch 7 [low] Quiz Q4: The question says f(x) = 2x+3 'on integers' and asks for f⁻¹, but as a map ℤ → ℤ this f is injective and not surjective (only odd values appear), so no inverse function ℤ → ℤ exists. The answer's phrase 'with y odd for integer outputs' hints at this but does not state the domain of the inverse.
- ch 7 [low] Exam traps, third bullet: 'One-way function' is cryptography jargon and is never defined in the chapter, so the bullet can puzzle a reader.
