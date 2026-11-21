# Fact review: Chemical Engineering Thermodynamics lessons (26), ufe-subject-pipeline step 3a

One thread, Opus high. You did not write these lessons: review them as a stranger would.

Inputs (repo SwathishThiyagu/ufe-books, clone with push access):
- the 26 lessons, each on its orphan branch `lesson/<id>` (folder `<id>/` with html, mp3, words.json, final .js, .pron.json, sheet png):
  ch-thermo-u1-L1 ch-thermo-u1-L2 ch-thermo-u1-L3 ch-thermo-u1-L4 ch-thermo-u2-L1 ch-thermo-u2-L2 ch-thermo-u3-L1 ch-thermo-u3-L2 ch-thermo-u3-L3 ch-thermo-u3-L4 ch-thermo-u3-L5 ch-thermo-u4-L1 ch-thermo-u4-L2 ch-thermo-u4-L3 ch-thermo-u4-L4 ch-thermo-u5-L1 ch-thermo-u5-L2 ch-thermo-u5-L3 ch-thermo-u5-L4 ch-thermo-u6-L1 ch-thermo-u6-L2 ch-thermo-u6-L3 ch-thermo-u7-L1 ch-thermo-u7-L2 ch-thermo-u7-L3 ch-thermo-u7-L4
- the library books `books/chem/ch-thermo/ch-thermo-u1..u7.html` on main (the lessons may say only what these say)
- the engine `pipeline/lessons/engine/` (v4.6), `pipeline/SLOP.md` (the audit rules, section C is yours)

For every lesson, read the final .js and look at its sheet once:
1. Recompute in python every worked example (every calc stage), every model answer, both exam traps (the "Don't write"
   must be false under every common convention, and the stated wrong result must be what the mistake really gives),
   every number drawn in a picture, the recap numbers. Units, signs and conventions must be the same on every board,
   picture and answer. Check the work sign convention, J against kJ, per mole against per kg, and every steam and property value against IAPWS-IF97 or the book's tables.
2. Every exam question (pq) shows all the givens its answer uses; the answer uses only those and what the lesson showed.
3. Every claim is in the book or follows from it; no overstated facts (keep the book's conditions and assumptions).
4. Pictures agree with the narration and their own numbers; every curve is drawn from computed points. No college names,
   city names, publisher names, unit, chapter or lesson numbers on screen or in the voice.
Known already from the writers and correction threads (verify each; fix the book where it is wrong; the lessons already show
the right value unless noted; values marked "verify" were taken from memory: check them against a standard source and fix
or soften the book if they are off):
- u1: verify steam-table values in bank Q6. 1.3 question 'gas compressed slowly, T constant' needs 'ideal gas' for dU=0.
- u2: verify critical constants methane, n-butane; water beta and kappa; h_fg; CO2 vapour pressure at 280 K. 2.4 WE2 second PR iterate 0.8618 not 0.8619.
- u3: verify CO residual entropy ~4.6 J/mol K; Pauling ice value. 3.5 ex2 'a 30 K gap' (counterflow 30 and 50 K); 3.9 0.05 x 143.7 = 7.18 (7.19).
- u4: verify NH3 and H2 fuel-cell formation values, helium inversion ~40 K. Fig 4.1.1 dA bar covers its label; 4.5 hg 2778.1 in 10 bar table vs 2777.1 in example 2.
- u5: n-butane critical constants; ethanol-water azeotrope.
- u6: CO2/O2 Henry constants; methane, propane critical constants; Antoine constants.
- u7: NH3 formation data and Cp constants; WGS K~1 at 1100 K; CaCO3 data.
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
Log the findings in `pipeline/SLOP.md` under "Chemical Engineering Thermodynamics fact review (Nov 2026)", in the style of the rows there, and write
this file's findings section (append "## Findings" below) with per lesson: findings, fixed / not fixed, commits.
No thumbnails of any kind.

Hand back in under 20 lines by messaging the thread that asked (thread id
cmsg_01VwvcZRx1mMD7zJQeF8gbhCSEDpjn61f27m6aCSWHGR7t): per lesson, the findings and fixed / not fixed, the new commits,
every book fix. Do not write to /mnt/project-files or the person's computer, and do not message the person.
