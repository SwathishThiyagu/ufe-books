# e-mech-u1: free-model run

- Book: `books/common/e-mech/e-mech-u1.html`
- Status: ok
- Model calls so far: 21 (71,764 tokens in, 149,073 out), 4.4 minutes

## Checker

```
e-mech-u1.html: 7 chapters, 13807 words, 8 figures, 133 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [high] Section 4, rigid-body idealization sentence: The criterion given is 'deformation is small compared with motion'. Standard texts compare deformation with the size of the body (its smallest dimension or the distances between its points). As written, a student would think a body at rest (no motion) cannot be treated as rigid, and a short stiff beam on a long stroke would be judged wrongly.
- ch 1 [low] Section 2, particle description: 'All forces on it act at one point, so no moment can exist' is too broad. Forces on a particle do produce moments about other points; only the moment about the particle's own point is zero. Quiz Q3 states the correct limited version, so the section contradicts the quiz.
- ch 1 [low] Exam traps, second trap: The trap says using 'g = 9.81 N/kg' is a mistake, but then the explanation admits N/kg is a valid unit of g (N/kg = m/s²). The wording confuses the unit with the error; the real error is writing g itself as the weight force.
- ch 2 [low] Section 1 (three words describing a vector): Magnitude is called 'always positive', but the zero vector has magnitude 0 N (or 0 in any unit). Zero is not positive, so the wording contradicts a case students meet when two equal and opposite forces cancel.
- ch 2 [low] Section 1 (three names): A couple is given as an example of a free vector. A couple is a pair of equal, opposite, non-collinear forces; the quantity that is a free vector is the moment of the couple, not the couple itself.
- ch 2 [low] Section 1 (equality and equivalence): 'Equal vectors are always equivalent' is true for a particle but not for a rigid body, where two equal forces acting at different points have different moments and so do different things. The chapter itself introduces rigid-body ideas (transmissibility, couples) in the same paragraph, so a student can carry the wrong rule forward.
- ch 2 [low] Section 3 (quadrant correction after tan⁻¹): The rule 'if Ax is negative, add 180°' leaves out the case Ax = 0, where Ay/Ax is undefined and tan⁻¹ gives no usable angle.
- ch 3 [high] quiz Q4: The condition is printed as "Fx  0" — the comparison sign has dropped out, so the answer that follows ("θ = 180° − 16.26°") cannot be justified by what the student reads.
- ch 3 [low] section 2, formula block: θ = tan⁻¹(Fy / Fx) is undefined when Fx = 0 (force along the y-axis), and the chapter never states this case. A student substituting Fx = 0 gets a calculator error with no guidance.
- ch 3 [low] figure: The caption says the three vectors "close a right triangle", but Fx, Fy and F are drawn tail to tail from O, so they do not close anything. Only the path O → X → P → O closes a triangle.
- ch 4 [low] Section 1, first paragraph: The sentence 'The sign of each component comes from the quadrant, not from the formula alone' contradicts the convention just stated (θ measured anticlockwise from +x). With that θ, cosθ and sinθ already carry the correct signs, so a student may think Fx = F cosθ is unreliable and start adding signs by hand, which leads to double-counting.
- ch 4 [low] Section 3, checking the answer: 'A resultant must point between the extreme force directions if all forces are on one side' and 'With forces on both sides, it can point outside the smallest angle' are vague. 'On one side' is not defined, and for two forces the resultant always lies within the smaller angle between them, so the second sentence reads as false for the two-force case.
- ch 5 [low] Section 3, bullet on smooth and rough surfaces: The lead says Unit 3 covers trusses, frames and machines, but this bullet says friction is treated in Unit 3. The two statements disagree, so a student cannot tell where friction actually sits.
- ch 5 [low] Worked example 1, question and step 7: The question says the block 'rests' on the floor, which reads as 'at rest', but step 7 correctly shows that the horizontal component of T is unbalanced, so the block accelerates to the right. The wording jars with the working.
- ch 5 [low] Worked example 1, step 3: The two components are written in different styles: 'Tₓ' uses a subscript character, but the vertical one appears as 'T_y' with an underscore. On a phone this reads as a typo rather than a symbol.
- ch 6 [high] Quiz Q3: The two given angles cannot occur in a real three-force equilibrium. For three coplanar concurrent forces in equilibrium the three pairwise angles must add up to 360°. Here 30° (between F2 and F3) + 60° (between F1 and F3) = 90°, which would force the angle between F1 and F2 to be 270°, an impossible value. So no set of three forces with those angles can balance a particle, even though Lami's formula still produces a number.
- ch 6 [low] Figure (node coordinates): The plotted positions do not match the stated directions. With O at (2, 2), node A at (0, 3) lies at about 153°, not 150°, and node B at (4, 4) lies at 45°, not the labelled 60°; so the drawn angle between TA and TB is about 108°, not the 90° used in the worked example.
- ch 6 [low] Quiz Q7: The step "2 × 80 × cos 60° = 80 N" is correct but the rule behind it is never stated, so a student cannot see where the halved angle comes from.
- ch 7 [low] Section 1, magnitude formula: The magnitude is shown in bold as <b>F</b>, the same symbol used for the force vector. In the same chapter the vector is written F = Fx i + Fy j + Fz k, so the bold symbol now means two different things, and a student may think the magnitude is a vector.
- ch 7 [low] Section 2, bullet list and formula: The formula writes the resultant in bold, <b>R</b>, but the bullet then says 'Find the magnitude from R = √(Rx² + Ry² + Rz²)', using plain R for the magnitude while the where-line says 'R is the resultant force in N'. The symbol R stands for the vector in one place and the magnitude in another.
- ch 7 [low] Section 1, direction cosines paragraph: 'Two angles plus the magnitude fix a force' is incomplete. From cos²θx + cos²θy + cos²θz = 1, two direction cosines give the third only up to sign, so two angles leave two mirror-image directions that differ in the sign of the third component.
