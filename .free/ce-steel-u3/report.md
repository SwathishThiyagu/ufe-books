# ce-steel-u3: free-model run

- Book: `books/civil/ce-steel/ce-steel-u3.html`
- Status: ok
- Model calls so far: 16 (54,116 tokens in, 132,076 out), 6.2 minutes

## Checker

```
ce-steel-u3.html: 4 chapters, 8665 words, 5 figures, 88 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [high] Section 1: The sentence 'Diagonals sloping down toward the supports are also ties' is wrong as a general rule. In a Pratt truss the diagonals slope down toward the centre and are in tension, but in a Howe truss the diagonals slope down toward the supports and are in compression. A student will apply the stated rule and get the sign of the force wrong.
- ch 1 [high] Section 3: 'Two angles forming a tee is used when the plate is inside the angle legs and the pair is bolted through the outstanding legs' describes an impossible connection. The outstanding legs are the free legs that carry no bolts; in a tee pair the two angles sit back-to-back with their connected legs together and the gusset plate sandwiched between those legs, and the bolts pass through leg, plate, leg.
- ch 1 [low] Section 3: 'A thick leg ... wastes steel near the centroid' is loose. Under pure axial pull the stress is uniform, so area near the centroid carries its full share of the force. The real reasons for going to a built-up member are that thin elements give a larger net area at the holes, bolt better, and stay stiff if the force reverses.
- ch 1 [low] Section 1 and Exam traps (trap 1): The text says slenderness does not reduce the strength of a tie, which is true, but it never says that codes still put an upper limit on slenderness of tension members. A student may read this as 'no slenderness limit exists'.
- ch 2 [low] Section 3, net area step: The rule 'hole diameter dh = db + 2 mm' is stated as universal for ordinary bolts. Standard practice (and IS 800) makes the oversize 2 mm only for bolts up to 24 mm diameter; larger bolts use a 3 mm oversize. A student sizing an M30 bolt would deduct too little.
- ch 2 [low] Section 2 and Exam traps: Tdb2 is called 'the upper limit'. In the worked example Tdb2 (528.4 kN) is smaller than Tdb1 (531.4 kN) and governs, so the word 'upper' contradicts the very example a student has just read. The operative rule (take the smaller) is right, but the label misleads.
- ch 3 [high] Worked example 1, Section 1 formula data, figure spec, Quiz Q6: The numbers cannot belong to an ISA 75×75×8. A1 is the net area of the connected leg and A2 is the gross area of the outstanding leg, so A1 + A2 must be less than the gross area of the whole angle. The gross area of an ISA 75×75×8 is roughly 1.1 × 10³ mm², yet the example uses A1 + A2 = 560 + 600 = 1160 mm², which is more than the whole section. The net connected leg alone cannot be 560 mm² for a 75 mm leg of 8 mm thickness with a bolt hole.
- ch 3 [low] Section 1 formula: Written as A_eff = A1 + A2 × 3A1 / (3A1 + A2), the lag factor is buried inside the expression and students may mis-group the terms when the lag factor is what the whole topic is about.
- ch 4 [low] Worked example 1, step 6: Step 6 says the bolts 'need an end distance of at least 2 × 22 = 44 mm'. No code rule sets 2d0 as the minimum. IS 800 minimum edge distance is 1.5 d0 = 33 mm for sheared edges and 1.25 d0 = 27.5 mm for rolled edges, and a student will wrongly write 2d0 as the code minimum.
- ch 4 [low] Section 2 (bolt strength bullet) and Worked example 1, step 1: The chapter never says that a bolt through two cover plates and the tie has two shear planes. The given 45 kN is a single-shear value for a 20 mm bolt, so read literally the example uses only half the bolt's shear capacity and gets 7 bolts where fewer are needed.
- ch 4 [low] Quiz Q1 answer, against Worked example 1: Q1 says a splice 'must develop the design strength of the member', but the example sizes the splice for the applied 300 kN, which is below the member's design strength. A student cannot tell whether to design for the applied force or for the member's full strength.
- ch 4 [low] Section 1, first bullet/paragraph: 'A rolled plate or angle comes in a fixed length, often 12 m' is misleading for plates; plate stock lengths are commonly around 6 m, and 12 m is more typical of long rolled sections.
