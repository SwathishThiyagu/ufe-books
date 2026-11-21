# Fact review: Surveying and Geomatics lessons (22), ufe-subject-pipeline step 3a

One thread, Opus high. You did not write these lessons: review them as a stranger would.

Inputs (repo SwathishThiyagu/ufe-books, clone with push access):
- the 22 lessons, each on its orphan branch `lesson/<id>` (folder `<id>/` with html, mp3, words.json, final .js, .pron.json, sheet png):
  ce-survey-u1-L1 ce-survey-u1-L2 ce-survey-u1-L3 ce-survey-u2-L1 ce-survey-u2-L2 ce-survey-u2-L3 ce-survey-u3-L1 ce-survey-u3-L2 ce-survey-u3-L3 ce-survey-u4-L1 ce-survey-u4-L2 ce-survey-u4-L3 ce-survey-u4-L4 ce-survey-u5-L1 ce-survey-u5-L2 ce-survey-u5-L3 ce-survey-u6-L1 ce-survey-u6-L2 ce-survey-u6-L3 ce-survey-u7-L1 ce-survey-u7-L2 ce-survey-u7-L3
- the library books `books/civil/ce-survey/ce-survey-u1..u7.html` on main (the lessons may say only what these say)
- the engine `pipeline/lessons/engine/` (v4.6), `pipeline/SLOP.md` (the audit rules, section C is yours)

For every lesson, read the final .js and look at its sheet once:
1. Recompute in python every worked example (every calc stage), every model answer, both exam traps (the "Don't write"
   must be false under every common convention, and the stated wrong result must be what the mistake really gives),
   every number drawn in a picture, the recap numbers. Units, signs and conventions must be the same on every board,
   picture and answer. Check whole-circle bearings against reduced bearings, slope against horizontal distances, and the sign of every correction.
