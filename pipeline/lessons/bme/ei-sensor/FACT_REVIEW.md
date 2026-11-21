# Fact review: Sensors and Transducers lessons (24), ufe-subject-pipeline step 3a

One thread, Opus high. You did not write these lessons: review them as a stranger would.

Inputs (repo SwathishThiyagu/ufe-books, clone with push access):
- the 24 lessons, each on its orphan branch `lesson/<id>` (folder `<id>/` with html, mp3, words.json, final .js, .pron.json, sheet png):
  ei-sensor-u1-L1 ei-sensor-u1-L2 ei-sensor-u1-L3 ei-sensor-u2-L1 ei-sensor-u2-L2 ei-sensor-u2-L3 ei-sensor-u3-L1 ei-sensor-u3-L2 ei-sensor-u3-L3 ei-sensor-u4-L1 ei-sensor-u4-L2 ei-sensor-u4-L3 ei-sensor-u4-L4 ei-sensor-u4-L5 ei-sensor-u5-L1 ei-sensor-u5-L2 ei-sensor-u5-L3 ei-sensor-u5-L4 ei-sensor-u5-L5 ei-sensor-u6-L1 ei-sensor-u6-L2 ei-sensor-u6-L3 ei-sensor-u6-L4 ei-sensor-u6-L5
- the library books `books/eie/ei-sensor/ei-sensor-u1..u6.html` on main (the lessons may say only what these say)
- the engine `pipeline/lessons/engine/` (v4.6), `pipeline/SLOP.md` (the audit rules, section C is yours)

For every lesson, read the final .js and look at its sheet once:
1. Recompute in python every worked example (every calc stage), every model answer, both exam traps (the "Don't write"
   must be false under every common convention, and the stated wrong result must be what the mistake really gives),
   every number drawn in a picture, the recap numbers. Units, signs and conventions must be the same on every board,
   picture and answer. Check bridge excitation and output (mV against V), sensitivity units, and every biomedical application against the book.
