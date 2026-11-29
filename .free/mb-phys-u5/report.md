# mb-phys-u5: free-model run

- Book: `books/mbbs/mb-phys/mb-phys-u5.html`
- Status: ok
- Model calls so far: 28 (110,953 tokens in, 202,104 out), 5.3 minutes

## Checker

```
mb-phys-u5.html: 6 chapters, 12865 words, 7 figures, 137 KB
OK
```

## For the reviewer

- chapter 1: a python program's shown output was replaced by its real output; check the text around it
- chapter 2: the figure cannot be drawn: tree label "Aerobic, fatty acids" is too long; shorten it

## Reviewer notes (after any revision)

- ch 1 [high] Section 2 (fibrous skeleton): The sentence 'This insulation lets the AV node delay the impulse' gives the wrong cause. The fibrous skeleton does not create the AV nodal delay; it only forces the impulse to reach the ventricles through the AV bundle. The delay itself comes from slow conduction inside the AV node. A student can carry this wrong mechanism into the exam.
- ch 1 [low] Section 3 (circumflex artery): Saying the circumflex supplies the 'posterior left ventricle' without a dominance note sits awkwardly with the right-dominance paragraph, where the posterior descending artery (usually from the right coronary artery) supplies the inferior left ventricle. The reader cannot tell which vessel feeds the posterior wall.
- ch 1 [low] Figure caption: The caption calls the accent block a 'coronary node' and says it marks the arterial supply, but the same block also has an outgoing dashed edge to the right atrium labelled coronary sinus, which is venous return. The word 'node' also suggests a lymph node or pacemaker node.
- ch 1 [low] Quiz Q8: The question asks where coronary veins drain and why it matters, but the answer only lists the drainage routes and repeats that blood returns to the right heart. The 'why it matters' part is not answered.
- ch 2 [high] Section 2, sentence before the phase list: The claim 'Every drug that changes the ECG acts on one of the ion channels below' is false. Digoxin acts on the Na⁺/K⁺-ATPase, beta-blockers and atropine act on autonomic receptors, and these all change the ECG. A student will memorise a wrong rule.
- ch 2 [high] Section 4, first paragraph (contractility): Digitalis is grouped with sympathoadrenal stimulation as a case of 'more Ca²⁺ entering the cell'. Digitalis does not mainly increase Ca²⁺ entry through L-type channels; it inhibits the Na⁺/K⁺-ATPase, so intracellular Na⁺ rises, the Na⁺–Ca²⁺ exchanger extrudes less Ca²⁺, and more Ca²⁺ stays inside the cell and is stored in the SR.
- ch 2 [low] Section 1 and Quiz Q1: The disc is described as having 'two kinds of junction', with fascia adherens folded into the desmosome sentence. Standard descriptions list three components of the intercalated disc: fascia adherens (anchors actin filaments), desmosomes (mechanical grip), and gap junctions (electrical coupling). A student asked for 'two junction types' may lose marks if the examiner expects three.
- ch 3 [low] Section 1, last sentence of the second paragraph: The sentence “Some syllabi call this impulse generation and conduction, or the pacemaker potential” is confusing: “this” has no clear referent, and “impulse generation and conduction” is the chapter title, not another name for the pacemaker potential. A student may think the two terms are synonyms.
- ch 3 [low] Figure spec (Conduction pathway): The edge labels put the slowness in the wrong place. “internodal” is drawn from atrial muscle to the AV node, and “slow” is drawn on the AV node → bundle of His edge. The internodal pathways run from the SA node to the AV node, and the slow conduction happens inside the AV node, not after it.
- ch 3 [low] Exam traps, last bullet: “not 75 ms or 1.33 s” — 1.33 s is not a natural slip for this calculation. The error students actually make is writing the interval as 75 ÷ 60 = 1.25 s, which the trap does not warn about.
- ch 3 [low] Quiz Q4 answer: The answer explains speed but leaves out the second half of why it helps: fast Purkinje conduction also sends the impulse to the apex first, so the ventricle squeezes from apex upward and pushes blood toward the outflow valves. Section 3 states this, but the model answer does not.
- ch 4 [high] Worked example 2, step 3: The note says diastole shortened more than systole, but the numbers in the example show the opposite. Going from 75 to 100 beats/min, systole falls from 300 ms to 180 ms (a fall of 120 ms), while diastole falls from 500 ms to 420 ms (a fall of only 80 ms). A student who checks the arithmetic will be confused, and the note teaches a conclusion the data do not support.
- ch 4 [high] Section 3 and Quiz Q7: 'S3 and S4 together form a summation gallop' is wrong. A summation gallop is a single extra sound heard when S3 and S4 fuse because the heart rate is fast enough for late diastole (S4) and early diastole (S3) to overlap. When both sounds are heard separately the rhythm is a quadruple rhythm, not a summation gallop.
- ch 4 [high] Exam traps, third bullet on S2: 'S2 is the closure of the aortic and pulmonary valves at the start of isovolumetric relaxation, not at the end of ejection when the volume has already stopped changing' contradicts itself. The start of isovolumetric relaxation IS the end of ejection, and the volume stops changing exactly when these valves shut. A student will read this as saying S2 is not at end-systole, which is false.
- ch 4 [low] Section 3, S3 bullet: S3 is said to suggest a 'volume-overloaded or stiff ventricle', but the S4 bullet correctly says a stiff, non-compliant ventricle gives S4. The two bullets contradict each other, and the standard teaching is that S3 goes with a dilated, volume-overloaded or failing ventricle.
- ch 4 [low] Figure, Valves lane: The AV open bar runs only from 450 to 800 ms, but the text says the AV valves are open during atrial systole (0–100 ms). The figure shows the AV valves shut while the atria are contracting and filling the ventricles, which contradicts Section 1.
- ch 4 [low] Section 1, opening paragraph: Ventricular diastole is stated as about 500 ms, but the phase list places the diastole that follows systole at 400–800 ms, which is only 400 ms. The extra 100 ms is atrial systole, which lies at the start of the timeline and belongs inside ventricular diastole. Without saying this, a student adding the listed phases gets 400 ms, not 500 ms.
- ch 4 [low] Exam traps, last bullet: Saying systole 'stays nearly fixed' in duration is too strong. Systole does shorten as the rate rises, just far less than diastole, and Worked example 2 shows a large fall in systole, which reads as a contradiction.
- ch 5 [high] Figure (normal ECG plot): The plotted trace contradicts the chapter's own normal values. The P wave runs from 0.08 s to 0.16 s and the QRS starts at 0.18 s, so the PR interval shown is only 0.10 s, which is below the stated normal 0.12–0.20 s (a short PR). The QRS runs from 0.18 s to 0.22 s, only 0.04 s, far narrower than any real QRS (normally 0.06–0.10 s), and the QT runs from 0.18 s to 0.50 s, about 0.32 s, below the stated 0.35–0.45 s. A student who measures this 'normal' trace will get abnormal values.
- ch 5 [low] Section 1, rate calculation: The 1500/small-squares rule (and 60 ÷ R-R) is only valid when the rhythm is regular; the chapter never says this, so a student may apply it to an irregular rhythm such as atrial fibrillation and get a meaningless rate.
- ch 5 [low] Section 2, U wave sentence: 'it is not always normal' is ambiguous; a student may read it as 'the U wave is sometimes an abnormal wave' rather than 'a large U wave can be a sign of abnormality'.
- ch 6 [high] Worked example 1, step 6 and answer: The escape rhythm is labelled 'ventricular' although the ventricular rate is 50 beats/min. Section 2 (and Q4) states that a ventricular escape runs at 20 to 40 beats/min with a wide QRS, while a junctional escape runs at 40 to 60 beats/min with a narrow QRS. A student will memorise the wrong pairing, and the QRS width, which decides the answer, is never given.
- ch 6 [low] Section 3, first paragraph: 'The shift is called a current of injury' is attached to the ST depression of ischemia. In standard use the current of injury is the current flowing between injured and normal muscle, and it produces the ST elevation seen in leads facing a transmural injury; depression in opposite leads is the reciprocal view of the same current.
- ch 6 [low] Section 1, rate formula: 1500 ÷ small squares between R waves only gives the rate when the rhythm is regular. In atrial fibrillation, where R-R spacing varies, the student must average over a fixed window instead.
- ch 6 [low] Section 2, table, third-degree row: The 'Dropped QRS' column is answered with 'P and QRS independent', which is a description of AV dissociation, not of dropped beats. Read down that column, the cell does not say what the reader expects.
- ch 6 [low] Section 2, table, Mobitz I row: 'lengthens, then shortens after the drop' can be read as the PR becoming shorter than normal. What happens is a progressive lengthening up to the dropped beat, then a reset to the baseline value.
