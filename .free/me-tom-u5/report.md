# me-tom-u5: free-model run

- Book: `books/mech/me-tom/me-tom-u5.html`
- Status: ok
- Model calls so far: 23 (88,092 tokens in, 197,180 out), 5.0 minutes

## Checker

```
me-tom-u5.html: 6 chapters, 12911 words, 7 figures, 125 KB
OK
```

## For the reviewer

- chapter 2: the figure cannot be drawn: tree label "Member in equilibrium" is too long; shorten it
- chapter 2: the figure could not be drawn; a plain box diagram stands in for it

## Reviewer notes (after any revision)

- ch 1 [high] Worked example 1, step 4 (and the answer line): The piston is said to have 3 unknowns against 3 independent equations and to solve alone. It does not. The gas force acts along the line of stroke and the rod force acts at the gudgeon pin B, which lies on that line, so both forces pass through B. Moments about B then leave only N × e, where N is the wall reaction and e is the axial distance from the pin to the point where the wall touches the piston. That equation is empty (e = 0) or forces N = 0, so the piston gives only two useful equations: force balance along the stroke gives the rod force component along the stroke, and force balance perpendicular gives N plus the perpendicular rod component = 0.
- ch 1 [high] Quiz Q7: The answer says the piston has three equations and so 'fixes the rod force at B', and then says the rod's 4 unknowns 'drop to 3'. Both cannot hold: if both components at B were known, the rod would be left with 2 unknowns, not 3. And because the piston's moment equation about the gudgeon pin is empty (gas force and rod force both pass through that pin), the piston fixes only the component of the rod force along the line of stroke.
- ch 1 [low] Section 2, counting rule: 'Five or more on one body and the problem is statically indeterminate; the stiffness of the parts enters' is too strong. A body with five unknowns can still be solved by borrowing two equations from neighbouring members; only the whole system being short of equations makes it statically indeterminate.
- ch 1 [low] Figure and its caption: The text's six steps and the figure's six blocks do not match. Text step 6 is 'count unknowns', but in the figure the count sits inside block e ('Choose axes, count') and block f is 'Write equilibrium equations'. The caption's 'the count in step six' therefore points to a step the figure does not have.
- ch 1 [low] Exam traps, third trap: 'The frictionless guide cannot push sideways' is ambiguous and reads as if the guide cannot push perpendicular to itself, which is exactly what it does push. The guide cannot push along itself, in the sliding direction.
- ch 2 [low] Section 1, first sentence: The opening sentence defines superposition as replacing several forces by their resultant. That is composition (or resolution) of forces. Superposition is a different idea: in a linear system, the response to several loads is the sum of the responses to each load acting alone. A student may write the wrong definition in the exam.
- ch 2 [low] Section 1 formula and lead: The formula is written F₁ = F₂, but the note next to it says the two forces are opposite in direction. As written, the equality looks like an equality of vectors. The lead has the same slip: 'Two forces are equal and collinear' omits 'opposite'.
- ch 2 [low] Section 2, first paragraph: It says 'Four forces need a closed force polygon' and stops there. Closing the polygon satisfies ΣF = 0 only. Moment equilibrium (ΣM = 0) is a separate condition, so a student may think a closed polygon alone proves equilibrium.
- ch 2 [low] Quiz Q4 answer: The answer says the couple may be replaced by two equal opposite forces, but does not say they must be a known distance apart. Without the distance the couple magnitude is not defined, so the replacement is incomplete.
- ch 2 [low] Section 1 and Section 3 cross-references: Section 1 sends the reader to Chapter 5.3 for mass and friction effects on the connecting rod, while Section 3 sends the reader to Chapter 5.4 for adding inertia forces. Two different chapters are given for the same added mass effects.
- ch 3 [high] Section 2, Route B: Route B is presented as a complete equivalent free body: 'one inertia couple −IO·α about O ... and no separate force at G'. That is only a moment equivalence about O. The resultant inertia force −m·aG (radial part m·rG·ω² plus tangential part m·rG·α) is still there, shifted to act through O. A student who follows Route B literally will compute the driving torque correctly but will get the bearing reaction at O wrong — and this contradicts Q6, whose answer correctly says the radial inertia force loads the bearing.
- ch 3 [low] Lead: 'The inertia of a piston at 3000 rpm is often bigger than the gas force on it' is an overstatement at a stated speed. At 3000 rpm on full load the peak gas force is normally the larger of the two; inertia dominates at high speed and light load or when motoring.
- ch 3 [low] Section 2, last paragraph: 'rG·ω² can reach hundreds of m/s²' understates the number for the engine speed quoted in the lead. At 3000 rpm, ω ≈ 314 rad/s and with rG = 50 mm, rG·ω² ≈ 5000 m/s².
- ch 3 [low] Section 1, third paragraph: 'Both fictitious terms point opposite to the motion' is loose — they are opposite to the acceleration, not to the velocity. A crank at constant speed is moving but has no inertia torque.
- ch 4 [low] Section 2: The symbol a is already used in Section 1 for piston acceleration in m/s², and here it is reused for a length in m (distance from the rod centre of mass to the crank pin), with b alongside. A student skimming on a phone can easily mix the two meanings.
- ch 4 [low] Section 3: "Use the largest rod force for the buckling check" is inaccurate: buckling is caused only by compressive rod force. When the net piston force reverses, the rod is in tension and that row is irrelevant to buckling.
- ch 4 [low] Exam trap 2: "Using l = 0.3 m where n = 3 belongs" is garbled and a student may not see what is being warned against.
- ch 4 [low] Section 1: "The first term rω² cos θ is the simple crank projection" is too terse to teach; the reader is not told what the projection is of or why it gives simple harmonic motion.
- ch 5 [high] Section 2, first paragraph: The sentence reads "Where T mean, the crank slows" — the inequality sign has dropped out, so the sentence has no meaning and the student cannot tell the condition for slowing down.
- ch 5 [high] Section 2, formula for ΔE: The gloss "ΔE = largest surplus area" is only true when the energy curve climbs from its lowest to its highest point through one single surplus stretch. With several peaks (multi-cylinder engine), a later peak starts from energy already left over from earlier peaks, so ΔE can be larger than any single surplus area. The gloss contradicts the correct statement given later in the exam traps and in Q7.
- ch 5 [low] Section 1, second paragraph: "A long zero stretch" for the other three strokes is an idealisation. In a real single-cylinder four-stroke engine the compression and exhaust strokes give small negative turning moments and the suction stroke a small negative one, so the diagram dips below the axis rather than sitting at zero. A student may take the zero stretch as the true shape.
- ch 6 [high] Exam traps, item 4: The definition of ΔE is loose and invites a factor-of-2 error. ΔE is the total energy fluctuation in the cycle, E_max − E_min, not the swing 'above and below the mean' (each of those is only half of ΔE when the fluctuation is symmetric). A student reading the trap could size the flywheel half the required size.
- ch 6 [low] Section 3: The text says 'hoop stress rises with rim speed v = ω r', while quiz Q6 says it rises with rim speed squared. For a thin rim σ = ρ v², so the squared wording is the correct one; the Section 3 sentence reads as if the rise were linear.
- ch 6 [low] Section 3 sizing steps and the figure: The steps first fix m = I/k², then say 'for a rim type, use I = m r²' as if r were free. With m and I already fixed, r is fixed too: r = √(I/m), which is the same as k = 0.6 m in the worked example. The rim step only decides b and t (through b t), not r.
