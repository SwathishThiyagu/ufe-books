# Fact review: Mass Transfer Operations lessons (22), ufe-subject-pipeline step 3a

One thread, Opus high. You did not write these lessons: review them as a stranger would.

Inputs (repo SwathishThiyagu/ufe-books, clone with push access):
- the 22 lessons, each on its orphan branch `lesson/<id>` (folder `<id>/` with html, mp3, words.json, final .js, .pron.json, sheet png):
  ch-mass-u1-L1 ch-mass-u1-L2 ch-mass-u1-L3 ch-mass-u2-L1 ch-mass-u2-L2 ch-mass-u2-L3 ch-mass-u3-L1 ch-mass-u3-L2 ch-mass-u3-L3 ch-mass-u3-L4 ch-mass-u4-L1 ch-mass-u4-L2 ch-mass-u4-L3 ch-mass-u5-L1 ch-mass-u5-L2 ch-mass-u5-L3 ch-mass-u6-L1 ch-mass-u6-L2 ch-mass-u6-L3 ch-mass-u7-L1 ch-mass-u7-L2 ch-mass-u7-L3
- the library books `books/chem/ch-mass/ch-mass-u1..u7.html` on main (the lessons may say only what these say)
- the engine `pipeline/lessons/engine/` (v4.6), `pipeline/SLOP.md` (the audit rules, section C is yours)

For every lesson, read the final .js and look at its sheet once:
1. Recompute in python every worked example (every calc stage), every model answer, both exam traps (the "Don't write"
   must be false under every common convention, and the stated wrong result must be what the mistake really gives),
   every number drawn in a picture, the recap numbers. Units, signs and conventions must be the same on every board,
   picture and answer. Check mole fraction against mole ratio, gas against liquid phase concentrations, and log means.
