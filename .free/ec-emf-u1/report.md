# ec-emf-u1: free-model run

- Book: `books/ece/ec-emf/ec-emf-u1.html`
- Status: ok
- Model calls so far: 16 (54,340 tokens in, 122,092 out), 3.3 minutes

## Checker

```
ec-emf-u1.html: 5 chapters, 10125 words, 6 figures, 104 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [high] Section 2 (dot product), last paragraph: It says the dot product appears 'in Unit 5 inside the Poynting vector'. The Poynting vector is S = E×H, a cross product, not a dot product. As written, a student will carry the wrong formula forward.
- ch 1 [low] Figure caption: 'the cross product is the only operation here that changes direction' is misleading. Adding two vectors, multiplying by a negative scalar, and differentiating a vector can all give a vector in a new direction (Q7 itself shows dA/dt is perpendicular to A). A student may wrongly believe a derivative keeps the direction of the vector.
- ch 2 [low] Section 2 (and quiz Q3): The chapter defines atan2(y, x) as returning a value in [0, 2π). Most software students will actually use (Python, C, MATLAB, spreadsheets) returns atan2 in (−π, π], so a point like (0, −2) gives −90°, not 270°, and the student may think the quiz answer is wrong.
- ch 2 [low] quiz Q7: The answer states the patch area as if exact, but r² sin θ dθ dφ is exact only for infinitesimal dθ, dφ; with finite 0.01 rad and 0.02 rad it is an approximation.
- ch 3 [low] Exam traps, fourth bullet: The sentence 'the scale factors multiply the components before differentiating' is true for divergence and curl but false for the gradient, where the derivative is divided by h (for example (1/ρ)∂φ/∂ϕ). A student reading the bullet as a general rule may write ∇φ = hρ ∂φ/∂ρ ρ̂ + …, which is wrong.
- ch 4 [high] Beyond: It says finite element and boundary element solvers both rewrite a differential equation as a boundary integral. That is true for boundary element solvers, but not for finite element solvers, which use the divergence theorem to build a weak form with volume integrals and boundary terms. A student would misunderstand how FEM works.
- ch 4 [low] Worked example 1, steps 1 and 4-6; Quiz Q5 and Q6: Divergence and curl values are written as bare numbers: 9, 3, -1, -k. With coordinates in metres, these quantities carry units, and leaving them out can make a student think divergence and curl are dimensionless.
- ch 4 [low] Section 4, quick test: "A uniform rotation has constant curl, so a loop integral is nonzero" is overgeneralized. For a loop whose area vector is perpendicular to the curl, the circulation is zero.
- ch 4 [low] Section 2, definition list: The closed-surface and closed-line symbols are written as ∮S and ∮L, which read like a product of an integral sign and a letter. The subscript is missing.
- ch 4 [low] Section 2 and Section 3: The Cartesian divergence formula uses Ax, Ay, Az and the curl rule uses components of ∇×A without defining them. The worked example defines i, j, k, but not these component symbols.
- ch 5 [low] section 1, surface integral paragraph: "The result is the net field crossing the sheet" describes the output as a field, not a scalar sum. A student may think ∬_S A·dS returns a vector, or that it is the field magnitude rather than the flux.
- ch 5 [low] exam traps, third bullet: The condition "if f and dl are positive" is confusing. The element of a scalar line integral is the arc length ds, which is never negative; the sign of the integral depends only on the sign of f.
- ch 5 [low] section 1, volume integral: The boxed formula ∭_V ρ dV is shown before the sentence that defines it, so the definitions of ρ and dV come after the symbol they explain.
