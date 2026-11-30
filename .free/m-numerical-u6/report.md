# m-numerical-u6: free-model run

- Book: `books/common/m-numerical/m-numerical-u6.html`
- Status: ok
- Model calls so far: 26 (100,650 tokens in, 230,832 out), 5.9 minutes

## Checker

```
m-numerical-u6.html: 7 chapters, 13416 words, 8 figures, 139 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [low] Section 2 (Elliptic paragraph), Worked example 2 step 4, Quiz Q8 answer: In three places the '<' sign has been lost, so the condition is missing or the sentence breaks: 'Elliptic (Δ  The model is Laplace's equation…' should read 'Elliptic (Δ < 0)…'; Worked example 2 step 4 reads 'Where y  0, so the equation is hyperbolic' and should read 'Where y < 0…'; Q8 answer reads 'For |y|  0: hyperbolic' and should read 'For |y| < 1, Δ = 4(1 − y²) > 0: hyperbolic'. A student reading these lines cannot see which part of the plane is being classified.
- ch 2 [high] Exam traps, first bullet (Poisson sign): The rule (use −h²f) is right, but the physical justification is inverted. With ∇²u = f and u = ¼(N+S+E+W − h²f), a positive f pulls the node below the neighbour average. The trap says a plus sign 'makes a source cool the node instead of heating it', which implies the correct minus sign makes a positive source heat (raise) the node. A student who trusts that sentence will mis-sign the source term in physical problems and in the quiz numbers.
- ch 2 [low] Section 1, after the Poisson table: 'The h² multiplies f, so the source shrinks as the grid is refined' can be read as saying f itself gets smaller. f is fixed data at the node; only the product h²f changes with h.
- ch 2 [low] Lead and Section 1 (notation): The second derivatives are written as plain text u_xx, u_yy, while the rest of the chapter uses subscripts. On a phone this reads as an underscore, not a derivative, and it is inconsistent with the <sub> tags used in the stencil formula.
- ch 2 [low] Section 1 formula 'where' list: f<sub>i,j</sub> is described only as 'in the units of ∇²u'. Students need the concrete unit to do the h²f arithmetic in the exam traps and quiz.
- ch 2 [low] Section 2, last bullet of the setup list, and Section 2 reference to 6.1, and Section 1 mention of Unit 4: Cross-references ('for example by 6.3', 'see 6.1', 'Unit 4 gives the central second difference') are plain text, so a reader on a phone cannot jump to them and the numbers may not match the book's final numbering.
- ch 3 [high] Section 1, second formula; Exam trap 3; Quiz Q7: The Poisson update has the wrong sign. With ∇²u = f the five-point equation is (u(i+1,j) + u(i−1,j) + u(i,j+1) + u(i,j−1) − 4u(i,j))/h² = f(i,j), which gives u(i,j) = ¼(sum of neighbours) − h²f(i,j)/4. The chapter writes + h²f(i,j)/4, so for a positive source the computed values will move the wrong way. Q7 repeats the same wrong sign, and trap 3 only warns about the size of the term, not its sign.
- ch 3 [high] Quiz Q6: The answer says that halving h 'roughly doubles' the number of Gauss-Seidel sweeps. For the five-point grid the Gauss-Seidel spectral radius is about 1 − π²h²/2, so the sweeps needed grow like 1/h². Halving h (doubling the number of nodes per side) multiplies the sweep count by about four, not two.
- ch 3 [low] Lead paragraph: 'The five-point matrix is diagonally dominant, so the sweeps converge from any starting guess' is too weak a statement: interior rows have diagonal 4 and four off-diagonals of −1, so those rows are only weakly dominant. Plain diagonal dominance is not enough to force Gauss-Seidel to converge. Section 2 states the correct condition, but the lead can mislead.
- ch 3 [low] Section 2, first paragraph: 'In every row of the coefficient matrix the diagonal holds 4 and the four neighbour positions hold −1' is not true for nodes next to the boundary, which have only three or two neighbour entries; this is exactly what makes those rows strictly dominant.
- ch 4 [low] Section 2 (order of accuracy sentence): Saying Bender-Schmidt 'is first-order in time and second-order in space' is misleading, because the method fixes r = 1/2, i.e. k = h²/(2α), so k is not free. The O(k) time-truncation term then scales like h² as well, and the scheme is second order in h overall. A student may think the time error stays first order when h is refined.
- ch 4 [low] Section 3 (Neumann condition for Crank-Nicolson): Only the new-level ghost relation u−1,j+1 = u1,j+1 is substituted. The right-hand side of the first equation contains the old-level ghost value (r/2)u−1,j, which is also unknown until the same symmetry u−1,j = u1,j is used. Without it the student cannot write the first equation, and the statement that u0 becomes an unknown is not made.
- ch 4 [low] Worked example 1, opening sentence: 'For ut = uxx take h = 0.25 m and k = 0.03125 s, so α = 1 m²/s' reads as if α is produced by the choice of h and k. The logic runs the other way: the equation fixes α = 1 m²/s, and k is then forced by r = 1/2.
- ch 5 [high] Section 1, sentence after the CFL condition: The CFL condition is stated backwards. The scheme's numerical domain of dependence already reaches exactly one space step per time step (h per k); the condition says the physical wave speed must not exceed that. As written, 'the numerical signal cannot move faster than one space step per time step' is the opposite of what CFL says and will confuse students about which signal is being restricted.
- ch 5 [low] Lead: 'It is hyperbolic, so it needs initial displacement and initial velocity, not a closed boundary loop' is vague and can be read as saying the wave equation needs no boundary conditions at all, which contradicts Section 1 where fixed ends are imposed.
- ch 5 [low] Section 2, first paragraph: The text says 'a central time difference at j=0 gives ui,1 = ui,0 + k vi + (k²/2)utt(xi,0)', but a central difference at j=0 involves the fictitious row u_{i,−1}. The displayed expression is a Taylor expansion, not a central difference by itself.
- ch 5 [low] Section 1, end of the stability paragraph: The cross-reference 'A full stability proof is in 6.6' is plain text, while the book's style is to make chapter cross-references into links.
- ch 6 [high] Section 3, paragraph on the wave scheme: "The wave scheme is second order in time, so G obeys a quadratic" gives the wrong reason. A quadratic in G appears because the scheme uses three time levels (rows j−1, j and j+1); a three-level scheme that were only first-order accurate in time would also give a quadratic. A student will wrongly conclude that second-order accuracy in time is what produces the quadratic.
- ch 6 [low] Section 1, third paragraph: "The Bender–Schmidt formula" is dropped in with no definition, is not the name used in most syllabi (the chapter itself calls it the explicit scheme in the lead), and appears nowhere else in the chapter.
- ch 6 [low] Section 3, line after the table: s = cΔt/h is given, but the symbol c is never defined; the wave equation itself is never written down, so the reader cannot tell what c is.
- ch 6 [low] Section 2, third bullet: "Every term picks up the factor G^j e^(iβnh); cancel it" is misleading: terms at the new time level (j+1) carry G^(j+1), not G^j, and it is only e^(iβnh) that cancels. The worked example then divides by G^j e^(iβnh), which is the correct step, so the bullet contradicts it.
- ch 6 [low] Section 2 and Worked example 1 (steps 1–3): Superscripts are written flat: "eiβx", "Gjeiβnh", "e−iθ", "eiβ(n−1)h". A student can read "Gjeiβnh" as a product G × j × e × i × β × n × h.
- ch 6 [low] Section 4, Lax equivalence paragraph: "stability alone can converge to the wrong equation" is garbled grammar and reads as a false statement.
- ch 6 [low] Section 3 table and CFL discussion: The strict condition for the explicit wave scheme is s < 1. At |s| = 1 exactly, the two roots coincide at θ = π (G = −1 double), and that mode grows linearly with the step count rather than staying bounded.
- ch 7 [high] Section 2, weak form paragraph: The text says the boundary term [u'v] is removed only when the boundary condition is Dirichlet with v=0. The term is a product u'v, so it also vanishes on a homogeneous Neumann boundary where the prescribed flux u' is zero. Quiz Q6 states this correctly, so the body contradicts the quiz.
- ch 7 [low] Lead and Section 1: The acronyms CFD and PDE are used without being expanded at first use.
