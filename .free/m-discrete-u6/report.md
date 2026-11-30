# m-discrete-u6: free-model run

- Book: `books/common/m-discrete/m-discrete-u6.html`
- Status: ok
- Model calls so far: 28 (102,437 tokens in, 207,952 out), 5.5 minutes

## Checker

```
m-discrete-u6.html: 9 chapters, 16078 words, 10 figures, 162 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [high] Section 3, n-cube Qn bullet: The exponents are missing: '2n vertices, n2n−1 edges' reads as 2×n vertices and n·(2n−1) edges, which is wrong. The n-cube has 2ⁿ vertices and n·2ⁿ⁻¹ edges.
- ch 1 [low] Section 1, subgraph definition: 'A subgraph takes a subset of vertices and a subset of edges' leaves out the condition that every chosen edge must have both its ends in the chosen vertex set; a student may pick any edge subset.
- ch 2 [high] Section 3 (graph operations), join example: The example says: G is two isolated vertices a,b and H is one isolated vertex c, so G+H is K₃. This is false. The join adds only the edges ac and bc; the edge ab is not there because G has no edge. So G+H is the path a–c–b (P₃), not a triangle.
- ch 2 [high] Figure (adjacency matrix of C₄): The marks highlight columns 1 and 3 of row 1, but those cells hold 0. The two 1s of row 1 are in columns 2 and 4, as the caption and the aria text themselves say.
- ch 2 [high] Section 3, last paragraph: It says an adjacency list or edge list handles union and join in O(V+E). That is wrong for the join: the join contains |V(G)|×|V(H)| new edges, so any representation must spend at least that much time and space.
- ch 2 [low] Section 3, complement sentence: The complement bar is missing: 'The complement G has the same vertices as G' reads as if G were compared with itself, and the symbol used for the complement is never defined.
- ch 2 [low] Section 1, degree formula: The row-sum formula deg(vᵢ) = Σⱼ A[i][j] is stated right after the multigraph definition of A, where a loop would count once in the row sum but twice in the degree. A student may apply it to a graph with loops and get the wrong degree.
- ch 3 [high] Section 1: The text says the walk A-B-A-B-D-E 'uses edge AB twice'. It actually traverses AB three times: A→B, B→A, A→B. The worked example correctly lists the edges as AB, BA, AB, BD, DE, so the two statements contradict each other and a student counting edges will be confused.
- ch 3 [low] Quiz Q4 and Q5: Both questions ask for exactly the answers already worked out in Worked example 1 (the walk A-B-A-B-D-E; the number of components and κ(G)=0), so they test copying the example rather than applying the ideas.
- ch 3 [low] Section 2: The claim that reachability is reflexive ('every vertex reaches itself') needs a walk of length 0 from a vertex to itself, but Section 1 never says that a single vertex with no edges counts as a walk. A careful student may object that no path joins v to v.
- ch 4 [low] Lead: The phrase 'the standard counterexample that killed the Königsberg bridge walk' is garbled. The Königsberg bridges are the starting example of the subject, not a counterexample, and nothing 'killed' the walk except the degree count itself. A student can misread this as saying Königsberg is a counterexample to a theorem.
- ch 4 [low] Section 2, Dirac and Ore formulas: Dirac's and Ore's theorems are stated for simple graphs, but the chapter never says so. Both statements fail for multigraphs: three vertices a, b, c with two parallel edges a-b and two parallel edges a-c give degrees 4, 2, 2, all at least n/2 = 1.5, yet b is adjacent only to a, so there is no Hamiltonian cycle.
- ch 4 [low] Quiz Q4: The answer 'Euler trail: yes, because the circuit is also a closed trail' is fine under this chapter's definition, but many courses define an Euler trail as an open trail, so a student may lose marks for writing 'yes' without comment.
- ch 4 [low] Worked example 1, answer line: The bracketed (0) and (1) next to 'no Euler circuit' and 'yes Euler trail' can be read as the number of odd-degree vertices, which contradicts the odd count of 2 given just before.
- ch 5 [high] Lead: The lead says the ceiling e ≤ 3v − 6 is why K₅ and K₃,₃ cannot be drawn flat. That is false for K₃,₃: it has v = 6, e = 9 and 9 ≤ 12, so it passes e ≤ 3v − 6. Section 2 and quiz Q6 later say exactly this, so the lead contradicts the body and would teach a wrong reason for K₃,₃ being non-planar.
- ch 5 [low] Section 3, definition of homeomorphic: "Two graphs are homeomorphic if each can be turned into the other by subdividing edges" is wrong as stated. Subdivision only adds vertices, so it can turn the smaller graph into the bigger one, never the reverse. The standard definition needs a common graph (or subdivision plus smoothing).
- ch 5 [low] Section 1, first sentence: "Draw a graph on a sheet without lifting edges over vertices" is vague; a student cannot tell what is being forbidden (edges passing through a vertex, edges crossing each other, edges leaving the sheet).
- ch 5 [low] Section 2, edge bound e ≤ 3v − 6: The derivation assumes the graph is connected (it substitutes f = 2 − v + e from the connected form of Euler's formula), but the result is then stated for every simple planar graph. The disconnected case is not argued.
- ch 6 [high] Quiz Q3: The odd-rim part of the answer is false: in a 3-colouring of an odd cycle no rim vertex sees all three colours on its two rim neighbours (the two neighbours of a vertex always differ, so at most two colours sit there). The stated reason for the hub needing a fourth colour is therefore wrong, even though the conclusion χ(Wₙ) = 4 for odd n is right.
- ch 6 [high] Beyond: The description of hypergraph colouring is wrong. In a hypergraph the vertices are coloured, and the condition is that no hyperedge is monochromatic; hyperedges are not coloured.
- ch 7 [low] Worked example 1, steps 2–6: The graph in the figure is undirected, but the steps only relax the forward arcs listed (AB, AC, CB, BD, CD, DE, CE). A student following the algorithm will also try the reverse arcs (for example, when B is settled, BA gives 3 + 4 = 7 > 0 and BC gives 3 + 1 = 4 > 2). These change nothing, but leaving them out makes the worked example look like it is running on a directed graph and can confuse a reader who is checking the undirected case by hand.
- ch 7 [low] Section 3, last paragraph: The sentence 'All-pairs methods are outside this unit' contradicts the Floyd–Warshall bullet three lines above in the same section, and the Beyond box then mentions Johnson's algorithm for all-pairs. A reader cannot tell whether all-pairs is in scope or not.
- ch 7 [low] Quiz Q2 answer: The phrase 'any later route must add a non-negative amount to a distance that is already no smaller' is garbled: 'no smaller' than what is not stated, so the key inequality dist[x] ≥ dist[u] never appears.
- ch 8 [high] Section 2, list of equivalent conditions: The condition 'every edge is a bridge' is not equivalent to being a tree. A forest with two components, for example two separate edges on four vertices, has every edge a bridge, yet it is disconnected and not a tree. So the claim that 'all these conditions mean exactly that the graph is a tree' is false for this bullet.
- ch 8 [high] Section 2, list of equivalent conditions: The condition 'adding any new edge between two existing vertices creates exactly one cycle' is vacuously true for complete graphs. K₃ has no missing edge to add, so the condition holds, but K₃ is not a tree. The equivalence fails.
- ch 8 [low] Section 3, first paragraph: 'A binary tree is the case m = 2: an internal vertex may have 0, 1 or 2 children' contradicts the definition just given, since an internal vertex has at least one child and so cannot have 0 children.
- ch 8 [low] Beyond: Cayley's formula is printed as 'nn−2' and the value as '42 = 16'. Read literally, 42 does not equal 16, and the exponent is lost in the formula.
- ch 8 [low] Figure caption and Section 1: The text defines the 'level' of a vertex, but the figure caption and the tree spec talk about 'depth'. Two words for one idea can confuse a reader on the phone.
- ch 9 [high] Worked example 1, steps 11 and 12 (Prim): The listed edges are said to be 'leaving' the current tree, but they include edges with both ends already inside the tree: step 11 lists AC (3) in the tree {A,B,C}, and step 12 lists AC (3) and CD (5) in the tree {A,B,C,D}. This contradicts Prim's rule as stated in Section 2 ('add the lightest edge leaving the current tree and reaching a new vertex'), and it makes the next sentence look wrong, because AC = 3 is lighter than the BD = 4 and CE = 6 that are actually added. A student following the text cannot see why the lightest listed edge is not chosen.
- ch 9 [high] Section 3: 'Any two of these imply the third for a subgraph on n vertices' is false for the pair (all n vertices appear) + (acyclic). A spanning forest with two components has all n vertices and no cycle but only n − 2 edges, not n − 1. So a student who checks only 'every vertex appears' and 'no cycle' will wrongly conclude the edge count must be n − 1.
- ch 9 [low] Quiz Q7: The answer 'Yes' is correct, but the reason given ('Either edge can be chosen as the lightest crossing edge; both choices can lead to spanning trees with the same total weight') suggests that two equal lightest edges across a cut always give two MSTs. They need not: a triangle with weights 1, 1 and 5 has two weight-1 edges across the cut at the middle vertex, yet both sit in the same unique MST.