2. Every exam question (pq) shows all the givens its answer uses; the answer uses only those and what the lesson showed.
3. Every claim is in the book or follows from it; no overstated facts (keep the book's conditions and assumptions).
4. Pictures agree with the narration and their own numbers; every curve is drawn from computed points. No college names,
   city names, publisher names, unit, chapter or lesson numbers on screen or in the voice.
Known already from the writers and correction threads (verify each; fix the book where it is wrong; the lessons already show
the right value unless noted; values marked "verify" were taken from memory: check them against a standard source and fix
or soften the book if they are off):
- u1: verify naphthalene vapour pressure 11 Pa, D 6.1e-6 m2/s at 298 K, ethanol-water D 1.24e-9 m2/s. Fig 1.3.1 '0.10' label box sits on profile line. ex 1.9 step 6 ln(0.3927) = -0.9347 not -0.9340.
- u2: verify water vapour pressure 3.54 kPa at 300 K, naphthalene-air D, CO2 Henry 1650 atm, CO2-MEA rate constant. 2.4 Apply answer D/(pi t) units m2/s -> m2/s2 (check); ex2 check '1.56' -> 1.5^6; Kremser quiz '24' -> 2^4; Fig 2.9.1 caption 'used up within a tenth of the film' at Ha 14.1 wrong.
- u3: WE 3.4 "five times richer in SO2" but solute is acetone; Fig 3.7.1 axes acetone but WE scrubs SO2 and 3.8 reuses as acetone; trap "0.0113 gives NOG 4.20" (4.21; use 0.01133).
- u4: Fig 4.2.1 K_B subscript collides; Fig 4.3.1 dashed line at x 0.22 not 0.20; Fig 4.6.1 cramped labels.
- u5: WE1 and Fig 5.1.1 box 'E = 0.669 x 220 = 147.3' (0.6697).
- u6: Fig 6.2.1/WE2 Freundlich 46.3 from KF 22.66 but printed 22.7 gives 46.5; nucleation WE and Fig 6.6.1 dG*/kT 79.9 -> 79.8 at T=298.15.
- u7: verify h=0.0204 G^0.8 range, N_t 1.5-2.5, toluene-air psychrometric ratio 1.8. dew point at 1.48 kPa 12.8-12.9 C not 12.7; Fig 7.3.1 slope '-c/lambda' -> -c_s/lambda; ex 7.5 middle driving force 33.5 not 33.6; Fig 7.5.1 top gap 47.4 -> 48.2, E 0.0135 -> 0.0109 kg/s (check against text); Fig 7.6.1 X*=0.10 on wetting curve, text says drying; 7.7 two 'Worked example 2'; Fig 7.8.1 ln 8.3 -> ln 8.5; 7.9 step 3 2878 -> 2879 kJ/h.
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
Log the findings in `pipeline/SLOP.md` under "Mass Transfer Operations fact review (Nov 2026)", in the style of the rows there, and write
this file's findings section (append "## Findings" below) with per lesson: findings, fixed / not fixed, commits.
No thumbnails of any kind.

Hand back in under 20 lines by messaging the thread that asked (thread id
cmsg_01VwvcZRx1mMD7zJQeF8gbhCSEDpjn61f27m6aCSWHGR7t): per lesson, the findings and fixed / not fixed, the new commits,
every book fix. Do not write to /mnt/project-files or the person's computer, and do not message the person.

## Findings

Reviewed 21 Nov 2026. Book fixes: ea2038b on main (all seven books, check_book.py --render OK). Lesson rebuilds with
--revoice; each --check OK, cuecheck 0 late cues, sheet clean, play-through OK. Details in pipeline/SLOP.md.

- u1-L1: sources note had no titles. Fixed b644425. Book u1: ln 0.3927 = −0.9347; Bosanquet "few universities" reworded.
- u1-L2: sources note. Fixed 78c123c ("kilopascals" added to .pron.json).
- u1-L3: sources note. Fixed 6af13fe. Trap "10 % low" is local (book example 6 %): not changed.
- u2-L1: clean (figure fills 41 % of the stage: left). Book u2: D/(πt) in m²/s².
- u2-L2: clean.
- u2-L3: clean. Book Fig 2.9.1 caption fixed.
- u3-L1: sources note. Fixed 1e072ae. Book u3 "few universities" lead reworded.
- u3-L2: sources note. Fixed e8eff4c. Book "richer in acetone".
- u3-L3: SO₂ on screen vs acetone in the figure; sources note. Fixed 8660813. Book ex 3.7 now acetone; trap 0.01133. Fig 3.7.1 panel crowding: not fixed.
- u3-L4: sources note. Fixed 8799b5b. Per-part example numbering: not changed.
- u4-L1: Q2 heard as 150 kPa; Rayleigh dashed line at 0.22. Fixed ef6d975. Book Fig 4.2.1, 4.3.1 fixed.
- u4-L2: Ponchon-Savarit panel crowding. Fixed 4aa1fb4. Book Fig 4.6.1 fixed.
- u4-L3: clean.
- u5-L1: E/M 0.669 → 0.6697. Fixed 5544543. Book Fig 5.1.1 and text fixed; two "few universities" lines reworded.
- u5-L2: clean. u5-L3: clean.
- u6-L1: Freundlich label rounding: not changed (book now shows 46.3 from the fitted log line).
- u6-L2: ΔG*/kT 79.9 → 79.8. Fixed 07b42bc. Book Fig 6.6.1 and text fixed.
- u6-L3: clean.
- u7-L1: dew point 12.7 → 12.8 °C (voice and screen). Fixed 58454cd. Book fixed; Fig 7.3.1 slope −c_s/λ.
- u7-L2: clean. Book ex 7.5 / Fig 7.5.1 33.5, 48.2, E 0.0109; Fig 7.6.1 X* on the drying curve (the lesson already had it).
- u7-L3: clean. Book 7.7 third example numbered 3; Fig 7.8.1 ln 8.3 and 7.9 2878 verified, kept.