2. Every exam question (pq) shows all the givens its answer uses; the answer uses only those and what the lesson showed.
3. Every claim is in the book or follows from it; no overstated facts (keep the book's conditions and assumptions).
4. Pictures agree with the narration and their own numbers; every curve is drawn from computed points. No college names,
   city names, publisher names, unit, chapter or lesson numbers on screen or in the voice.
Known already from the writers and correction threads (verify each; fix the book where it is wrong; the lessons already show
the right value unless noted; values marked "verify" were taken from memory: check them against a standard source and fix
or soften the book if they are off):
- u3: Fig 3.5.1 labels 'certain within 4.5 mm' and 'target 7.3 mm' overlap.
- u4: 4.9 'Only a few universities teach this loop in detail'; Fig 4.6.1 'meets the wall 75.2' label overlaps top cladding label.
- u5: 5.9 trap 'so preference sits on top' -> 'p_reference' (lost subscript).
- u6: Fig 6.6.1 phases A,B,C,D but text A,B,A',B'; 6.4 150 bar x 1963.5 mm2 = 29 452 N -> 29.5 kN not 29.4.
- All units: the generator cut the figs-note source titles mid-phrase and many figure halves through their drawings; the
  writers rewrote and re-cut them. Confirm each lesson's sources are whole and each bookfig scene shows a whole figure.
Every "few universities" sentence and every city name in the books is something students see: reword each and check no
lesson narrates or draws one.
Lessons, must check: many lessons dropped some of the book's worked examples to fit the 880-word budget: check each
ribbon's "N worked examples" matches the calc scenes (no digits on screen), and that no recap or answer relies on a dropped
example. Check every lesson's next card names the next lesson's first chapter (the last lesson: "Revise from the start").

Fix every must-fix item in the lesson .js, rebuild with `lesson_build.py --revoice` (only changed lines are voiced; set
up Kokoro and the fonts as the ufe-unit-lessons skill says; create out/ before building; set your own TMPDIR), rerun
--check, `cuecheck.py` and `lesson_sheet.py --frames --play`, and push a new commit to the same `lesson/<id>` branch (keep
the folder layout and names). Where the book is wrong too, fix the book on main as a new commit (never delete or rewrite a
chapter) and rerun `python3 pack/check_book.py <book> packets/<unit>.json --render` (needs Python playwright 1.63.0).
Log the findings in `pipeline/SLOP.md` under "Sensors and Transducers fact review (Nov 2026)", in the style of the rows there, and write
this file's findings section (append "## Findings" below) with per lesson: findings, fixed / not fixed, commits.
No thumbnails of any kind.

Hand back in under 20 lines by messaging the thread that asked (thread id
cmsg_01VwvcZRx1mMD7zJQeF8gbhCSEDpjn61f27m6aCSWHGR7t): per lesson, the findings and fixed / not fixed, the new commits,
every book fix. Do not write to /mnt/project-files or the person's computer, and do not message the person.

## Findings

Reviewed 21 Nov 2026 (all 24 lessons, all six books). Every worked example, model answer, trap, picture and recap number
recomputed; every pq shows its givens; ribbon2 matches the calc scenes in all 24; every bookfig rendered at its last
frame and scanned for overlapping or cut text. Full table in pipeline/SLOP.md, "Sensors and Transducers fact review
(Nov 2026)". Each fixed lesson was rebuilt with --revoice (only changed lines voiced); each --check OK, cuecheck 0 late
cues, sheet 0 page errors, 0 cue failures, 0 text outside the safe area, play-through OK.

- u1-L1, u1-L2, u1-L3, u2-L1, u2-L2: clean. Not changed.
- u2-L3: next card named the next unit ("Inductive and capacitive transducers"); now "Self and mutual inductance transducers; variable reluctance". Fixed 256498e.
- u3-L1: sources cut mid-phrase. Fixed b224860.
- u3-L2: Fig 3.5.1 "target 7.3 mm" label on the brass label, axis title on the legend; sources. Fixed 9455828.
- u3-L3: next card named the next unit; now "Piezoelectric transducers and their signal conditioning"; sources. Fixed 3755262.
- u4-L1, u4-L2, u4-L4: sources only. Fixed 3debfb3, 69f90d3, b6e1274.
- u4-L3: Fig 4.6.1 ray is the cone edge, so it meets the wall at θc = 75.2°, not "more than θc" (label and voice); sources. Fixed 67fdbc3.
- u4-L5: next card "UP NEXT / Next topic / Chemical, Smart and Micro Sensors"; now "Chemical sensors and biosensors"; Q3 answer's "a stable supply and cooling also cut dark pulses" dropped; sources. Fixed 9b6d4c4.
- u5-L1 … u5-L5: sources only (the 5.9 p_reference trap is not in u5-L5; fixed in the book). Fixed 3a6c1cb, e0233c3, 137dc3a, 51099fd, c6f9e32.
- u6-L1: sources. Fixed a2fc434.
- u6-L2: Fig 6.4.1 29.4 kN → 29.5 kN; sources. Fixed 54c21ab.
- u6-L3: Fig 6.6.1 phases A, B, A′, B′ (were A, B, C, D); sources. Fixed af7439f.
- u6-L4: "Wheatstone … up to megohms" not in the notes; now "down to about one ohm"; sources. Fixed 9fa13b5.
- u6-L5: last card now "Revise from the start" (card and voice); sources. Fixed 8877909.

Books, 161c30a on main (check_book.py --render OK on u1, u3, u4, u5, u6): u1 New Delhi line reworded; u3 Fig 3.5.1
labels; u4 Fig 4.6.1 label (θc, overlap); u4 4.9 "only a few universities" reworded; u4 4.10 dark-pulse sentence; u5
5.9 trap p_reference → "the reference pressure, p₁"; u6 6.4 29.4 → 29.5 kN (×6 plus the aria label); u6 Fig 6.6.1 phases.
