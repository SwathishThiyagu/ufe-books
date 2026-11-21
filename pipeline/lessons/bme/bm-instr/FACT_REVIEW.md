# Fact review: Biomedical Instrumentation lessons (22), ufe-subject-pipeline step 3a

One thread, Opus high. You did not write these lessons: review them as a stranger would.

Inputs (repo SwathishThiyagu/ufe-books, clone with push access):
- the 22 lessons, each on its orphan branch `lesson/<id>` (folder `<id>/` with html, mp3, words.json, final .js, .pron.json, sheet png):
  bm-instr-u1-L1 bm-instr-u1-L2 bm-instr-u1-L3 bm-instr-u1-L4 bm-instr-u2-L1 bm-instr-u2-L2 bm-instr-u2-L3 bm-instr-u2-L4 bm-instr-u3-L1 bm-instr-u3-L2 bm-instr-u3-L3 bm-instr-u3-L4 bm-instr-u4-L1 bm-instr-u4-L2 bm-instr-u4-L3 bm-instr-u5-L1 bm-instr-u5-L2 bm-instr-u5-L3 bm-instr-u6-L1 bm-instr-u6-L2 bm-instr-u6-L3 bm-instr-u6-L4
- the library books `books/bme/bm-instr/bm-instr-u1..u6.html` on main (the lessons may say only what these say)
- the engine `pipeline/lessons/engine/` (v4.6), `pipeline/SLOP.md` (the audit rules, section C is yours)

For every lesson, read the final .js and look at its sheet once:
1. Recompute in python every worked example (every calc stage), every model answer, both exam traps (the "Don't write"
   must be false under every common convention, and the stated wrong result must be what the mistake really gives),
   every number drawn in a picture, the recap numbers. Units, signs and conventions must be the same on every board,
   picture and answer. Check mV against µV signal sizes, mmHg against kPa, and every safety limit (leakage µA, earth Ω) against the book's standard.
2. Every exam question (pq) shows all the givens its answer uses; the answer uses only those and what the lesson showed.
3. Every claim is in the book or follows from it; no overstated facts (keep the book's conditions and assumptions).
4. Pictures agree with the narration and their own numbers; every curve is drawn from computed points. No college names,
   city names, publisher names, unit, chapter or lesson numbers on screen or in the voice.
Known already from the writers and correction threads (verify each; fix the book where it is wrong; the lessons already show
the right value unless noted; values marked "verify" were taken from memory: check them against a standard source and fix
or soften the book if they are off):
- u1: 1.9 'You need' cites Chapter 6/4/2 not topic names; 1.6 'You need' repeats 'resting and action potentials'.
- u2: verify impedance pneumography ~1 ohm/L, oscillometric ratios 0.5/0.8, K1 1.08. 'You need' lines of 2.5 and 2.8 and 2.3 text cite chapters by number.
- u3: I-125 efficiencies, Coulter zone volume, 2-20 and 36 fL thresholds (labelled illustrative).
- u4: verify GOx Km 20-40 mmol/L, Si3N4 slope 45-56 mV/pH, troponin numbers. 4.3 WE2 10^0.676 = 4.74 not 4.75; 4.7 two sections titled 'Worked example 2'.
- u5: verify 80 nF lithotripter capacitor, mercury-zinc cell life, 33-44 mg/L humidity target. 5.4 mixes 'inhalers'/'inhalators'; 5.8 cross-reference starts lower case.
- u6: verify TDH-39 RETSPL 7 dB, 20 cm cone rule, CDSCO class B pulse oximeter, 2010 Supreme Court polygraph ruling. 6.1 text axis 0-100 dB HL but figure -10 to 120; 6.6 WE1 tongue depressor 'invasive through a body orifice' vs Check yourself 'non-invasive'; 6.7 WE1 and trap say voltage trace must be inverted to read resistance (V=IR at constant I: no).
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
Log the findings in `pipeline/SLOP.md` under "Biomedical Instrumentation fact review (Nov 2026)", in the style of the rows there, and write
this file's findings section (append "## Findings" below) with per lesson: findings, fixed / not fixed, commits.
No thumbnails of any kind.

Hand back in under 20 lines by messaging the thread that asked (thread id
cmsg_01VwvcZRx1mMD7zJQeF8gbhCSEDpjn61f27m6aCSWHGR7t): per lesson, the findings and fixed / not fixed, the new commits,
every book fix. Do not write to /mnt/project-files or the person's computer, and do not message the person.