2. Every exam question (pq) shows all the givens its answer uses; the answer uses only those and what the lesson showed.
3. Every claim is in the book or follows from it; no overstated facts (keep the book's conditions and assumptions).
4. Pictures agree with the narration and their own numbers; every curve is drawn from computed points. No college names,
   city names, publisher names, unit, chapter or lesson numbers on screen or in the voice.
Known already from the writers and correction threads (verify each; fix the book where it is wrong; the lessons already show
the right value unless noted; values marked "verify" were taken from memory: check them against a standard source and fix
or soften the book if they are off):
- u2: 2.5 'Relative precision = 766/0.259 = 2953' -> 766/0.2594.
- u3: 3.5 Analyze question 'In the last question' not standalone; Fig 3.5.1 B label touches legend.
- u4: 4.1 'built round four lines' then names five -> five; Fig 4.4.1 's = 1.250 m' label on panel border.
- u5: ex4 pseudorange 24,265,111.6 vs printed 24,265,111; Q2 sigma_range underscore; Fig 5.7.1 label crossing/outside viewBox, S not to scale; Fig 5.6.1 beta label crosses BP.
- u6: windows table counts 3-5 um as window but text puts CO2 at 4.3 um; 6.5 'Only a few universities teach MTF and SNR'; mixed '1:20 000'/'1:50,000' grouping.
- u7: 7.1 History names a university (Harvard); WE2 '4 000 000 / 16 016 = 250' (249.75); 7.5 zone n '180 + 6(n-1) to 180 + 6n' -> -180; 7.6 'sitting question' -> 'siting', 'Only a few universities teach this depth'.
- All units: the generator cut the figs-note source titles mid-phrase and many figure halves through their drawings; the
  writers rewrote and re-cut them. Confirm each lesson's sources are whole and each bookfig scene shows a whole figure.
Every "few universities" sentence and every city name in the books is something students see: reword each and check no
lesson narrates or draws one.
Lessons, must check: many lessons dropped some of the book's worked examples to fit the 880-word budget: check each
ribbon's "N worked examples" matches the calc scenes (no digits on screen), and that no recap or answer relies on a dropped
example. Check every lesson's next card names the next lesson's first chapter (the last lesson: "That's a wrap · Course complete", keep it).

Fix every must-fix item in the lesson .js, rebuild with `lesson_build.py --revoice` (only changed lines are voiced; set
up Kokoro and the fonts as the ufe-unit-lessons skill says; create out/ before building; set your own TMPDIR), rerun
--check, `cuecheck.py` and `lesson_sheet.py --frames --play`, and push a new commit to the same `lesson/<id>` branch (keep
the folder layout and names). Where the book is wrong too, fix the book on main as a new commit (never delete or rewrite a
chapter) and rerun `python3 pack/check_book.py <book> packets/<unit>.json --render` (needs Python playwright 1.63.0).
Log the findings in `pipeline/SLOP.md` under "Surveying and Geomatics fact review (Nov 2026)", in the style of the rows there, and write
this file's findings section (append "## Findings" below) with per lesson: findings, fixed / not fixed, commits.
No thumbnails of any kind.

Hand back in under 20 lines by messaging the thread that asked (thread id
cmsg_01VwvcZRx1mMD7zJQeF8gbhCSEDpjn61f27m6aCSWHGR7t): per lesson, the findings and fixed / not fixed, the new commits,
every book fix. Do not write to /mnt/project-files or the person's computer, and do not message the person.

## Findings

Reviewed 21 Nov 2026 against the books on main and engine v4.6; every number recomputed in python. Book fixes: 6b6b4bb
on main (u1 … u7, check_book.py --render OK on all seven). Lesson fixes are new commits on each `lesson/<id>` branch;
each rebuilt lesson passed --check, cuecheck (0 late cues) and lesson_sheet --frames --play (0 page errors, 0 cue
failures, 0 text outside the safe area, play-through OK).

- u1-L1, u1-L2, u1-L3: clean. Book: u1 1.4 "origin at Kalianpur" → "origin in central India" (fixed, 6b6b4bb).
- u2-L1, u2-L2: clean.
- u2-L3: clean (the lesson already shows 766/0.2594). Book 2.5 "766/0.259 = 2953" → 766/0.2594 (fixed, 6b6b4bb).
- u3-L1, u3-L2: clean.
- u3-L3: clean. Book 3.5 Analyze question made standalone; Fig 3.5.1 B label moved above the staff, clear of the
  legend; 3.5 "Only a few syllabi …" and 3.7 "Only a few universities …" reworded (fixed, 6b6b4bb).
- u4-L1: clean. Book 4.1 "built round four lines" → five (fixed, 6b6b4bb).
- u4-L2: Q3 answer said a few seconds of angle error change DP a lot; 10″ moves it about 0.03 %, the real point is
  about 12 times the sensitivity of the 64° case (fixed, voice and screen, 0543131). Book 4.3 Analyze answer the same
  (fixed); 4.3 and 4.7 "Few syllabi …" lines reworded; Fig 4.4.1 "s = 1.250 m" moved inside the panel (fixed,
  6b6b4bb). Cosmetic, not fixed: five-figure tangents give D 165.47 against 165.44 (the givens state the tangents).
- u4-L3: clean (cosmetic, not fixed: triangle coordinates about 1 cm from full precision).
- u4-L4: clean.
- u5-L1: worked example 4 pseudorange shown as 24,265,111 m; unrounded sum 24,265,111.6 (r 23,965,319.1 + 299,792.5)
  (fixed, screen only, 1351c9d); sources note cut to first authors (fixed, full authors and titles, 1351c9d). Book 5.2
  example and the question-bank answer and check (fixed, 6b6b4bb).
- u5-L2: sources note cut and credited setting out, not taught there (fixed, fe92c83). Book: σ_range / σ_position
  written with underscores → subscripts (fixed, 6b6b4bb).
- u5-L3: ribbon and voice said five worked examples, the lesson works four (fixed, 7f254dc); next card named the second
  remote-sensing lesson instead of "Electromagnetic radiation and the spectrum" (fixed, voice and card, 7f254dc). Book:
  Fig 5.6.1 β label moved off BP; Fig 5.7.1 labels kept inside the viewBox and S drawn at 16 m = 4 × W1W2 (fixed,
  6b6b4bb).
- u6-L1: clean (the fire peak "3–5 µm window" stands once the book marks the CO₂ dent). Book: both windows tables and
  the 3–5 µm line now note CO₂ near 4.3 µm (fixed, 6b6b4bb).
- u6-L2: sources note cut and credited image interpretation, not taught there (fixed, b64dd28). Book 6.5 "Only a few
  universities teach MTF and SNR" reworded (fixed, 6b6b4bb).
- u6-L3: sources note cut (fixed, 8e9ff38). Book 6.6 "1:20 000" → "1:20,000" to match 1:50,000 (fixed, 6b6b4bb).
- u7-L1: sources note cut (fixed, b7aa69e). Book 7.1 Harvard → "university graphics laboratories" (fixed, 6b6b4bb).
- u7-L2: clean (cosmetic, not fixed: figure copies group 4 800 / 1:50 000 with spaces, calc pages with commas). Book
  WE2 "4 000 000 ÷ 16 016 = 250" → 249.75, about 250 (fixed, 6b6b4bb).
- u7-L3: worked example named a city, "a point near Chennai" → "a point in south India" (fixed, screen only, 20d5237);
  sources note cut (fixed, 20d5237). Book 7.5 zone formula −180° + 6(n − 1), Chennai removed twice; 7.6 "sitting" →
  "siting", "Only a few universities teach this depth" reworded (fixed, 6b6b4bb).

Ribbon counts equal the calc scenes in every lesson but u5-L3 (fixed); every next card names the next lesson's first
chapter but u5-L3 (fixed); u7-L3 keeps "That's a wrap · Course complete". Bookfig scenes show whole figures. Log:
pipeline/SLOP.md, "Surveying and Geomatics fact review (Nov 2026)".
