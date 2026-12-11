# ce-trans-u3: free-model run

- Book: `books/civil/ce-trans/ce-trans-u3.html`
- Status: ok
- Model calls so far: 36 (145,114 tokens in, 296,798 out), 5.4 minutes

## Checker

```
ce-trans-u3.html: 9 chapters, 18260 words, 10 figures, 178 KB
OK
```

## For the reviewer

- chapter 5: the figure cannot be drawn: tree is too wide (5 leaves); use fewer leaves or shorter labels

## Reviewer notes (after any revision)

- ch 1 [low] Section 3, the paragraph explaining the curve: "As density rises from zero, flow rises almost linearly while speed stays near free-flow speed" is only true at very low density, and it sits oddly beside the stated model v = 80(1 - k/100), where speed falls steadily from the first vehicle and is already 40 km/h at the peak (k = 50). A student may think speed stays high until near capacity.
- ch 1 [low] Exam trap 2: "Do not use s = 1000/k with k per lane when total road density is meant" is muddled: a student cannot tell which combination is wrong.
- ch 1 [low] Worked example 1, step 1: The stretch is said to hold 40 vehicles, but the speeds are given for three groups "in equal numbers". 40 vehicles cannot be split into three equal groups, so the data and the sample size n = 3 do not match; a careful student will pause here.
- ch 1 [low] Section 1, table: The table lists v as space mean speed but gives no symbol for time mean speed, although Section 2 uses vt and vs and the two are the main point of the chapter.
- ch 2 [high] Section 2, definition of pace: 'a wide pace means speeds are scattered' contradicts the definition just given. The pace is by definition a fixed 10 km/h band, so it cannot be wide or narrow. What changes between sites is the share of vehicles falling inside the pace.
- ch 2 [low] Quiz Q1, answer: The stated range 0 to 1 is loose. Because the peak hour always contains at least the busiest 15 minutes, PHF can never fall below 0.25.
- ch 2 [low] Section 2, first paragraph: 'Journey speed is distance ÷ total running time and includes stops' is confusing, because running time normally means time excluding stops.
- ch 2 [low] Exam traps, second trap: 'The mean speed is always lower' is too strong. It is lower for the usual right-skewed speed distribution, but the claim is not a general rule.
- ch 3 [low] Figure and figure text: The flow runs 'collision diagram → spot map', but Section 1 describes the spot map first ('The engineer adds a spot map') and then says the collision diagram goes closer, i.e. spot map → collision diagram. The student sees two different orders, and the condition diagram mentioned in the text is missing from the chart.
- ch 3 [low] Exam traps, second trap: 'Do not divide by AADT alone. That gives accidents per vehicle per day' is dimensionally wrong. N/AADT has units of accidents × day per vehicle; accidents per vehicle is N/(AADT × 365). The trap's point is right but the units sentence misleads.
- ch 3 [low] Quiz Q4: The question does not state that the before and after periods are of equal length, which the chi-square before-after test requires once traffic is the same. A student can copy the step without knowing the condition.
- ch 3 [low] Quiz Q4 / Section 1 chi-square paragraph: The before-after test is presented as a plain comparison with no warning about regression to the mean: a black spot is picked because its count was unusually high, so part of any fall happens even with no remedy, and χ² on a single count overstates significance.
- ch 3 [low] Lead: 'A severity index shows how many crashes kill' does not match the definition given later, which is deaths per 100 accidents, not the share of crashes that are fatal.
- ch 4 [high] Worked example 1, step 5 and answer: The level of service is read from V/C alone. Section 3 of this same chapter says density is the anchor for uninterrupted flow, and the chapter's own trap says LOS E is the condition at capacity (V/C near 1). At V/C = 0.84 the flow is well below capacity, so 'close to capacity' and 'between D and E' both contradict that trap and the standard definition. Nothing in the data gives density, so no LOS can be concluded.
- ch 4 [high] Quiz Q5, answer: 'V/C = 0.59, roughly LOS C' repeats the same error: LOS for an uninterrupted facility is fixed by density, not by the volume-to-capacity ratio. This also contradicts Quiz Q8, which correctly says a section can show V/C = 0.55 and still be LOS D.
- ch 4 [low] Section 1, paragraph on factors not being constant: The claim that heavy-vehicle PCU 'usually falls as average speed rises' is presented as a rule but is not a standard result. PCU varies with stream speed, grade and composition, and in code tables for freeways the heavy-vehicle equivalent generally rises with free-flow speed, because trucks run well below car speed. A student may write the wrong direction in an exam.
- ch 4 [low] Section 3, sentence 'For uninterrupted flow the anchor is density': True for freeways and multilane highways, but two-lane undivided roads, which are most of the Indian network, are graded on percent time-spent-following and average travel speed, not on density alone.
- ch 4 [low] Section 3, LOS D description and table row: D is labelled 'unstable'. Standard descriptions call D high-density stable flow approaching unstable flow, and reserve unstable flow for E. As written, D and E read the same.
- ch 4 [low] Section 2, paragraph on V/C: Article error: 'A uninterrupted facility has no fixed stops'.
- ch 5 [high] Lead: The opening sentence says 'A driver meets a hazard before seeing it', which is the opposite of the chapter's own argument (the device must be seen before the hazard is reached). A student will read it as 'hazards are invisible until you hit them'.
- ch 5 [high] Section 1, first paragraph: STOP is listed as an example of a circular red-bordered mandatory sign. In the Indian standard the STOP sign is the exception: an octagon (eight-sided), and the only sign with that shape, so that it can be recognised even from the back or when covered with mud.
- ch 5 [high] Section 1, first paragraph: The description of the bar and background is wrong for both examples. A red diagonal bar does not mean 'no entry': the no entry sign is a red circle with a white horizontal bar across it. And the no parking sign is not a white background — it is a blue circle with a red border and a red diagonal bar.
- ch 5 [high] Section 1, first paragraph (compulsory turn example) and quiz Q1: Mandatory signs are not all red-bordered circles. Compulsory direction signs — compulsory turn left or right, compulsory ahead, keep left, pass either side — are blue circles with white arrows. Listing 'compulsory turn' under the red-circle rule, and answering Q1 with only 'circular with a red border', teaches a rule that fails on the very sign used at most city junctions.
- ch 5 [low] Section 1, first paragraph: 'Variable message signs ... they are not fixed signs' can be read as saying the VMS installation is movable. What varies is the message, not the structure.
- ch 5 [low] Section 2, pedestrian crossing bullet: 'broad white stripes ... parallel to the road' is ambiguous: a student may draw stripes running across the carriageway. The bars run along the direction of traffic, and the pedestrian walks across them.
- ch 5 [low] Section 1, warning sign description: The 'apex up triangle' rule has one important exception, the GIVE WAY sign, which is the same triangle turned upside down. Without this note a student will treat every triangle as a warning sign.
- ch 6 [low] Section 3 and quiz Q4 answer: The chapter says a full cloverleaf uses 'four loops for left turns' and Q4 says 'left-turning traffic uses loop ramps'. The chapter itself states that Indian traffic keeps left. In left-hand traffic the loops carry the turning movement that would cross the opposing stream, that is the right turn; the left turn is the easy slip-ramp movement. As written the description is the right-hand-traffic version and contradicts the left-hand convention used earlier.
- ch 6 [low] Exam traps, third bullet: 'A signal does not remove conflicts or raise the capacity of an at-grade junction' is too absolute. A signal cannot remove conflict points and cannot exceed the sum of the approach capacities, but compared with an uncontrolled junction it can raise the throughput of the major road and of the junction as a whole. A student can lose marks arguing either side.
- ch 6 [low] Section 2, design elements: 'A larger island raises capacity but increases land take' is not what the capacity formula says. Q depends on W, e, l and p only; the island radius does not appear in it. A larger island helps capacity only through the larger weaving width and weaving length it allows.
- ch 7 [high] Worked example 1, step 7 and the figure: The displayed timings do not close to the adopted 60 s cycle. The greens 30 s and 22 s already use up C − L = 52 s, so only L = 8 s is left for all intergreen time. Step 7 asks for 3 s amber per phase plus 2 s all-red (10 s of intergreen), and 30 + 3 + 2 + 22 + 3 + 2 = 62 s, not 60 s. The figure quietly avoids this by showing an all-red after the east–west phase only, which contradicts '3 s amber each and 2 s all-red'. A student who lays the cycle out on paper will get 62 s.
- ch 7 [low] Section 3, delay formula: The formula needs q in vehicles per second, and x = q/(λS) then needs S in vehicles per second too. Earlier the chapter defines S only in PCU/h of green (1800 PCU/h), so a student may substitute 1800 and get a delay wrong by a factor of 3600.
- ch 7 [low] Lead paragraph: Webster's cycle is the cycle that roughly minimises average delay, not 'the shortest cycle that clears the junction'. The sentence gives a student the wrong reason for the formula.
- ch 8 [low] Section 1, sensing bullet: "Radar and microwave detectors" are listed as if they were two different devices; a microwave detector is a radar detector, so the list reads as double counting.
- ch 8 [low] Section 1, sensing bullet: "ANPR ... which is how travel time between two points is measured" sounds as if plate reading is the only method. It is one method (matching the same plate at two camera points).
- ch 8 [low] Quiz Q5: The phrase "the person delay is equal for equal green" is muddled and can be read as contradicting the conclusion. The persons are equal, but the green time needed to clear them is not.
- ch 9 [high] Section 1, Poisson and headway formulas: The formulas are printed without exponent markup: e-λt(λt)n/n! and e-λt read as e minus λt and λt times n, not as exponentials. As shown, P(n) and P(h > t) are wrong.
- ch 9 [high] Section 4 figure spec and figure text: The departures series goes to 1350 cumulative vehicles at t = 1.5 h, but only 1200 vehicles arrive. After the queue clears at 1.333 h, D(t) cannot exceed A(t); the drawn curves would show a negative queue and the quoted 200 vehicle-hours would not be the area between them.
- ch 9 [high] Section 3, utilisation definition: The sentence says ρ ≥ 1 means demand exceeds capacity. At ρ = 1 demand equals capacity; it is saturated, not exceeding capacity. For M/M/1 the expected queue is infinite at ρ = 1, but 'grows without limit' is strictly the ρ > 1 case.
