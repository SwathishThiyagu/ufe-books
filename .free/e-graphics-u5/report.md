# e-graphics-u5: free-model run

- Book: `books/common/e-graphics/e-graphics-u5.html`
- Status: ok
- Model calls so far: 20 (74,209 tokens in, 254,787 out), 10.9 minutes

## Checker

```
e-graphics-u5.html: 4 chapters, 10023 words, 5 figures, 98 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [high] Section 1 and Section 4: Section 1 says the angle between any two isometric axes is 120°, but Section 4 tells the reader to take z up the vertical while the other two axes rise at 30° above horizontal. With z upward, the angle between z and each slanted axis is 60°, not 120°. A student following both will draw contradictory axes.
- ch 1 [low] Quiz Q2: The answer says 'exactly √(2/3) = 0.8165'. The number 0.8165 is rounded, not exact. The exact value is √(2/3) ≈ 0.81649658.
- ch 1 [low] Worked example 1, step 7 and output: The worked example gives the ratio as 50 ÷ 40.8 = 1.2255, but Section 4 and the exam traps give 1.2247. The example uses 0.816 while the rest uses 0.8165, so the ratio is inconsistent.
- ch 2 [high] Section 1, bullet list: Triangular prism: It says to draw the base triangle from three isometric lengths. For a triangular prism whose base edges are not parallel to isometric axes, those sides are non-isometric lines; their drawn lengths are not simply 0.816 times the true lengths. Scaling all three sides gives a wrong base triangle.
- ch 2 [high] Section 3: Hemisphere on prism: A prism top face is a polygon, not an ellipse. 'draw prism top ellipse' tells the student to draw the wrong shape.
- ch 2 [high] Worked example 1, step 8: 'Draw the two cone generators from the apex tangent to the base ellipse' is ambiguous. Earlier 'base ellipse' means the cylinder's bottom ellipse. The cone generators must be tangent to the cone's own base ellipse, which is the cylinder's top ellipse.
- ch 2 [low] Section 1, step: Mark the overall isometric box Li × Wi × hi: Wi is used but never defined. The formula block defines Li and hi only.
- ch 2 [low] Lead: 'three 30° axes' is imprecise. One isometric axis is vertical; only the other two make 30° with the horizontal. A student may think all three axes are at 30°.
- ch 2 [low] Section 1: 'A rectangular prism uses an isometric rectangle': The isometric projection of a rectangle is a parallelogram, not a rectangle. 'Isometric rectangle' is not the standard term and can mislead.
- ch 2 [low] Section 3: Cone on cylinder: The instruction assumes the cone base is the same as the cylinder top ellipse. If the cone has a smaller base diameter, drawing only the cylinder top ellipse and then the apex omits the cone base ellipse.
- ch 3 [high] Section 2, lines about a line parallel to PP: The stated reason is geometrically wrong. Rays from S to far points of a line parallel to PP do become parallel to that line in the limit (they approach its direction). The correct reason there is no vanishing point is that the ray through S parallel to the line is itself parallel to PP, so it never meets PP.
- ch 3 [high] Quiz Q2: The answer repeats the wrong reasoning from Section 2: it says rays to far points 'stay parallel to the line', which suggests they never take the line's direction. In fact they do approach it; the vanishing ray is simply parallel to PP and so never meets PP.
- ch 4 [high] Quiz Q2, answer: The answer says a nearer corner's 'height above the ground line ... [is] multiplied by a bigger number'. That is false. The height is y = H + t(h − H), so t scales the distance from the horizon, not the height. For a point below eye level a larger t makes y smaller, which is exactly what the worked example shows: the near base corners sit at 15 mm while the far base corners sit at 30 mm.
- ch 4 [low] Section 2, paragraph after the formula: 'the corner appears t times its plan offset from the centre line' is true only when SP lies on the central plane. Section 1 allows SP to be off that plane, and then the shrinkage is measured from the vertical line through SP, not from the centre line.
- ch 4 [low] Section 3, cylinder paragraph: 'Two of the twelve are the extreme points' is generally untrue. The points where the rays from SP are tangent to the base circle do not fall on twelve evenly spaced points, so taking them as two of the twelve gives a wrong outline and a wrong silhouette.
- ch 4 [low] Worked example 1, step 8: The list of visible edges leaves out the near base edge, which is visible because the near face of the prism faces the eye. A student may dash it as hidden.
- ch 4 [low] Worked example 1, step 3: The step says 'each top corner', but the 15 mm offset applies to the base corners of the near edge as well. Read literally, it leaves the base corners without a lateral position.
