# ce-trans-u6: free-model run

- Book: `books/civil/ce-trans/ce-trans-u6.html`
- Status: ok
- Model calls so far: 25 (88,689 tokens in, 163,907 out), 3.7 minutes

## Checker

```
ce-trans-u6.html: 7 chapters, 14266 words, 8 figures, 146 KB
OK
```

## For the reviewer

- chapter 7: the figure cannot be drawn: tree is too wide (6 leaves); use fewer leaves or shorter labels

## Reviewer notes (after any revision)

- ch 1 [low] Worked example 1, steps 3–4: Step 4 multiplies the rounded population 3.28 million by 1.2, which gives 3.936, i.e. 3.94 million, not the 3.93 million shown. The 3.93 comes from the unrounded 3.2772 million. A student following the printed numbers will get a different last digit.
- ch 1 [low] Section 2, land use–transport models paragraph: The Lowry model is called a full land-use–transport model. In the standard description it is a land-use model: basic employment is fixed from outside, and service employment and population are allocated in repeated rounds using an accessibility term. Calling it a complete two-way model overstates it.
- ch 1 [low] Quiz Q6, answer: "Comparing options... is the only step where a cheaper alternative can still be chosen" is too strong. Detailed design and tendering can also change cost, and the loop can be re-entered. The point being tested is that evaluation is the last stage before money is committed.
- ch 1 [low] Beyond box: "Mobile-phone and GPS traces, which give trip patterns for a whole city without a sample" is misleading. Device traces still come from a subset of travellers, just a much larger and differently biased one than a household survey.
- ch 2 [high] Exam traps, third bullet (also Section 3, 'Keep units consistent'): The trap says a household expansion factor cannot be applied to person trips 'unless average persons per household is applied first'. This contradicts the worked example, where the factor 50 (households) is applied directly to 8,000 sampled person trips to get 400,000 city person trips. Since every member's trips are recorded in a household sample, scaling person trips by the household factor is exactly correct and needs no persons-per-household step.
- ch 2 [low] Section 2, Roadside O-D survey: Saying the roadside survey catches 'external trips that a household survey misses' is imprecise: a household survey does record residents' own trips that leave the study area. What it misses is external trips by non-residents and through trips.
- ch 2 [low] Section 2, Traffic counts: Calling counts 'continuous' is too strong. Most manual counts are run for a day, or for a peak period, and only permanent automatic counters are continuous.
- ch 2 [low] Section 1, third paragraph: 'Planning studies classify trips in one line' is unclear wording.
- ch 3 [high] Section 1, 'Trip ends: productions and attractions': The chapter states flatly that every trip has one end at home: 'Every trip has two ends. One end is at home, the other is not.' Standard texts divide trips into home-based and non-home-based. A non-home-based trip (office to shop at lunchtime, factory to market) has neither end at home, so a student will wrongly believe such trips do not exist and will mis-classify them in an exam.
- ch 3 [low] Worked example 1, answer line: The answer says '1.2 of those trips per household are made without a car'. For a household averaging 0.6 cars, the intercept is not a measured share of carless trips; it is the value the fitted line takes at zero cars, and car-owning households also walk and take the bus. The sentence invites the student to read the intercept as a real split.
- ch 4 [low] Section 3, formula note and deterrence functions: F_ij is described as dimensionless, but with F_ij = 1 ÷ c_ij^n and c in km, F carries units of km^−n; with the exponential form it is genuinely dimensionless. A student may see a contradiction.
- ch 4 [low] Section 3, intrazonal paragraph (and Quiz Q6): The two cases are lumped together: '1/c^n explodes and exp(−β × 0) = 1'. The exponential value 1 is not a breakdown, it is simply the largest possible deterrence value, so intrazonal trips come out too high.
- ch 4 [low] Worked example 1, step 7: Arithmetic mixes rounded factors: 300 × 0.897 = 269.1, not 269.4, and 430.6 + 269.1 = 699.7, not exactly 700. The stated 269.4 comes from using 0.898.
- ch 5 [high] Quiz Q5 answer: The direction of the effect on utility is stated backwards. A cut in waiting time raises the mode's utility (it lowers the time penalty), but the answer says the 5-minute cut 'reduces U by a larger amount', which contradicts the next sentence about a larger utility difference giving a larger share. A student would be left unsure whether utility rises or falls.
- ch 5 [low] Exam traps, third trap (unit mismatch): Says 'every utility becomes 60 times too small'. Only the time term shrinks by a factor of 60; the cost term and the mode constant are untouched, so the utility itself is not 60 times too small.
- ch 5 [low] Exam traps, fourth trap (forgetting to include all modes): 'the shares no longer sum to the real total' clashes with the earlier statement that logit shares always sum to 1.00, and with the logit formula itself. What actually goes wrong is that the shares are renormalised over an incomplete set, so each one is too large compared with the true share.
- ch 6 [low] Section 2, link flow table paragraph: 'Sum the columns to get total link volume' does not match the formula: V_a adds the trips of all O-D pairs that use link a, so the summation runs over O-D pairs, not columns. In a table with links as rows and O-D pairs as columns, the sum goes across the row, so a student may add the wrong entries or total the wrong quantity.
- ch 7 [low] Section 2, demand-side measures: "Staggered office and school hours spread the peak over 30 to 60 minutes" reads as if the peak itself lasts only 30-60 minutes. What staggering does is shift the start or closing time of a group of offices or schools by 30-60 minutes, so the peak load is spread.
- ch 7 [low] Section 1 formula box vs Section 3: Two symbols are used for the same quantity. Section 1 defines Q_person for persons per hour in a lane, and Section 3 defines P for the same idea; Section 1 uses O_veh for average persons per vehicle while Section 3 uses L for average passengers per bus. A student copying a formula may mix them up.
- ch 7 [low] Section 1, first line: Only one alternative name is given. The measure is more often called transportation system management or transport system management, and the chapter's own title uses "traffic system management", so a student may not connect the three names.
- ch 7 [low] Section 1, one-way streets: "so signals need fewer phases and can give a green wave along the direction" is loose. A green wave is set along the direction of travel by coordinating successive signals, and it is not produced by one-way operation alone.
