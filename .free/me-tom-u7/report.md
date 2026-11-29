# me-tom-u7: free-model run

- Book: `books/mech/me-tom/me-tom-u7.html`
- Status: ok
- Model calls so far: 27 (112,317 tokens in, 219,877 out), 4.4 minutes

## Checker

```
me-tom-u7.html: 9 chapters, 14207 words, 10 figures, 168 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [low] Section 1, first paragraph: Displacement x is called 'the distance from equilibrium'. Distance is a magnitude, but displacement in SHM is signed (positive on one side, negative on the other), and the very next sentence defines amplitude as the largest displacement 'a positive number'. The mixed wording can confuse a student about which quantity carries the sign.
- ch 2 [low] Section 1, equation of motion: It says 'the spring force is -k x' while x is defined from the static equilibrium position. For a hanging mass the actual spring force is -k(x + δ_st); the quantity -k x is the net restoring force (spring-force change plus weight). A student comparing this with the hanging-mass paragraph in Section 2 may be confused.
- ch 2 [low] Section 2, energy method: It calls PE = ½ k x² the 'spring potential energy'. When x is measured from static equilibrium on a hanging spring, the elastic energy alone is ½ k (x + δ_st)²; it is the total potential energy (elastic plus gravitational, measured from equilibrium) that equals ½ k x² up to a constant.
- ch 3 [high] Section 1, third paragraph (the sentence starting 'The value of ζ decides the motion'): The sentence is broken and incomplete: 'With ζ  1 it is overdamped' has lost the symbol and the whole middle case. As printed, the chapter never defines underdamped, never defines critically damped (ζ = 1), and jumps straight to 'overdamped' for the wrong condition. A student reading this cannot tell which range of ζ gives which motion.
- ch 3 [low] Exam traps, fifth bullet: The wording 'The amplitude ratio is dimensionless only when both peaks use the same units' is misleading. A ratio of two amplitudes is always dimensionless; what really matters is that the two amplitudes must be measured in the same unit, otherwise the number obtained is wrong.
- ch 4 [low] Worked example 1, step 3: The line writes 125.7/20 = 6.283, but 125.7/20 = 6.285. The value 6.283 is correct only if you keep the unrounded omega = 125.6637 rad/s.
- ch 4 [low] Section 2, formula symbol M: M is already defined in Section 1 as the magnification factor. Reusing M for the total vibrating mass in the rotating-unbalance formula clashes with that definition and can confuse students.
- ch 5 [high] Section 3, static deflection: The isolation condition is printed as "isolation needs fn n > √2", which is garbled and wrong as written: it compares a natural frequency in Hz with a dimensionless number. A student cannot tell whether f, f_n or the ratio must exceed √2.
- ch 5 [low] Section 1, third paragraph: "Tr r = 1 means the receiver feels the same force or motion" contains a stray "r", so the sentence looks like a product Tr·r instead of the value of transmissibility.
- ch 6 [low] Section 1, opening paragraph: The sentence 'The shaft's mass and stiffness set one natural frequency' contradicts the formula that follows. In fn = (1/(2π))√(g/δ) the shaft mass does not appear at all: the frequency comes from the shaft stiffness (through δ) and the rotor weight. A student will look for shaft mass in the calculation and not find it.
- ch 6 [low] Figure (plot expression and y-axis): The plotted expression 1/sqrt((1-(x/1596)**2)**2+(0.1*(x/1596))**2) omits the factor 2 in the damping term. Standard amplitude ratio is 1/√((1-r²)² + (2ζr)²), so with 0.1r the implied damping ratio is ζ = 0.05, while a reader will assume 0.1. The y-axis is also labelled only 'amplitude' with no unit or meaning (it is a dimensionless ratio; value 1 at zero speed implies a constant-force excitation, not unbalance, whose response falls to zero at low speed).
- ch 6 [low] Quiz Q1 answer: The wording 'The running speed at which the shaft speed equals its transverse natural frequency' is ambiguous: 'shaft speed equals ... shaft speed'. A student copying this in the exam writes a circular definition.
- ch 7 [high] Section 3, three-rotor node count: The chapter says 'In each flexible mode the shaft has two nodes'. For three inertias on two shaft sections the first flexible mode has one node and the second flexible mode has two nodes. As written, a student will state two nodes for the fundamental mode and lose marks.
- ch 7 [high] Exam traps, first trap: Wrong factor: πd⁴/64 is exactly half of πd⁴/32, so using the second moment about a diameter makes the stiffness two times too small, not four times.
- ch 7 [low] Figure, two-rotor block diagram: The chain places the Node block after Rotor 2, which reads as if the node lies outside the shaft, beyond the second rotor. Physically the node is a point between the two rotors.
- ch 8 [high] Section 3, Reading mode shapes: It says "only the ratio between masses matters". That is wrong: what is arbitrary is the overall scale of the mode-shape vector, so the ratio between the entries of {φ} matters, and the relative size of the two masses is fixed by the problem.
- ch 8 [low] Exam traps, fourth trap: "Mixing mm and m scales ω by √1000" is vague. The factor √1000 comes specifically from using stiffness in N/mm while the mass is in kg; mixing length units alone does not fix the size of the error.
- ch 8 [low] Figure, Eigenvalue solution path: The first edge goes from "Mass matrix M" to "Stiffness matrix K" with the label "form", which reads as if K is built from M. The two matrices are independent inputs; they are only combined in the next step.
- ch 8 [low] Section 1, Mass and stiffness matrices: "The stiffness matrix [K] holds spring forces" is loose; [K] holds stiffness coefficients (force per unit displacement), not forces.
- ch 8 [low] Section 3, Reading mode shapes: "The peak signs give the shape" is unclear to a first-time reader; the shape comes from the relative phase (sign) of the responses measured at different points, not from the sign of a single peak.
- ch 9 [high] Section 3, second paragraph: The sentence 'The mode number n = 1, 2, 3, ... gives the shape with n half-waves or quarter-waves' is wrong for the fixed-free bar. That bar's nth mode has 2n−1 quarter-waves (mode 1 has one quarter-wave, mode 2 has three), not n. The sentence directly contradicts the last exam trap, which correctly says (2n−1).
- ch 9 [low] Section 3, first paragraph: 'infinitely many natural frequencies, called modes' is loose. Modes are the mode shapes; each mode has a natural frequency. A student may then treat 'mode' and 'natural frequency' as the same word in the quiz.
- ch 9 [low] Section 2, second bullet: 'a small m₂ needs a large stroke and a strong spring' is misleading next to k₂ = m₂ω². A smaller absorber mass needs a softer spring (smaller k₂) for the same tuning; what it does need is a large stroke and a spring that can carry the full excitation force through that stroke.
