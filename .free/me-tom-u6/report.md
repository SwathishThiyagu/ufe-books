# me-tom-u6: free-model run

- Book: `books/mech/me-tom/me-tom-u6.html`
- Status: ok
- Model calls so far: 29 (109,721 tokens in, 275,111 out), 5.8 minutes

## Checker

```
me-tom-u6.html: 8 chapters, 15226 words, 9 figures, 155 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [high] figure (spec), node 'Compute Σ m r l': The figure labels the moment sum Σ m r l with the value 600 N·m. Σ m r l is a sum of m r times an axial length, so it has units kg·m² (for this rotor it is 2×0.1×0 + 2×0.1×0.3 = 0.06 kg·m²). The 600 N·m is the couple, which equals ω² Σ m r l = 100² × 0.06. The figure therefore contradicts the chapter's own formula block and exam trap, which say m r l is in kg·m².
- ch 1 [high] section 2, sentence 'One correction mass fixes the force; the second fixes the couple': This describes a procedure that does not work and contradicts quiz Q7. If one mass is chosen to make Σ m r = 0, the leftover is a pure couple, and a second single mass in one other plane cannot remove that couple without destroying the force balance. The two correction masses must be found together, each contributing to both Σ m r and Σ m r l.
- ch 1 [low] figure text, before worked example 1: The figure quotes a couple of 600 N·m before the reader has met ω = 100 rad/s, so the number cannot be checked from the data given up to that point.
- ch 2 [low] Section 2, closing paragraph about tabulating m r l and drawing polygons: The sentence 'the m r l polygon fixes how the two corrections differ' is technically wrong. Taking moments about plane A, the moment of the given masses is Σ m r l and the only correction with a moment about A is the one in plane B, whose moment is L × (m r)_B. So the couple polygon fixes the correction in plane B outright, not a difference between the two corrections.
- ch 2 [low] Section 1, formula block: atan2(Y, X) is used but never explained. Every other symbol in the chapter is defined, and a reader who has not met atan2 cannot tell which quadrant the angle falls in.
- ch 2 [low] Section 2, procedure bullets: The bullets ask for l measured from plane A in the first step, but planes A and B are chosen only in the second step. The order confuses a reader who tries to tabulate before deciding where A is.
- ch 3 [high] Section 2, first formula paragraph: The text calls the two-harmonic expression the "exact" inertia force. The exact slider-crank acceleration also contains 4ω and higher harmonics; the formula is the standard approximation that keeps only primary and secondary terms.
- ch 3 [low] Section 2 and Section 3, secondary balance sentence: It says a mass rotating at 2ω can balance the secondary force. A single rotating mass at 2ω produces a rotating force with a transverse component; a pure reciprocating secondary balance needs two counter-rotating masses at 2ω.
- ch 3 [low] Beyond: Cylinder pressure measurement gives gas force; it does not directly estimate the geometric ratio n or the reciprocating mass m. The sentence is misleading.
- ch 4 [high] Section 2 and Quiz Q4: The text says cos θ + sin θ = √2 at θ = 45° and 225°. At θ = 225°, cos θ + sin θ = −√2, not +√2. The magnitude is maximum there, but the value is negative, so the statement as written is wrong.
- ch 4 [low] Section 2: 'Take two cylinders 90° apart' is imprecise. In locomotive balancing, the cranks are 90° apart; the cylinders and their lines of stroke are parallel and separated by distance a.
- ch 5 [high] Section 3, first bullet block (and quiz Q5): The two machine types are swapped. A soft-bearing machine has flexible supports and measures vibration displacement/amplitude of the rotor; a hard-bearing machine has stiff supports and measures bearing force with force transducers (it is the 'force-measuring' type that can read unbalance directly).
- ch 5 [high] Quiz Q5: The answer repeats the swapped definition: it says soft-bearing measures bearing force and hard-bearing measures displacement, which is the reverse of the standard.
- ch 5 [low] Worked example 1, step 2: 'The correction must give the same unbalance in the opposite direction' can be read as making the unbalance larger; it is the same magnitude, opposite direction.
- ch 6 [high] Exam traps, trap 2: The stated error factor for forgetting the rpm-to-rad/s conversion is wrong. Each speed wrongly left in rpm makes that factor 60/(2π) ≈ 9.55, so two speeds give (60/2π)² ≈ 91, not 3600. The number 3600 (60²) would only fit a conversion that omits the 2π as well.
- ch 6 [low] Quiz Q6: "only its sense follows the right-hand rule" suggests the sense is the thing that changes. In fact doubling ω and halving ω_p leaves both the magnitude and the direction of the couple and of the bearing reaction unchanged.
- ch 6 [low] Section 3, design trade: The reason given does not support the claim. Saying I grows with mass times radius squared actually explains why adding mass at large radius is effective, which cuts against the statement that spinning faster is cheaper.
- ch 7 [high] Section 1, the direction paragraph: The stated right-hand rule is unworkable and, read literally, gives the couple on the rotor in the wrong sense. With the thumb along the spin axis, the fingers curl around that axis, so they cannot 'curl along the forced precession' when the precession is about a different (here vertical) axis. Also, the couple on the rotor is Ω × L (precession cross spin), not L × Ω (spin cross precession), so the order of the two vectors decides the sense. A student who takes the sentence at face value and then reverses it for the reaction on the ship gets a double error, i.e. the wrong bow-up/bow-down answer.
- ch 7 [low] Section 1, the axis definitions: The triad given (x stern to bow, y port to starboard, z upward) is left-handed: x × y points downward, not upward. Since the chapter then tells the student to use the right-hand rule on these axes, sign errors follow.
- ch 7 [low] Section 3, second bullet, and Quiz Q4: The cancellation statement does not say the rotors must be identical with equal and opposite spin speeds. Two counter-rotating rotors of unequal I ω give unequal couples that only partly cancel.
- ch 8 [high] Section 1, right-hand rule sentence: The rule is stated in the wrong order. Fingers along the spin vector, curled toward the precession vector, give spin × precession, which is the couple on the body, not on the wheel. The torque needed on the wheel is precession × spin. So the stated rule gives a torque pointing forward along the car, contradicting Section 2 and Q4, which say the torque on the wheels is backward. A student following the rule and then reversing for the body (as Exam trap 5 tells them to) gets the final lean direction wrong.
- ch 8 [high] Section 2, first paragraph, sentence 3: "The wheels therefore push the body forward along the longitudinal axis. That is a roll moment" mixes a force along an axis with a couple about an axis. A gyroscopic couple is a pure moment; it does not push the body forward. Only the axis of the moment points forward. Written this way, a student will think there is a longitudinal force on the car.
- ch 8 [high] Section 3, paragraph 1, last sentence: "At a steady lean angle there is no precession, so there is no steady gyroscopic couple from the lean." False, and it contradicts Section 1. In a steady turn the bike yaws about the vertical at ωp = v/R, so the wheel spin axis is continuously precessed, exactly as on the car. There is a steady gyroscopic couple, about the longitudinal axis, of magnitude I ω ωp cos φ (φ is the lean angle), and it tends to stand the bike up. Only the lean-rate contribution is zero at a steady lean.
- ch 8 [low] Section 3, paragraph 1, sentence 5: "The effect opposes the rate of leaning" is loose. The gyroscopic couple caused by leaning is a yaw, not a roll; it does not act against the leaning motion. What opposes the lean is the centrifugal force set up once the steer turns the bike into the turn.
- ch 8 [low] Figure, node 'Total over wheels': The note shows a single unexplained number, C = 59.5 N·m, in a general block diagram. Readers may take it as a typical or fixed value for any car; it comes from the later worked example with specific data.
