# me-tom-u1: free-model run

- Book: `books/mech/me-tom/me-tom-u1.html`
- Status: ok
- Model calls so far: 30 (102,196 tokens in, 230,565 out), 6.7 minutes

## Checker

```
me-tom-u1.html: 7 chapters, 12339 words, 8 figures, 128 KB
OK
```

## For the reviewer

- chapter 4: the figure cannot be drawn: note "double-rocker" runs off the right edge; shorten it
- chapter 5: the figure cannot be drawn: tree is too wide (6 leaves); use fewer leaves or shorter labels
- chapter 4: the figure could not be drawn; a plain box diagram stands in for it
- chapter 5: the figure could not be drawn; a plain box diagram stands in for it

## Reviewer notes (after any revision)

- ch 1 [high] Quiz Q7: The joint counts given cannot exist. A joint is counted on both links it joins, so the joint counts of all links must add to an even number (2 × number of joints). Here 2 + 2 + 3 + 2 = 9, which is odd, so no chain has these four links. A student who checks the arithmetic finds an impossible mechanism, and the stated answer (3 binary, 1 ternary) looks correct only because the inconsistency is hidden.
- ch 1 [low] Exam traps, fourth bullet: "If the joints are locked and no relative motion is possible, it is a structure" gives the wrong reason. A truss has free pin joints, not locked ones; it is a structure because the triangulated geometry leaves zero mobility, so no link can move even though the pins turn freely.
- ch 1 [low] Beyond: "A six-axis arm is a chain of revolute and prismatic pairs" suggests industrial six-axis arms mix both pair types. The common six-axis manipulator is six revolute pairs in series; prismatic pairs appear in other robot forms such as Cartesian and gantry robots.
- ch 2 [high] Section 3 (Loops and isomers): The isomer example is wrong. A closed chain of four links and four revolute joints can only be wired one way: a single four-link loop. Writing the joints as A-B-C-D and as A-B-D-C is only a relabelling of the same links, so the motion is identical, not different. Kinematic isomers cannot exist at four links; the smallest case needs six links.
- ch 2 [low] Section 3 formula box: The note 'Valid for a connected planar chain' is narrower than the truth and may mislead students into thinking the loop count fails for spatial chains. N = J − L + 1 is a count of independent loops in the connection graph, and it holds for any connected chain, planar or spatial; planarity only matters for mobility, not for loop counting.
- ch 3 [high] Section 2, the reading of M: The line reads 'M  0: a mechanism that can move.' The relation sign has dropped out, so the statement is incomplete and a student cannot tell which mobility values make a mechanism. As printed it also contradicts the earlier 'M = 0: a structure'.
- ch 3 [high] Exam traps, last bullet: The bullet says counting a welded joint as a pair (with redundant constraints) 'lowers M falsely'. For the welded joint this is backwards. Welding two links into one removes one link and one pair, so M falls by 1 (3(−1) − 2(−1)); a student who wrongly counts the weld as a revolute adds one link and one pair and so gets M one too high, not too low. Only the redundant-constraint part lowers M.
- ch 3 [low] Exam traps, third bullet: The wording 'Counting a higher pair as 2J instead of H' is hard to read; 2J already includes all lower pairs, so the student cannot see what is being overstated.
- ch 3 [low] Section 2, reading M = 2: The example 'a roller follower if the roller spin is counted' sits next to the earlier claim that the formula assumes no passive DOF. A student may not see that the formula does count the roller spin, and that the caution is to subtract it when the question wants the useful mobility.
- ch 4 [high] Section 1, the sentence after the formula box: The inequality symbol has dropped out: the text reads "If s + l  p + q, no link can rotate fully", with a blank where the symbol should be. A student cannot tell which case is being described, and as printed the sentence repeats the Grashof condition instead of stating the non-Grashof one.
- ch 4 [low] Figure (decision tree), root node: The root test is written "s+l ≤ p+q ?", so the equality case falls into the "Yes" branch and is labelled crank-rocker / double-crank. This contradicts Section 1 and Section 3, which say equality is the change-point case and must not be named as an ordinary Grashof inversion.
- ch 4 [low] Section 2, last paragraph of the section and Section 3 reference to 1.7: Cross-references to other chapters (1.5, 1.7) are given as plain numbers, so on a phone the reader cannot jump to them as intended for this book.
- ch 5 [low] Section 3, table row 'Connecting rod | Oscillating-cylinder engine': The note says the cylinder rocks 'while the piston moves'. In this inversion the connecting rod is the fixed link and the piston is rigidly attached to it, so the piston is stationary with respect to the ground; what moves is the cylinder, which oscillates on its trunnion and slides over the piston. The wording makes a grounded part look like a moving part.
- ch 5 [low] Figure (tree) and its aria text: The four-bar branch shows only two cases, 'Fix shortest' and 'Fix other', with the note 'crank-rocker/rocker'. Section 2 gives three distinct cases. A student cannot tell from the figure that fixing the link opposite the shortest gives a double-rocker, while fixing a link next to the shortest gives a crank-rocker.
- ch 5 [low] Section 3, closing sentences: 'Some syllabi call them first, second, third and fourth inversions' does not say which name goes with which number, so the reader cannot map the numbering onto the table.
- ch 6 [high] Section 1, Peaucellier–Lipkin cell: The chapter says the cell has 'eight links'. The Peaucellier–Lipkin cell is a six-link mechanism: four equal links forming the rhombus plus two links tying the two opposite corners of the rhombus to the fixed pivot. A student who counts eight links in the exam gets it wrong.
- ch 6 [low] Exam traps, fifth bullet: The trap says 'only a double joint with 90° phasing does' give uniform output. Phasing alone is not enough; the two shaft angles must also be equal and in one plane. As written a student may believe 90° phasing by itself guarantees constant speed.
