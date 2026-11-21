# Fact review: Aircraft Structures lessons (26), ufe-subject-pipeline step 3a

One thread, Opus high. You did not write these lessons: review them as a stranger would.

Inputs (repo SwathishThiyagu/ufe-books, clone with push access):
- the 26 lessons, each on its orphan branch `lesson/<id>` (folder `<id>/` with html, mp3, words.json, final .js, .pron.json, sheet png):
  ae-struct-u1-L1 ae-struct-u1-L2 ae-struct-u1-L3 ae-struct-u1-L4 ae-struct-u1-L5 ae-struct-u2-L1 ae-struct-u2-L2 ae-struct-u2-L3 ae-struct-u2-L4 ae-struct-u3-L1 ae-struct-u3-L2 ae-struct-u3-L3 ae-struct-u3-L4 ae-struct-u4-L1 ae-struct-u4-L2 ae-struct-u4-L3 ae-struct-u5-L1 ae-struct-u5-L2 ae-struct-u5-L3 ae-struct-u5-L4 ae-struct-u5-L5 ae-struct-u6-L1 ae-struct-u6-L2 ae-struct-u6-L3 ae-struct-u6-L4 ae-struct-u6-L5
- the library books `books/aero/ae-struct/ae-struct-u1..u6.html` on main (the lessons may say only what these say)
- the engine `pipeline/lessons/engine/` (v4.6), `pipeline/SLOP.md` (the audit rules, section C is yours)

For every lesson, read the final .js and look at its sheet once:
1. Recompute in python every worked example (every calc stage), every model answer, both exam traps (the "Don't write"
   must be false under every common convention, and the stated wrong result must be what the mistake really gives),
   every number drawn in a picture, the recap numbers. Units, signs and conventions must be the same on every board,
   picture and answer. Check sign conventions for bending (sagging/hogging, Ixy), shear flow direction, and boom areas on every board.
2. Every exam question (pq) shows all the givens its answer uses; the answer uses only those and what the lesson showed.
3. Every claim is in the book or follows from it; no overstated facts (keep the book's conditions and assumptions).
4. Pictures agree with the narration and their own numbers; every curve is drawn from computed points. No college names,
   city names, publisher names, unit, chapter or lesson numbers on screen or in the voice.
Known already from the writers and correction threads (verify each; fix the book where it is wrong; the lessons already show
the right value unless noted; values marked "verify" were taken from memory: check them against a standard source and fix
or soften the book if they are off):
- u1: sources 'Peery and A. S. Azar' -> J. J. Azar. 1.8 trap stall line 'under-predicts' -> over-predicts (1.58 at VS1 vs 1); 1.8 WE2 2.84/2.5 = 1.136 not 1.135; 1.6 lead 'universities'; Fig 1.5.1 CFRP E/rho 81.2 -> 81.3.
- u2: 2.3 and 2.8 WE2 empty 'Answer:' line; 2.3 unit load '1 kN'; Fig 2.8.1 carry-over note in BC column.
- u3: 3.7 max-principal factor 2.36 -> 2.35 (250/106.16=2.355; 3.6 says 2.35).
- u4: 4.1 WE2 mixes rounded ybar 28.68 with exact products; 4.5 model answer 'extra terms' are approximate (drop Ixy^2).
- u5: 5.5 WE1 "q2 = 1.1212q1" -> 0.8919q1, "(136,061)q1" -> 124,595q1 (finals right); Fig 5.6.1 caption "a third of the 200 mm skin panel" -> half, also "mid-stringer takes a third"; Fig 5.2.1 caption peak 5.36 at s=13.3 not 5.02.
- u6: Gerard two-corner constants omitted; long-plate k 5.42/6.97 and k_s fit unchecked. 6.1 Q3 model answer "adds Poisson term nu*ky" -> restraint removes anticlastic curvature.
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
Log the findings in `pipeline/SLOP.md` under "Aircraft Structures fact review (Nov 2026)", in the style of the rows there, and write
this file's findings section (append "## Findings" below) with per lesson: findings, fixed / not fixed, commits.
No thumbnails of any kind.

Hand back in under 20 lines by messaging the thread that asked (thread id
cmsg_01VwvcZRx1mMD7zJQeF8gbhCSEDpjn61f27m6aCSWHGR7t): per lesson, the findings and fixed / not fixed, the new commits,
every book fix. Do not write to /mnt/project-files or the person's computer, and do not message the person.

## Findings

Book fixes on main: b400751 (all six books; check_book --render OK). Details and the recomputed values are in
pipeline/SLOP.md, "Aircraft Structures fact review (Nov 2026)".

- u1-L1, u1-L2, u1-L4, u1-L5: clean (u1-L4 already shows 1.135 and "over-predicts"). No change.
- u1-L3: CFRP E/ρ 81.2 → 81.3 in figure and recap. Fixed 16ba3d1.
- u2-L1: Q3 board used the unshown U = P²L³/(96EI); now U = ∫M² dx/(2EI) ∝ 1/I. Fixed b715e68.
- u2-L2, u2-L3: clean. No change. (The "empty Answer:" lines of 2.3 and 2.8 WE2 were not found in the book or lessons.)
- u2-L4: Fig 2.8.1 carry-over note in the BC column, moved under BA. Fixed 5240633.
- u3-L1, u3-L2: clean. No change.
- u3-L3: sources credited Timoshenko & Gere with failure theories. Fixed 479496c.
- u3-L4: 2.35 already right; sources swapped to Suresh (fatigue). Fixed 891a49a.
- u4-L1: "-47.8 MPa" hyphen for minus (cosmetic). Fixed b491a00.
- u4-L2: clean. No change.
- u4-L3: Q3 board overstated both Ixy terms; now the main term and the D change. Fixed 095aa5f. Voice line left (cosmetic).
- u5-L1: Fig 5.2.1 copy peak label +5.02 → +5.36. Fixed d4c69ae.
- u5-L2, u5-L3, u5-L5: clean (u5-L3 already shows 0.8919q₁ and 124,595q₁). No change.
- u5-L4: notes card "below S/h" → "below S/h until the tip" (cosmetic). Fixed 2d5c588.
- u6-L1: sources credited Bruhn for plate bending; next card title cut at the colon. Fixed b9e04ca.
- u6-L2, u6-L4: clean. No change.
- u6-L3: part 2 examples re-titled 3 and 4 to match "four worked examples"; Timoshenko & Gere added to sources. Fixed 8556534.
- u6-L5: last lesson's next card and outro pointed to "Tension field webs"; now "Revise from the start" (outro revoiced);
  Bruhn source title whole. Fixed 6260bd5.
