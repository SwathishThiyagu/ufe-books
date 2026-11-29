# ce-steel-u2: free-model run

- Book: `books/civil/ce-steel/ce-steel-u2.html`
- Status: ok
- Model calls so far: 30 (108,518 tokens in, 258,915 out), 6.1 minutes

## Checker

```
ce-steel-u2.html: 8 chapters, 13663 words, 9 figures, 141 KB
OK
```

## For the reviewer

- chapter 2: the figure cannot be drawn: tree is too wide (5 leaves); use fewer leaves or shorter labels

## Reviewer notes (after any revision)

- ch 1 [low] Section 1: Bolt types, turned and fitted bolt entries: The two definitions overlap almost completely: both are described as a machined shank in a hole that fits it. Many Indian textbooks group them as one type, 'turned and fitted bolts', so a student will not see what separates them.
- ch 1 [low] Section 3: bullet on friction, and the sentence on turned/fitted bolts: Two statements need tightening. 'Initial tightening and slight interference carry a small load' is misleading: a black bolt sits in a clearance hole, so there is no interference, only whatever mild clamping the tightening gives. Later, 'a turned or fitted bolt reduces slip but does not remove clearance fully' contradicts the Section 1 definition of a fitted bolt that 'fits tightly'.
- ch 1 [low] Section 1 and Section 3: HSFG bolts described as 'not bearing bolts': This is an overstatement. HSFG bolts are usually designed as friction (slip-critical) joints for the service load, but codes also allow them to be designed and checked as bearing-type joints. The Beyond box later mentions this split, so the body reads as a contradiction.
- ch 2 [high] Section 4 (and quiz Q7 answer): Thickening the plate is listed as a way to raise joint efficiency. This is wrong. For a plate-governed joint the net-section efficiency is A_n/A_g = (b − n·d)/b, which does not contain the thickness at all. If the bolts govern instead, thickening the plate raises T_plate while T_joint stays fixed, so the efficiency falls. Thickening never raises efficiency.
- ch 2 [high] Section 3, paragraph after the formula: 'A stagger larger than the gauge is not allowed' is not a rule in IS 800 or in the standard textbooks. The zig-zag chain is simply one of the chains to be checked; it governs whenever it gives the smallest A_n. The chapter's own quiz Q5 uses p = 60 mm with g = 50 mm and treats it as valid, so the rule contradicts the chapter itself.
- ch 2 [low] Section 1, plate bearing paragraph: 'Bearing stress is the load divided by bolt diameter times plate thickness' reads as (P ÷ d) × t. A student can misread the denominator. Bearing capacity also depends on plate thickness and plate ultimate strength, so the next sentence 'The first two modes are set by the bolt' is too strong for bearing.
- ch 2 [low] Section 2 table, edge distance row: The table says a small edge distance makes 'the plate split at the edge'. Section 1 defines splitting as a separate mode (a large bolt in a thin plate splitting the plate ahead of the hole). The same word is used for two different things and the student will mix them up.
- ch 2 [low] Section 2 table, gauge row: 'Net width shrinks' is the wrong direction. A smaller gauge means a larger p²/(4g) credit, so the net area of a staggered chain actually rises. The real reasons for a minimum gauge are clashing spanners, washers and bolt heads, and too small a ligament between lines.
- ch 2 [low] Figure caption and tree: Block shear is marked in colour as a plate mode that 'usually controls when plates are thin or holes are many'. Block shear is controlled by a short end distance or an unbalanced bolt group (one line much shorter than the other), not by thin plates and many holes. The tree also lists five modes while the text lists six, so the caption 'The ways a bolted joint gives way' over-claims.
- ch 2 [low] Quiz Q7: The geometry and the number do not match. Six holes in one line across a 120 mm wide plate cannot exist — six 22 mm holes alone need 132 mm, before any pitch or edge distance — and such a chain would give a negative net area, never 62 per cent.
- ch 3 [high] Section 2, tension formula: The explanation of the 0.9 factor is wrong: it says the 0.9 'allows for the reduced threaded area', but the threaded area is already allowed for in A_nb. A student will double-count the thread effect and state the wrong reason in the exam.
- ch 3 [low] Section 2, last paragraph: 'which is a small bonus' understates the effect and contradicts the exam trap, which correctly puts the same change at about 28 per cent (1/0.78).
- ch 3 [low] Section 1, last bullet: min(T_db, V_dpb) mixes a tension strength with a bearing strength as if they were alternative failure modes for the same load. They are not: tension and shear acting together need an interaction check, not a minimum.
- ch 3 [low] Worked example 1, step 4: The pitch term p/(3d₀) − 0.25 disappears from k_b without a word, so a student may think it is always dropped.
- ch 4 [high] Worked example 1, step 3: Step 3 reads "T = 62 kN db = 70.6 kN". "db" is a garbled character (a lost "<") and the line is meaningless as printed; a student cannot tell whether 62 kN is being compared with, equal to, or substituted into 70.6 kN.
- ch 4 [low] Section 1, grade explanation: "the second 8 fixes the yield strength" does not say how the second digit works, while the next sentence for grade 10.9 does give the yield value (900 MPa). The 8.8 case is left half-finished, so the two sentences do not match.
- ch 4 [low] Worked example 1 and Figure: The bracket is called an HSFG bracket, and HSFG bolts are grade 8.8 or 10.9, but the stated design tensile strength of 70.6 kN for an M20 bolt is the value for a grade 4.6 bolt. For an M20 grade 8.8 bolt the design tensile strength by the usual 0.9 fub Anb / γmb rule is about 141 kN. A student will carry away a wrong link between HSFG grade and tension capacity.
- ch 4 [low] Exam traps, last trap: "Proof load is an installation tension" contradicts Section 1, where the proof load is defined as the largest tension the bolt takes without permanent stretch (a property of the bolt, not an installation value).
- ch 5 [low] Lead: The lead states flatly that 'In a butt weld the throat is the plate thickness'. That is true only for a full-penetration weld, and a student skimming the lead will carry the wrong rule into a partial-penetration problem.
- ch 5 [low] Figure: The tree shows only three butt weld types (Square, V, U), but Section 1 and Quiz Q1 list four, including the J groove. The figure contradicts the text.
- ch 5 [low] Section 2 and Worked example 1: The rule for how much shorter the effective length is gets no number. Students are told to 'use the effective length' but are not told the usual end allowance, so they cannot apply it in a numerical problem.
- ch 5 [low] Section 1 and Section 2: Symbols are written two ways: 'tt' in the running text but t<sub>t</sub> in the formula; 'Leff' in the text but not subscripted consistently. Second-language readers lose track of which symbol is which.
- ch 6 [low] Section 2, formula line: It says f_u is the ultimate tensile strength 'of the connected plate', but a weld joins two plates. When the two plates have different grades, a student does not know which f_u to use.
- ch 6 [low] Section 3, table: The thickness bands share their end values ('Up to 10' and '10 to 20', and similarly at 20, 32, 50), so a plate of exactly 10 mm, 20 mm, 32 mm or 50 mm falls in two rows.
- ch 6 [low] Section 3, after the R_butt formula: The butt-weld case is shown only for tension/compression (f_y/γ_m0). A butt weld can also be loaded in shear along the weld, and no stress value is given for that case.
- ch 6 [low] Exam traps, second bullet: 'Overstates capacity by 1/0.707 ≈ 1.414' can be read as 141% too high, which contradicts the 41% given in Q4.
- ch 6 [low] Section 1, effective length: No minimum is given for effective length. The code does not allow very short welds, and the crater-correction rule can make L_e small or negative without the reader noticing.
- ch 7 [high] Section 3 and Quiz Q5: The formula I_x = Σ L y² (and I_y = Σ L x²) is only exact for weld elements that run parallel to that axis, where every point of the element is at the same distance. For an element perpendicular to the axis it is wrong: a vertical weld of length L whose centroid lies on the x-axis would give I_x = 200 × 0² = 0, while the true value is L³/12. A student sizing a bracket with two vertical side welds would grossly underestimate I_p and get too small a weld.
- ch 7 [low] Section 3, last bullet before the table: "Add q_d and q_t as vectors at the point farthest from the centroid" is a rule of thumb, not a rule. The critical point is the one where the resultant is largest, which is usually but not always the farthest point; the section on bolt groups states the correct idea (largest resultant) but the weld section states a different one.
- ch 8 [high] Section 1, third paragraph: The stiffness comparison is stated backwards. The rigid/pin thresholds are fractions of EI/L, so a short beam (large EI/L) has a high threshold: a joint must be very stiff to be called rigid. A long beam (small EI/L) is easy to classify as rigid. So a joint that is rigid for a short beam is certainly rigid for a long beam, not the reverse.
- ch 8 [high] Quiz Q4, answer: The answer says the shear acts 'offset from the column face and from the group centroid'. The bolt line passes through the centroid of a single vertical line of bolts, so there is no offset from the centroid. The eccentricity is measured from the support line (column face or weld line) to the bolt line, and the in-plane moment is V × e.
- ch 8 [low] Worked example 1 and quiz Q5: The design tension 70.6 kN and design shear 45 kN are quoted without the bolt grade. Those values belong to an M20 class 4.6 bolt in single shear; an M20 class 8.8 bolt would be far stronger, so a student cannot check or reuse the numbers.
- ch 8 [low] Section 2, checks list: The list repeats 'bearing': 'bolt shear and bearing in the web and plate; bearing and tear-out of plate and web'. The second bearing is not a separate item and the reader cannot tell which check is which.
