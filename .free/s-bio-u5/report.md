# s-bio-u5: free-model run

- Book: `books/common/s-bio/s-bio-u5.html`
- Status: ok
- Model calls so far: 20 (66,318 tokens in, 152,863 out), 4.5 minutes

## Checker

```
s-bio-u5.html: 6 chapters, 9743 words, 7 figures, 122 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [high] Section 2, last sentence: The sentence says 'Some syllabi call this the nerve impulse or membrane potential.' 'Membrane potential' is the general voltage across the membrane — it exists at rest too (−70 mV). It is not a synonym for the action potential. A student may write 'action potential = membrane potential' in an exam.
- ch 1 [low] Section 1, first paragraph: 'the inside of a neuron is negative relative to the outside by about −70 mV' uses 'negative' and a negative number together, which reads as a double negative.
- ch 1 [low] Quiz Q5 answer: The question asks for two jobs, but the answer gives one job twice (moves ions out/in, maintains gradients). The second distinct job — the small electrogenic contribution (net one positive charge leaves per cycle, pushing V_m slightly negative) — is missing.
- ch 1 [low] Section 3, synapse sentence: Transmitter removal lists only reuptake and enzymes. Diffusion away from the cleft is also a standard clearance route, and its absence can cost a mark.
- ch 1 [low] Section 1, pump sentence: 'using energy from Unit 2' points to another unit without a chapter link, so a phone reader cannot jump to the ATP material it depends on.
- ch 2 [high] Quiz Q4: The question places the blocked acetylcholine receptors 'on the postganglionic parasympathetic endings'. Receptors on the nerve ending itself are presynaptic autoreceptors, and blocking those would increase, not decrease, acetylcholine release. The answer given only works if the block is on the organ cells the parasympathetic nerve supplies. A student will learn the wrong location of the receptor.
- ch 2 [low] Figure spec: The message 'Neuron → Endocrine gland' labelled 'Neurohormone' is wrong in its destination: a neurohormone is released by the neuron into blood, not onto an endocrine gland. The caption and the other arrows describe the direct synapse and the gland-to-blood route, so this extra arrow blurs exactly the distinction the section teaches.
- ch 2 [low] Worked example 1 code: n = t_min // t_half truncates. It is exact here (120 ÷ 30 = 4), but a student reusing the code with, say, 100 min and a 30 min half-life gets n = 3 and a fraction that is too large. The formula itself allows a fractional exponent.
- ch 2 [low] Quiz Q2 answer: True for skin cells themselves, but adrenaline does act on skin: it constricts skin blood vessels through α receptors, which is why a frightened person looks pale. As written, a student may conclude adrenaline has no effect anywhere in the skin.
- ch 2 [low] Exam traps, second trap: '(see Unit 3)' is a bare cross-reference with no link, so a reader on a phone cannot jump to the steroid-hormone material.
- ch 3 [high] Section 1, frequency bands sentence: The band list is broken: it reads 'delta 30 Hz', which gives no ranges for theta, alpha and beta and makes delta look like 30 Hz. The quiz Q2 answer then lists ranges the chapter text never states, so the text and the quiz contradict each other.
- ch 3 [low] Figure: The P300 is drawn as a narrow bump of about 10 µV (width about 20 ms) sitting on a ±20 µV alpha wave, so the highest point of the curve is near 22.6 µV at about 0.32 s, not at 0.3 s. A student reading the graph will not see the P300 as the peak the caption promises, and a real P300 lasts 100–300 ms, not 20 ms.
- ch 3 [low] Section 1, brain regions: 'the cerebellum sits below the back' is unclear and can be misread as the back of the body.
- ch 3 [low] Beyond: 'Closed-loop neurostimulation already treats Parkinsonian tremor by reading brain activity and adjusting pulses' overstates the clinical status: routine deep brain stimulation gives fixed pulses, and closed-loop (adaptive) stimulation that reads brain activity is still mainly in trials.
- ch 4 [low] Section 4 heading: The heading is printed as raw data, "Section 4: {'h3': 'The bionic eye'}", so a student sees code instead of a title.
- ch 4 [low] Section 3 (first bullet paragraph) and the figure note on the rod/cone block: The chapter says the outer segment of "a rod or cone" is packed with rhodopsin, and labels the rod-or-cone block "rhodopsin absorbs photon". Rhodopsin is the rod pigment; cone pigments are cone opsins (photopsins), also holding 11-cis retinal.
- ch 4 [low] Quiz Q5: The substitution is written as "/ 500 × 10⁻⁹", which by left-to-right rules reads as divide by 500 and then multiply by 10⁻⁹. The next line uses 5.00 × 10⁻⁷, so the two lines disagree as printed.
- ch 4 [low] Section 4, candidate patients: "diseases that kill photoreceptors first" is loose for macular degeneration, where the retinal pigment epithelium is the tissue that fails first in the common dry form (photoreceptor loss is the end result).
- ch 5 [high] Worked example 1, step 3 (and the problem statement): The example states that during exercise stroke volume falls to 60 mL. In standard physiology, exercise increases stroke volume (stronger contraction, larger venous return) along with heart rate; the rise in cardiac output during exercise comes from both. A student reading this learns the wrong fact, even though the arithmetic (60 × 100 = 6000 mL/min) is correct.
- ch 5 [low] Figure spec and caption: The x-axis stops at 1.2 s while the second beat's T wave peaks at about 1.28 s, so the second T wave is cut off at the right edge. The caption and aria text say the trace shows two beats with P, QRS and T waves, so the drawn picture does not match the description.
- ch 5 [low] Section 1, last paragraph: 'The heart–lung machine replaces the pump and oxygenator during open-heart surgery, but only as circulation and oxygen support' is unclear. A reader cannot tell what 'only as' is contrasting with.
- ch 5 [low] Exam traps, second bullet: 'Cardiac output must be reported in L/min when asked clinically' is too strong. Both mL/min and L/min are used; the real point is to give the unit and to convert correctly when the question asks for L/min.
- ch 6 [low] Section 3: The sentence 'Insulin tells liver, muscle and adipose to take up glucose, store glycogen and fat' implies that adipose tissue stores glycogen. Adipose tissue stores fat; glycogen storage is mainly in liver and muscle.
- ch 6 [low] Section 1: The text names only β-cells as the glucose sensors. α-cells also sense falling glucose and secrete glucagon, so a student may think β-cells are the only sensors in the loop.
- ch 6 [low] Section 2: 'Heat stroke... effector capacity fails' is imprecise. Heat stroke is mainly failure of hypothalamic thermoregulation; sweating may stop because the controller stops driving it, not because the sweat glands cannot work.
- ch 6 [low] Quiz Q4: The answer does not explain why the reading is low or that the pump keeps delivering insulin. Saying 'β-cells cannot secrete insulin' does not by itself explain a low glucose reading; it would usually cause high glucose. The answer also ignores the impaired glucagon response in type 1 diabetes.
- ch 6 [low] Figure: The temperature effector node shows only 'Sweat/shiver', but the text lists skin blood vessels (vasodilation and vasoconstriction) as effectors. The figure leaves them out.
