# Fact review: Avionics and Aircraft Systems lessons (26), ufe-subject-pipeline step 3a

One thread, Opus high. You did not write these lessons: review them as a stranger would.

Inputs (repo SwathishThiyagu/ufe-books, clone with push access):
- the 26 lessons, each on its orphan branch `lesson/<id>` (folder `<id>/` with html, mp3, words.json, final .js, .pron.json, sheet png):
  ae-avionics-u1-L1 ae-avionics-u1-L2 ae-avionics-u1-L3 ae-avionics-u1-L4 ae-avionics-u2-L1 ae-avionics-u2-L2 ae-avionics-u2-L3 ae-avionics-u2-L4 ae-avionics-u2-L5 ae-avionics-u3-L1 ae-avionics-u3-L2 ae-avionics-u3-L3 ae-avionics-u3-L4 ae-avionics-u3-L5 ae-avionics-u4-L1 ae-avionics-u4-L2 ae-avionics-u4-L3 ae-avionics-u4-L4 ae-avionics-u4-L5 ae-avionics-u5-L1 ae-avionics-u5-L2 ae-avionics-u5-L3 ae-avionics-u5-L4 ae-avionics-u5-L5 ae-avionics-u6-L1 ae-avionics-u6-L2
- the library books `books/aero/ae-avionics/ae-avionics-u1..u6.html` on main (the lessons may say only what these say)
- the engine `pipeline/lessons/engine/` (v4.6), `pipeline/SLOP.md` (the audit rules, section C is yours)

For every lesson, read the final .js and look at its sheet once:
1. Recompute in python every worked example (every calc stage), every model answer, both exam traps (the "Don't write"
   must be false under every common convention, and the stated wrong result must be what the mistake really gives),
   every number drawn in a picture, the recap numbers. Units, signs and conventions must be the same on every board,
   picture and answer. Check AC against DC bus voltages, knots against m/s and NM against km. Aircraft types the syllabus names (A320, B787) may stay; no airline names, no incident stories.
2. Every exam question (pq) shows all the givens its answer uses; the answer uses only those and what the lesson showed.
3. Every claim is in the book or follows from it; no overstated facts (keep the book's conditions and assumptions).
4. Pictures agree with the narration and their own numbers; every curve is drawn from computed points. No college names,
   city names, publisher names, unit, chapter or lesson numbers on screen or in the voice.
Known already from the writers and correction threads (verify each; fix the book where it is wrong; the lessons already show
the right value unless noted; values marked "verify" were taken from memory: check them against a standard source and fix
or soften the book if they are off):
- u1: Figs 1.6.1 and 1.8.1 subscripts below line; Fig 1.6.1 'inner loop: roll' label under feedback line.
- u2: 2.4 and 2.5 leads 'Only a few universities'; 2.5 and 2.10 name airliner family and engine (brand); 2.7 names Chennai (city); 2.9 detector makers Fenwal, Kidde, Lindberg, Systron-Donner (also glossary); 2.8 '35,000 ft' vs '35 000 ft'; 2.11 sqrt(4221.8) vs 4222.0.
- u3: TRU input 'about 6090 W' text vs '6087 W' figure; 3.2 and 3.3 leads 'Some syllabi cover this chapter only briefly'; 3.3 names B787 and its 2013 grounding; thermal figure '+10 K' label overlaps case-limit line. 3.10 analyze answer cites 20 A breaker 1.9 s at 60 A but figure labels only 40/80 A; WE 2 % feeder limit vs text 'a few percent'; 3.12 Check yourself B787 TRU answer '270 V DC' -> 28 V DC (ATRU +-270); glossary current limiter 'slow-blow' vs 3.10 'heavy-current fast-acting'.
- u5: 5.1 WE2 1764x1000/1852 = 952.5 printed 953; 5.7 'Only a few universities teach this topic'.
- u6: 6.1 WE 10,058/0.0524 = 191,946 not 191,926; 6.1 check 9,144/0.0524 = 174,504 not 174,478; 6.4 check 5,556 x 0.0524 = 291.1 -> 306.1 m, about 1,004 ft (book 1,005).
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
Log the findings in `pipeline/SLOP.md` under "Avionics and Aircraft Systems fact review (Nov 2026)", in the style of the rows there, and write
this file's findings section (append "## Findings" below) with per lesson: findings, fixed / not fixed, commits.
No thumbnails of any kind.

Hand back in under 20 lines by messaging the thread that asked (thread id
cmsg_01VwvcZRx1mMD7zJQeF8gbhCSEDpjn61f27m6aCSWHGR7t): per lesson, the findings and fixed / not fixed, the new commits,
every book fix. Do not write to /mnt/project-files or the person's computer, and do not message the person.
