# ee-psys-u1: free-model run

- Book: `books/eee/ee-psys/ee-psys-u1.html`
- Status: ok
- Model calls so far: 25 (91,814 tokens in, 230,171 out), 6.4 minutes

## Checker

```
ee-psys-u1.html: 6 chapters, 11943 words, 7 figures, 123 KB
OK
```

## For the reviewer

- chapter 3: the figure cannot be drawn: tree label "Short / medium / long" is too long; shorten it
- chapter 3: the figure could not be drawn; a plain box diagram stands in for it

## Reviewer notes (after any revision)

- ch 1 [high] Section 2 (bus definition), Section 3 (second bullet), Worked example step 2, Quiz Q5: The chapter defines a bus as "a junction where two or more elements meet" and tells the student to "mark each junction where two or more elements meet as a bus and give it a number". By that rule the generator terminal (generator + T1 meet) and the 33 kV load terminal (T2 + load meet) are buses and must be numbered. But worked example step 2 and Q5 say they are "labelled by their elements, not as these two buses". The rule and the example contradict each other, and a load-flow study needs a bus at the generator terminal and at the load, so the example teaches a model that cannot be solved later.
- ch 1 [low] Exam traps, first trap: "Three lines make it a wiring diagram" is loose wording; the standard name for a drawing that shows all three phases is a three-line diagram.
- ch 1 [low] Section 2, symbols: "A transformer is two circles touching" is not the usual drawing; textbooks draw the two circles overlapping, and a student who draws them merely touching may be marked down.
- ch 2 [high] Exam traps, trap 4: The trap says that with per-phase bases 'Z_base is the same, I_base is not'. This is false. S_base,1φ/V_base,LN = (S_base,3φ/3)/(V_base,LL/√3) = S_base,3φ/(√3 V_base,LL), which is exactly the three-phase line-current base. So the per-phase base current and the three-phase base current are the same number, just as Z_base is. The sentence would teach students that the two current bases differ.
- ch 2 [low] Figure: The caption says I_base and Z_base both come from the same two base choices, but the edge list has only v→i, so the figure shows I_base depending on V_base alone. S_base also feeds I_base.
- ch 3 [high] Section 1 (generator reactance choice) and worked example framing: The timing of the reactances is stated in the wrong order. The text says 'for a fault just after a disturbance use the transient reactance Xd′', but the current in the first few cycles after a fault is set by the subtransient reactance Xd″; Xd′ applies only after the damper-winding currents have decayed. A student reading this will use Xd′ for the initial fault current.
- ch 3 [low] Section 1, first paragraph, and Exam traps (trap 1): 'For load flow use Xd' is loose. In a load flow the generator is entered as a PV bus that injects P and holds |V|; no reactance is needed at all. The internal emf E behind Xd appears only when you draw a reactance diagram for fault, stability or steady-state-limit work.
- ch 3 [low] Section 3, last paragraph: 'If a bus is PV or slack, its P or V is held instead' is wrong in detail. A PV bus holds both P and |V| (and solves for Q and angle). A slack bus holds |V| and angle δ (and solves for P and Q). 'P or V' suggests only one quantity is fixed at each.
- ch 3 [low] Quiz Q1 answer: 'Xd′ is the transient reactance during the first period after a disturbance' clashes with the subtransient reactance, which is what governs the first period. The transient period starts after the damper currents have decayed.
- ch 4 [high] Quiz Q5: The premise and answer are wrong. Multiplying the full incidence matrix by a diagonal branch-admittance matrix does not produce a matrix with a zero reference row or column. In the 4-bus example the full product is singular and has rank n−1, and its rows and columns sum to zero, but no row is zero.
- ch 4 [low] Section 3: The sentence 'To show all n buses, add the reference row and column back' can be read as appending a zero row and column. The reference row and column must carry the reference bus self-admittance and the negative branch admittances to the other buses.
- ch 5 [high] Section 1 and Section 2; worked example; Quiz Q4: The reference handling is inconsistent. Section 1 says there is one reference bus, and Section 2 says the reference is not a row or column of Ybus. But the worked example forms a 3×3 Ybus for a 3-bus network and includes all three buses. Standard Ybus is n×n for all n buses; the ground/datum is the reference node and is not a bus. A slack/reference bus chosen for load flow is still included in Ybus. Quiz Q4 also says 'until a reference ... is added', which can wrongly suggest adding a reference row/column.
- ch 5 [high] Section 3 (Singularity): 'a grounded transformer neutral gives the reference path' is not true for the positive-sequence Ybus used in load flow. A transformer neutral ground affects zero-sequence; it does not add a positive-sequence shunt to reference. A grounding transformer is different.
- ch 5 [low] Section 2 (line charging): The chapter says a line's shunt charging is an admittance to reference but does not say to split the total line charging between the two ends. In the standard π model, half goes to each bus. A student may add the whole charging admittance at one bus.
- ch 5 [low] Section 3 (tap sentence) and Exam traps: The off-nominal tap is described as changing 'the branch's equivalent admittance' and putting it into the same diagonal and off-diagonal positions. For a real tap t on side i, the four cells are not one admittance: Yii += y/t², Yjj += y, and Yij = Yji = −y/t. The wording can make students put y/t in all four cells.
- ch 6 [high] Exam traps, third bullet: The trap says reversing the order of v, or dropping the factor 2 in 2Zpq, flips the correction. Neither is true. v is column p minus column q, so swapping p and q gives −v, and (−v)(−v)ᵀ = v vᵀ: the correction is unchanged. Dropping the 2 makes the denominator larger, so the correction gets smaller, not reversed in sign; it only changes magnitude, never the direction of the update.
- ch 6 [low] Section 3, "Off-diagonal entries are shared-path terms and may be positive or negative": For a network of ordinary passive branches with no mutual coupling, the reduced Ybus is a symmetric nonsingular M-matrix, so every entry of its inverse Zbus is non-negative; off-diagonals do not come out negative in that case. Negative transfer impedances need mutual coupling or phase-shifting elements, which the same sentence has just excluded.
- ch 6 [low] Section 1, first formula line: "Zbus = Ybus−1" renders the inverse as a minus one, so it reads like a subtraction. The quiz answer (Q1) uses the proper superscript, so the two do not match.
