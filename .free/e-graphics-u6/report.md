# e-graphics-u6: free-model run

- Book: `books/common/e-graphics/e-graphics-u6.html`
- Status: ok
- Model calls so far: 50 (190,864 tokens in, 370,057 out), 9.2 minutes

## Checker

```
e-graphics-u6.html: 9 chapters, 17373 words, 10 figures, 170 KB
OK
```

## For the reviewer

- chapter 2: the figure cannot be drawn: note "n sides, vertex radius" runs off the right edge; shorten it
- chapter 9: the figure cannot be drawn: tree is too wide (8 leaves); use fewer leaves or shorter labels
- chapter 2: the figure could not be drawn; a plain box diagram stands in for it

## Reviewer notes (after any revision)

- ch 1 [high] Section 4 (CAD route for the cylinder), the centre-line bullet: The front-view axis line is drawn as a horizontal line 40,100 to 120,100, but the cylinder stands on the horizontal plane, so its axis is vertical and the front view is a 60 × 40 rectangle from (50,80) to (110,120). A vertical axis must be a vertical centre line at x = 80, from y = 80 to y = 120 (drawn a few millimetres past the outline). The line given lies across the rectangle and is not an axis.
- ch 1 [high] Quiz Q5 (and its answer): The answer contradicts itself: a left-to-right window picks only objects fully inside it, so if the line is fully enclosed inside the rectangle, the window takes the line too, not the rectangle alone. The question also never says whether the line ends inside the rectangle or passes out of it, so neither 'rectangle only' nor 'both' can be answered reliably.
- ch 1 [low] Section 1, first line, and Quiz Q1: The text says the CAD window has 'six working parts' but then describes five (menu bar, toolbars/ribbon, drawing area, command line, status bar), and the lead and Q1 also count five. A student counting along will be confused.
- ch 1 [low] Section 3, object snap paragraph: 'switch it on once in the dialog with F3' mixes two things. F3 is a toggle key that turns running object snap on or off; the snap settings themselves are set in the Drafting Settings dialog (DSETTINGS, or right-click the OSNAP button).
- ch 1 [low] Section 4, top view: A circle needs two centre lines crossing at its centre. Only the horizontal one (30,40 to 130,40) is given; the vertical centre line through (80,40) is missing.
- ch 1 [low] Section 3, zoom paragraph: 'Real time is the mouse wheel' is loose. The wheel gives a step zoom in and out about the cursor; the real-time zoom option is started from the ZOOM command and driven by dragging.
- ch 2 [high] Exam traps, trim/extend trap: The claim about pressing Enter is wrong for standard CAD. At the 'Select cutting edges' prompt, pressing Enter takes the default <select all>, so every object becomes a cutting edge and the picked object is trimmed normally; it does not 'disappear'. A student who follows this trap will avoid the fastest and correct way to trim.
- ch 2 [low] Section 4, last sentence: 'In the hexagon below, the polygon command finds the circle centre because the centre snap is on' clashes with the worked example below, where the centre is typed as (100, 100) mm, not snapped. The polygon command does not find anything by itself; the user snaps to it.
- ch 3 [high] Section 2: It says ISO uses a comma or a space as the decimal marker (60,5 or 60 5). A space is not a decimal marker in ISO practice; it is used to group thousands.
- ch 3 [high] Section 1: Lock is described as making objects unselectable. In common CAD practice, objects on a locked layer remain visible and can often still be selected for reference, but they cannot be edited.
- ch 3 [low] Figure caption: It says outline, hidden and centre lines are switched on or off together. Separate layers are switched independently; only objects of the same layer go together.
- ch 3 [low] Exam traps, first trap: Scale the geometry at plot time is unclear and can suggest changing model geometry. The intended action is to set the plot scale, not edit geometry or DIMLFAC.
- ch 3 [low] Worked example 1, answer: The phrase text 60 ±0.05 measuring 30 mm on paper is ambiguous: the text does not measure 30 mm; the dimensioned length does.
- ch 3 [low] Quiz Q4: The values +0.05 and +0.02 are called limits, but they are deviations. Limits are the final sizes 20.05 mm and 20.02 mm.
- ch 4 [high] Worked example 1, step 5: The line says 4 × 53.7 = 214.6 mm³, but 4 × 53.7 = 214.8 mm³. The value 214.6 comes from the unrounded 53.65 mm³.
- ch 4 [low] Worked example 1, step 1: A 100 mm × 60 mm rectangle is not fully constrained by two dimensions alone. Its position on the datum plane is still free, so the sketch is under-constrained unless a corner is fixed and the sides are horizontal and vertical.
- ch 4 [low] Quiz Q5: The Ø20 hole in the worked example is central, so the R5 corner fillets do not remove any edge or face the hole is located from. Moving the fillet above the hole would not break that particular rebuild; the answer describes a different part.
- ch 4 [low] Exam traps, first bullet: A thin feature on an open profile produces a thin solid wall, not a "thin-walled sheet"; a sheet is a surface with no thickness.
- ch 4 [low] Section 1, constraints paragraph: The sentence says geometric constraints remove shape freedom, but coincident and concentric constraints remove positional freedom, not shape freedom.
- ch 5 [high] Figure caption: The sentence 'Notice that B minus A would remove the block instead' is wrong. In B − A the block A is the tool solid; nothing is removed from the block. The result is the cylinder with the part inside the block trimmed away, so the block stays solid and no hole appears.
- ch 5 [high] Exam traps, first bullet: 'B − A deletes the plate instead of cutting the hole' is a false statement, and it contradicts Worked example step 6, which says B − A leaves only the cylinder outside the block. B − A never deletes plate material; it just fails to cut the hole.
- ch 5 [low] Section 2: 'The same solid can look correct in shaded mode and wrong in wireframe' reads as if the display mode changes the geometry. Display mode changes only the view.
- ch 5 [low] Section 2: 'normals' is used without a definition, and the brief requires every term to be defined at first use.
- ch 6 [high] Worked example 1, steps 2–5 and answer: The area is computed with π/4 × (OD² − ID²). That formula gives the annular area of a cross-section perpendicular to the pipe axis, not the area of the cut face in a full section taken along the axis as the question states. In the axial section the cut face is two rectangles, 100 mm × 10 mm each, so the gross area is 2000 mm², not 2199.1 mm². Step 3 ("Length 100 mm ... does not enter the area") is also wrong, because in a longitudinal section the pipe length does enter the area.
- ch 6 [high] Quiz Q5: The answer 2199.1 mm² is the annular area of a section taken perpendicular to the axis, but the question says "in a full section" just after an example in which the full section is taken along the axis. For an axial full section the cut face is 100 × (80 − 60)/... i.e. 2 × 100 mm × 10 mm = 2000 mm². A student following the example cannot tell which plane is meant.
- ch 6 [high] Section 3 (unhatched parts) and Quiz Q3: The chapter calls shafts, bolts, nuts, keys and pins "thin elements" and Q3 justifies leaving a shaft unhatched by saying "it is a thin element; hatching would make it look like a thick solid wall". That reason belongs to ribs and webs only. A shaft is a solid of revolution, not a thin element, and a student who repeats this in an exam loses marks.
- ch 6 [low] Section 1, first-angle and third-angle sentence: "In first-angle the view from the front is placed on the opposite side" is confusing: the front view is the base view, so there is nothing for it to be placed opposite to. Students will not get the rule from this.
- ch 6 [low] Section 2, cutting-plane line: Calling the cutting plane a "thick chain line" is incomplete. Standard practice is a chain line that is thick at the ends and at every change of direction, thin in between. This matters most for the offset section described in the same paragraph, where the bends must be drawn thick.
- ch 7 [high] Worked example 1, step 1 (and Quiz Q4): Grip is defined as including the nut height. In standard fastener practice the grip is the total thickness of the clamped members only (the flanges and the washers, one under the head and one under the nut). The nut is part of the fastener, not a clamped member, so folding its 10 mm into the grip contradicts the textbook definition and would cost marks in an exam.
- ch 7 [low] Exam traps, second bullet: Says an under-constrained part may slide during animation or an interference check. An interference check is a static volume test on the current positions; it does not move parts. The real risk is that a free part drifts or is dragged into an overlap and then shows as a clash.
- ch 8 [high] Section 3 (surface finish symbol): The chapter says a number above the extension line is the machining allowance. On the standard surface texture symbol the number above the horizontal extension line is the surface texture parameter (for example Ra 1.6). The machining allowance is written to the left of the symbol, not above the extension line. A student following this will put the allowance in the wrong place on the drawing.
- ch 8 [low] Section 1: 'Grades run IT01, IT0, IT1 up to IT16 ... and IT16 the coarsest' is incomplete. Current ISO 286 tables continue to IT17 and IT18, so IT16 is not the coarsest grade. Some older Indian tables stop at IT16, which is where the confusion comes from.
- ch 8 [low] Section 2 (fit examples): The example given for H7/k6, a bearing outer ring in a housing, does not match the designation. With the housing as the hole and the shaft as the k6 part, the example is loose; a bearing outer ring in a housing bore is normally specified in the shaft-basis form (housing bore K7 against shaft h6).
- ch 8 [low] Exam traps, second bullet: 'Writing tolerance = −0.020 mm for a shaft loses marks; the tolerance there is 0.013 mm' muddles two things: −0.020 mm is the lower deviation (ei) of the g6 shaft, not a tolerance. A student may read it as 'the tolerance is a deviation of 0.013'.
- ch 9 [high] Quiz Q6: The premise is impossible. In a half-section only one half (the upper half) is cut; the other half is an outside view, where a key sunk in the top of the shaft is hidden and cannot appear. The answer also says the two portions of the same key are 'each hatched at its own angle', but hatching identifies a part, so one part gets one hatch direction, never two.
- ch 9 [low] Section 3: 'Must be hatched in both the shaft half and the hub half' is unclear: the key is one part, and half of it lies in the shaft keyway and half in the hub keyway, so hatching it in two directions would break the rule that one part carries one hatch pattern. Many drawing offices leave a key cut lengthwise unhatched altogether.
- ch 9 [low] Section 4: 'Hatch the shaft, key, flange and bolts at different angles' contradicts the standard sectioning rule: shafts, keys, pins, bolts and nuts cut longitudinally are drawn to outline and left unhatched. Also 'the top half cut away' is ambiguous — cut away suggests removed, not sectioned.
- ch 9 [low] Section 1, formula: The factor 1.2269 gives the minor (root) diameter of the external thread, not of a thread in general. A student who applies it to a nut gets a wrong value; the basic minor diameter of the internal thread is d − 1.0825p, which for M12 × 1.75 is 10.11 mm, not 9.85 mm.
- ch 9 [low] Exam traps, fourth trap: The sentence 'Crushing acts on h/2, so half the force per unit area is double' is garbled and does not say what goes wrong with the mark.
- ch 9 [low] Section 2: It says the bolt head is drawn from 'three approximate proportions' but then lists five quantities, including washer thickness and washer outside diameter, which are not part of the bolt head.
