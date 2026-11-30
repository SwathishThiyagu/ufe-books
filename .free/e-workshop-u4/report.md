# e-workshop-u4: free-model run

- Book: `books/common/e-workshop/e-workshop-u4.html`
- Status: ok
- Model calls so far: 18 (57,086 tokens in, 150,126 out), 6.1 minutes

## Checker

```
e-workshop-u4.html: 5 chapters, 9216 words, 6 figures, 100 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [high] Section 2, Thread cutting bullet: The bullet says the lead screw 'turns with the spindle, so the carriage advances by one thread pitch per revolution'. As written, a student will conclude that the thread pitch equals the lead-screw pitch. In a centre lathe the lead screw has its own fixed pitch (for example 6 mm) and the carriage advances by the pitch of the lead screw per lead-screw turn. The pitch of the thread being cut is set by the change-gear (gear train) ratio between spindle and lead screw.
- ch 1 [low] Section 1, Between centres: 'driven by a dog (a clamp that turns the work)' is loose. The dog is a carrier clamped to the work; it is turned by a pin on the driving plate or faceplate, and that pin is what transmits the spindle motion.
- ch 2 [low] Worked example 1 and figure: The pass length is taken as the job length only (200 mm), although Section 3 itself says approach and overtravel must be added for a full cut. A 100 mm face mill cutting a 200 mm job must enter and leave the job, so the real table travel is about 200 + 50 + overtravel, and the real time is roughly 2.5 min, not 1.96 min.
- ch 2 [low] Section 1: 'Arbor' and 'side-and-face cutter' are used without being defined, and a first-time reader cannot picture them.
- ch 2 [low] Lead: 'The calculation is the same as turning' can mislead, because turning feed is per revolution and milling feed is per tooth. A student may carry the turning habit straight into milling.
- ch 2 [low] Quiz Q5: The answer 6 2/3 turns is correct arithmetic, but on a real dividing head a fraction of a turn is set with an index plate hole circle, and the answer stops before that step.
- ch 2 [low] Figure: The node notes give 'z = 8, fz = 0.1' with no units, and the feed 102 mm/min comes from the unrounded speed 127.32 rpm, not the 127 rpm shown in the previous box.
- ch 3 [low] Section 1, part list bullet 'Cross rail and table': The bullet says the cross rail and table together support the work and provide the sideways feed. The cross rail supports the table, not the work directly. The bullet also combines two parts that quiz Q1 treats as separate.
- ch 3 [low] Section 2, paragraph 2: The text says 'Three settings control the output' and lists stroke length, ram speed and feed, then immediately adds depth of cut as a fourth setting. A student may wonder whether depth of cut is one of the three.
- ch 3 [low] Section 2, paragraph 2: 'A deeper surface may need more than one pass' is loose wording. It is the depth of cut that may need more than one pass, not the surface itself, and 'deeper' is not defined.
- ch 3 [low] Figure, node d: The node label 'Table feed 0.5 mm' omits the per-stroke unit, so a student may read it as a total table movement rather than the feed per stroke.
- ch 3 [low] Quiz Q1: The answer lists five parts but leaves out the column and base, which are principal parts of a shaper, and counts the clapper box as a separate main part although it is part of the tool head. The question's fixed 'five' is arbitrary.
- ch 4 [low] Section 1, paragraph 2: "The wheel must be harder than the work but not so hard that worn grits stay in place" mixes two different things. Hardness of the abrasive grain and hardness of the wheel (bond grade, defined later in Section 2 as A soft to Z hard) are different. A student can read this as 'choose a hard grade for hard work', which is the opposite of correct practice and clashes with the glazing point made in Q7.
- ch 4 [low] Section 3, first sentence: "Surface grinding holds the work on a magnetic chuck" is stated as if it always applies. A magnetic chuck grips only ferrous work; non-ferrous and non-magnetic parts need a vice, clamps or a fixture.
- ch 5 [low] Section 2 (also quiz Q2 answer): The text says a form milling cutter is correct for only one module and one tooth count. In real shop practice cutters come in numbered sets of about eight per module, and each cutter in the set is made for a range of tooth counts, so it is only approximately right inside that range. As written, a student may think a cutter exists for every single tooth number.
- ch 5 [low] Section 1: 'Two gears mesh only if their modules are equal' is incomplete: the pressure angles must also be equal (and the teeth of standard proportions). A student could take module equality as the only condition.
- ch 5 [low] Exam traps, first bullet: The chapter defines the tooth count as z everywhere, but this trap suddenly writes 40/N. Mixing symbols in the one place where students are being warned about a formula slip adds confusion.
- ch 5 [low] Section 2, first sentence: 'Forming makes the tooth space by pushing or casting a tool of the same shape into the blank' does not describe casting correctly. In casting nothing is pushed into the blank; the molten metal takes the shape of the mould cavity.
- ch 5 [low] Figure 'Gear indexing': The last edge is drawn from the pitch-diameter node (d = 120 mm) to the index node, labelled 40/40. The indexing depends on the tooth count z, not on the pitch diameter, so the flow teaches the wrong dependency.
