# Fact review: Design of Reinforced Concrete Structures lessons (20), ufe-subject-pipeline step 3a

One thread, Opus high. You did not write these lessons: review them as a stranger would.

Inputs (repo SwathishThiyagu/ufe-books, clone with push access):
- the 20 lessons, each on its orphan branch `lesson/<id>` (folder `<id>/` with html, mp3, words.json, final .js, .pron.json, sheet png):
  ce-rcc-u1-L1 ce-rcc-u1-L2 ce-rcc-u1-L3 ce-rcc-u2-L1 ce-rcc-u2-L2 ce-rcc-u2-L3 ce-rcc-u3-L1 ce-rcc-u3-L2 ce-rcc-u3-L3 ce-rcc-u4-L1 ce-rcc-u4-L2 ce-rcc-u4-L3 ce-rcc-u5-L1 ce-rcc-u5-L2 ce-rcc-u5-L3 ce-rcc-u5-L4 ce-rcc-u6-L1 ce-rcc-u6-L2 ce-rcc-u6-L3 ce-rcc-u6-L4
- the library books `books/civil/ce-rcc/ce-rcc-u1..u6.html` on main (the lessons may say only what these say)
- the engine `pipeline/lessons/engine/` (v4.6), `pipeline/SLOP.md` (the audit rules, section C is yours)

For every lesson, read the final .js and look at its sheet once:
1. Recompute in python every worked example (every calc stage), every model answer, both exam traps (the "Don't write"
   must be false under every common convention, and the stated wrong result must be what the mistake really gives),
   every number drawn in a picture, the recap numbers. Units, signs and conventions must be the same on every board,
   picture and answer. Check working stress against limit state values, factored against service loads, effective depth d against overall depth, and IS 456 clause values on every board.
2. Every exam question (pq) shows all the givens its answer uses; the answer uses only those and what the lesson showed.
3. Every claim is in the book or follows from it; no overstated facts (keep the book's conditions and assumptions).
4. Pictures agree with the narration and their own numbers; every curve is drawn from computed points. No college names,
   city names, publisher names, unit, chapter or lesson numbers on screen or in the voice.
Known already from the writers and correction threads (verify each; fix the book where it is wrong; the lessons already show
the right value unless noted; values marked "verify" were taken from memory: check them against a standard source and fix
or soften the book if they are off):
- u1: 1.3 ex2 0.542x20x300=3254 (3252); Fig 1.7.1 0.0038 'yield strain' -> strain at 0.87fy; 1.7 lead 'Only a few universities derive'.
- u2: 2.5 WE check xu 126.0 not 126.3, Mu 152.1 not 152.6; 2.5 lead 'Only a few universities teach the aids'; 2.6 figure sources line garbled; 2.6 fs 200.7/169.5 (book 200.8/169.6).
- u3: Fig 3.2.1 sixth stirrup at 1.05 m past the 1.0 m change (cosmetic).
- u4: Fig 4.3.1 balcony 'w = 12.0 kN/m' but example uses 11.25; 4.4 trap 1 '4.50 instead of 5.10, about 13 % low' -> 11.8 % low; 4.2 'My(+) 146, raised to the minimum 144' (146 > 144); 4.5 step 9 1.33 without drop -> 1.32.
- u5: 5.3 WE1 "Pu emin = 1200 x 0.0237 = 0.0" -> 28.4 kN m; 5.8 WE step 6 "1.5 m below the top" -> "above the base"; 5.1 WE2 Puz 1579.5 not 1579.6; 5.2 WE1 2075.3 not 2075.4; 5.3 WE2 exponents 1.646/1.506 need superscript.
- u6: 6.8 WE step 7 '-50 kN m sagging' -> '+50'; 6.6 WE1 answer bottom stress 3.12 -> 3.13; 6.2 WE 6.17x8=49.3 and 78.9 from unrounded m (49.4, 79.0).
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
Log the findings in `pipeline/SLOP.md` under "Design of Reinforced Concrete Structures fact review (Nov 2026)", in the style of the rows there, and write
this file's findings section (append "## Findings" below) with per lesson: findings, fixed / not fixed, commits.
No thumbnails of any kind.

Hand back in under 20 lines by messaging the thread that asked (thread id
cmsg_01VwvcZRx1mMD7zJQeF8gbhCSEDpjn61f27m6aCSWHGR7t): per lesson, the findings and fixed / not fixed, the new commits,
every book fix. Do not write to /mnt/project-files or the person's computer, and do not message the person.

## Findings

Reviewed 21 Nov 2026; details in pipeline/SLOP.md, "Design of Reinforced Concrete Structures fact review (Nov 2026)".
Every fixed lesson rebuilt with --revoice; --check OK, cuecheck 0 late cues, sheet clean, play-through OK.

- u1-L1: clean. No commit.
- u1-L2: ULM example compared the steel strain with 0.0021 (fy/Es); now fy/Es + 0.002 = 0.0041. Fixed, 5ea7f06.
- u1-L3: clean. No commit.
- u2-L1: clean. No commit.
- u2-L2: flanged Ast numerator 749,600 → 749,050; Q2 now gives fsc = 353 at d′/d = 0.10. Fixed, 4e0fce7. Not fixed (cosmetic): 926 vs 927 from unrounded pt; fsc Asc without the concrete deduction (book convention).
- u2-L3: fs 200.8 / 169.6 → 200.7 / 169.5 everywhere (line re-voiced); next card → Behaviour of RC beams in shear. Fixed, 734a791.
- u3-L1: trap ceiling τv 1.19 → 1.09; stirrup-zone figure's sixth close stirrup past 1.0 m, 300 mm zone now from 1.15 m. Fixed, 731e142.
- u3-L2: next card title completed, "Lap splices and curtailment of bars". Fixed, 2b71cbc.
- u3-L3: cut-off question now gives the 8 mm stirrups @ 300 its shear check uses. Fixed, 2ac8773.
- u4-L1: clean (sources line ends ".)", left). No commit.
- u4-L2: clean. No commit.
- u4-L3: clean. No commit.
- u5-L1: clean (Pb 349.4 vs 348.1 by strain compatibility, k unchanged, left). No commit.
- u5-L2: biaxial question now gives 40 mm cover and 8 mm ties. Fixed, 4b45661. Not fixed (cosmetic): 0.819 vs 0.818.
- u5-L3: clean. No commit.
- u5-L4: wall question now gives M20, Fe415, vertical back face, cover 50 mm; next card → Basic principles and advantages of prestressing (re-voiced). Fixed, 6be0194.
- u6-L1: clean. No commit.
- u6-L2: clean. No commit.
- u6-L3: clean. No commit.
- u6-L4: primary moment +50 kN·m sagging (was −50 "sagging"); last card "Revise from the start" (re-voiced). Fixed, ba151b3.

Book fixes, e7565f2 (check_book --render OK, u1 to u6): u1 0.5424 / 3254, ULM strain 0.0041, Fig 1.7.1 caption;
u2 749 050, 2.5 check xu 126.0 and Mu 152.1, 2.6 fs 200.7 / 169.5; u3 Fig 3.2.1 stirrups; u4 Fig 4.3.1 w 11.25,
4.2 My(+) wording, 4.4 trap 11.8 %, 4.5 τv 1.32; u5 Puz 1579.5, 2075.3 kN, Pu emin 28.4 kN·m, wall givens, tank
"above the base"; u6 m 6.166, 3.13, primary +50 sagging; 11 "only a few universities / syllabi" sentences reworded.
No city names in any book or lesson. Not changed: u2 Fig 2.6.1 source line (renders whole), u5 5.3 WE2 exponents
(already superscripts).
