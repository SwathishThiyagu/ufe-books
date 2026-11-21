# Lesson slop found in the AI lessons (17 Nov 2026), to fix later with rules and fix threads

## Proposed rules (synthesis of the 17 and 18 Nov audits)

Status: Swathish approved this list on 17 Nov with changes: fix the 17 Nov must-fix facts first (done, see the fix log in
the thread); make recap built-in icons, mixed number grouping and filler "imagine" warnings, and keep hard failures for
book wording, unit numbers, Bloom words, carets/underscores and site/finder lines; D approved (no unit or lesson number in
the kicker, no Bloom word on the question card); add a fact-review step to the subject pipeline. The 18 Nov findings are
counted below but their fixes are not approved yet.

Scope: 16 CSE subjects, 337 lessons. 17 Nov: OOP 23, Digital Logic 22, Computer Fundamentals 16, Quantum 20, Parallel and
Distributed 21, Mobile 17, AR/VR 21, NLP 27, Linux 16, Blockchain 20, Computer Graphics 23 (226). 18 Nov: Theory of
Computation 21, Machine Learning 19, Software Engineering 23, Web Technologies 23, and a second full pass of Data Structures 25
(111; DS counts merge its 17 and 18 Nov rows). AI (22, first audit) is still given in brackets only. Counts are the lessons
named in each subject's rows below (recounted from the sections, not re-audited); "17 Nov n, 18 Nov m" splits each total.
Must-fix wrong facts: 31 (17 Nov 21, fixed; 18 Nov 10: Web 4, TOC 3, DS 1, ML 1, SE 1, not yet approved), at least one in
every subject. Code refs are to pipeline/lessons/engine/ as it is in this repo (book2lesson.py, lesson_build.py,
lesson_template.html) and pipeline/lessons/sample/WRITE.md.

Note on WRITE.md: it already says "your free notes", never "unit book" (WRITE.md:12), and US spellings in say (:39). Both
were broken anyway, so every text rule below is a checker rule; WRITE.md gets a line only so writers know why a build fails.

How the checker text rules should run: on every `say`, and on the rendered SVG text of each scene's last frame (the
checker already renders every scene), not only on SC strings. NLP found on-screen text drawn by a lesson's own art code
("the book's order", u7-L3) that an SC-only scan misses. Exempt code scenes (codeBoard, cfCode, code spans) from the maths
and filler rules, and give each lesson an allow list (META.allow) for content words: "booking site", "Site 1", "ticket
site", "the developer's site", "book a ticket", "unlock" in Bitcoin scripts and spinlocks, "book → back" in NLP edit
distance, "university" as a stemming example.

### A. Text the checker can fail automatically

pattern | subjects | lessons hit | rule that prevents it | where
--- | --- | --- | --- | ---
"Sources the book draws on: …" on the notes page | 16 of 16 | 317 of 337 (17 Nov 206 of 226; 18 Nov all 111) | generator writes "Sources your free notes draw on: …" (book2lesson.py:389); checker fails on `\b(your\|the\|unit) book('s)?\b` | generator + checker
"book" wording elsewhere: agenda star "Chapters x to y of your book" or "of your notes" without "free"; spoken "the book's figure / example / model" | 14 (all but Mobile, Graphics) | 107 (17 Nov 55: Linux 10, CFP 10, Digital 8, PDC 6, OOP 6, AR/VR 4, Blockchain 4, NLP 4, Quantum 3; 18 Nov 52: SE 17, Web 13, DS 12, TOC 9, ML 1) [AI 6] | generator writes "of your free notes" (book2lesson.py:324); checker fails on the book regex above and on "your notes" not preceded by "free" | generator + checker
Spoken Bloom levels in exam practice: "An understand question", "at the apply level", and the second form "Question two, apply." | 15 (all but ML) | 110 lessons, 330 lines (17 Nov 83 / 249: AR/VR 15, Mobile 12, Graphics 11, CFP 8, Quantum 7, Linux 6, PDC 6, Blockchain 6, OOP 6, Digital 3, NLP 3; 18 Nov 27 / 81: SE 10, Web 9, DS 6, TOC 2) [AI 4] | checker fails a pq/pa `say` matching `\ban? (remember\|understand\|apply\|analy[sz]e\|evaluate\|create) question\b`, `\bat the \w+ level\b` or `\bquestion (one\|two\|three)[,.]? (an? \|at the )?(remember\|understand\|apply\|analy[sz]e)\b`; WRITE.md: say only "Question one / two / three" | checker
Unit numbers in the outro: "Next time, Unit two: …" and the "NEXT UNIT / Unit N" card | 16 of 16 | 80 (5 in each subject; Linux 4, NLP 6) | generator puts the next unit's topic on the card and in the line, never "Unit N" (book2lesson.py:501 and the say template at :392/:505); checker fails on `\bunit (one\|two\|…\|ten\|\d+)\b` in say and on screen | generator + checker
Other unit references: "(Unit 4)" cross-references in figures and answers, "this unit", "All six units" or "COURSE COMPLETE · Units 1 to 6" on the last card; section numbers "(3.6)" on screen | 14 (not Linux, Graphics) | 24 (17 Nov 17: OOP 4, Digital 3, Quantum 2, PDC 2, NLP 2, CFP 1, Mobile 1, AR/VR 1, Blockchain 1; 18 Nov 7: DS 2, TOC 2, ML 1, SE 1, Web 1) [AI] | same checker regex plus `\bthis unit\b`, `\bnext unit\b`, `\ball \w+ units\b`, `\bunits \d+ to \d+\b`; warn on a bare `\(\d\.\d{1,2}\)` outside maths; WRITE.md: name the topic ("in the lesson on phase estimation") | checker
Site or finder line: "Find this unit in your own syllabus on the University free n easy site" (no such site yet) | 4 (DS, Web, TOC; AI) | 3 (DS u6-L5, Web u6-L4, TOC u6-L4) [AI 2] | generator writes no site line in the last outro; checker fails on `\b(find (this\|your)\b.*syllabus\|on (the\|our) (university free n easy )?site)\b` until META.site is set | generator + checker
ASCII maths on screen: caret (`2^(e − 127)`, `e^(iθ)`) and underscore subscripts (`ρ_A`, `t_cq`, `S_W`, `q_accept`) | 11 (Quantum, Digital, Graphics, CFP, Mobile, AR/VR, NLP, ML, TOC, SE, DS) | 48 (17 Nov 31: caret 19 in 7 subjects, underscore 17 in Quantum and Digital; 18 Nov 17: ML 9, TOC 6, SE 1, DS 1) [AI 2] | checker fails on-screen text matching `[\w)]\^[\w(−-]` or `[A-Za-zα-ω]_[A-Za-z0-9{]` outside code (keeps OOP's XOR `^` and C names); WRITE.md: Unicode ² ⁻¹ ₐ or a sup/sub tspan | checker (an engine sup/sub helper would make the fix easy)
Filler: "Imagine …", "amazing", "Let's take control", "a whole journey" | 7 (CFP, AR/VR, PDC, Blockchain, OOP, Digital, SE) | 7 (18 Nov: SE 1) | checker word list on say and screen text: delve, journey, unlock, crucial, essentially, amazing, dive into, let's take control fail; "imagine" warns (approved change); allow list for real terms | checker
Repeats across one subject's lessons: the same hook story, joke, trap or exam question twice (near word for word, so the exact-sentence scan missed them) | 8 (Mobile, PDC, Blockchain, Graphics, ML, SE, Web, DS) | 35 (17 Nov 15: Blockchain 5, Mobile 4, Graphics 4, PDC 2; 18 Nov 20: ML 9 (three spam hooks, four shop hooks, one joke twice), SE 5, Web 4, DS 2) | new subject-level check, `lesson_build.py --check-set <html folder>`: fail when two hooks share 60% or more of their content words, two trap2 scenes share a Write line, two pq lines match, or a joke repeats | checker
Two number conventions in one lesson (1 KB = 1024 and 1 MB = 10⁶; 10,00,00,000 sat and 100,000,000 sat; dpi called pixels per inch) | 3 (Mobile, Blockchain, Graphics) | 3 (none on 18 Nov) | checker warns (approved change) on a lesson that shows both Indian (`\d{1,2},\d{2},\d{3}`) and Western grouping; WRITE.md: state the KB/MB convention once on screen | checker
META.subject is "biotech" on CSE lessons | 7 flagged (Mobile, AR/VR, DS, Web, ML, TOC, SE) | 149 flagged (17 Nov 38, 18 Nov 111); every lesson built without --subject has it | generator: --subject required, no default (book2lesson.py:485); checker fails when META.subject doesn't match the lesson's department | generator + checker
Next-lesson card cut at the first comma ("Multimedia hardware and software · Image"), so the card no longer matches what the outro promises | 6 (Mobile, Graphics, Digital, SE, Web, DS) | 12 (17 Nov 5: Graphics 2, Digital 2, Mobile 1; 18 Nov 7: SE 4, Web 2, DS 1) | generator splits titles on ":" only, not "[:;,]" (book2lesson.py:498, also :276), and lists every chapter of the next lesson; checker fails when the card's title is not a whole chapter title from the book | generator + checker

### B. Pictures and layout (checker measures, engine prevents)

pattern | subjects | lessons hit | rule that prevents it | where
--- | --- | --- | --- | ---
Stock or generic recap icons that don't match their card (shield, refresh arrow, stopwatch, up arrow, clock, padlock, tick, network graph, document, gauge, gear) | 11 (not AR/VR, OOP, Web, ML, TOC) | 35 (17 Nov 25: Linux 5, PDC 5, Blockchain 3, Graphics 3, NLP 3, Quantum 2, Digital 2, CFP 1, Mobile 1; 18 Nov 10: SE 7, DS 3) [AI 2] | the generator's recap template asks for `'TODO icon'` (book2lesson.py:369), and the engine draws a name from its biotech icon set (lesson_template.html:588, icon() at :596). Generator asks for a lesson-drawn picture instead; checker warns (approved change) on a recap panel that uses a built-in ICON name unless META.allow lists it (AR/VR's stopwatch on a timing card was fine) | generator + checker
Tiny or faint pictures: recap pictures a tenth to a fifth of the card; bookfig halves that are a thin strip on an empty stage; split figures with orphan arrows or missing labels | 12 (17 Nov 9; ML, SE, TOC) | 55 (17 Nov 32: tiny recap 12, small or split bookfig 20; 18 Nov 23: ML 14, SE 8, TOC 1) [AI 2] | checker measures the ink box of each recap picture (fail under 35% of the picture area) and of each bookfig scene (fail under half the stage, or any shape cut by the view); generator splits a figure only between steps whose halves each keep their labels | checker + generator
Text that overflows its card or overlaps a line, still there at 0.995 (recap header pills wider than the card, labels past their card, lines through labels, values on ticks) | 8 (Quantum, AR/VR, PDC, Blockchain, OOP, Digital, ML, SE) | 22 (17 Nov 14; 18 Nov 8: ML 4, SE 4) | checker, at the last frame of every scene at 0.995: each text box inside its panel, no two text boxes intersect, warn when a stroke crosses text; engine fits the recap capbox font to the card width (fit() already does this for card lines) | checker + engine
Picture contradicts the narration or its own numbers (stack after ADD shows three items, braces over the wrong rows, colours that don't match the RGB values, a numbered cycle in the wrong order, a complete DFA with a missing edge, unnamed DFD flows the narration calls named) | 13 (not Quantum, AR/VR, DS) | 25 (17 Nov 17; 18 Nov 8: ML 2, TOC 2, SE 2, Web 2) | not checkable by script. WRITE.md: draw the end state the line states, in the colours the numbers give; the fact review (step 4) looks at every sheet | WRITE.md + fact review

### C. Facts (writer brief and a fact review; a script can't catch these)

pattern | subjects | lessons hit | rule that prevents it | where
--- | --- | --- | --- | ---
Lesson contradicts itself or hides its givens: an answer uses data the question never shows, the exam switches to a different corpus, grammar or machine from the worked example, two scenes or two lessons give different values or rules | 14 (not AR/VR, OOP) | 39 (17 Nov 23; 18 Nov 16: ML 5, SE 4, DS 3, TOC 2, Web 2) | WRITE.md: every pq shows all its givens; a pa uses only those and what the lesson showed; a question that reuses or changes the worked example's data says so | WRITE.md + fact review
Exam traps whose "Don't write" isn't wrong, whose stated wrong result isn't what the mistake produces, or that state one convention as the only one (row vs column vectors, jitter, deductible order, ½λw², UML sequence numbers) | 11 (17 Nov 8; Web, ML, SE) | 23 (17 Nov 15; 18 Nov 8: Web 3, ML 3, SE 2) | WRITE.md: recompute the wrong answer from the stated mistake; the Don't write must be false under every common convention, or the card names the convention. Generator marks book traps `src:'book'` so the checker can list writer-made traps for review | WRITE.md + generator + fact review
Dated, simplified or overstated facts stated as current: pre-Merge miners, GCC before 14, Linux 0.01 "under the GPL", React.createElement, *ngIf, the HTML outline, "sufficient" said as "when", a dropped "for every p", hierarchy without its conditions | 9 (Linux, CFP, Mobile, AR/VR, Blockchain, Web, TOC, SE, DS) | 19 (17 Nov 12; 18 Nov 7: Web 3, TOC 2, SE 1, DS 1) | WRITE.md: software, protocol and kernel behaviour names its version or era on screen ("since GCC 14", "since React 17", "before the Merge, 2022"); keep the book's own caveats ("simplified", "for every p") | WRITE.md + fact review
Errors inherited from the unit book | 5 (AR/VR, Digital, TOC, ML, DS) | 11 (17 Nov 6, fixed in the books; 18 Nov 5: TOC 3, ML 1, DS 1) | a fix thread that changes a fact or a bookfig also fixes the unit book and reruns pack/check_book.py; WRITE.md: a book error the writer spots goes in the hand-back, not into the narration | WRITE.md + the fix threads
Code on screen that wouldn't compile or run as shown, or whose shown output is not what it prints | 4 (CFP, Mobile, Blockchain, Web) | 6 (17 Nov 4; 18 Nov Web 2) | checker compiles every code board that names its language (gcc/g++ -fsyntax-only, javac, solc, others when installed; prints "skipped" if not) and fails on an error; a fragment is marked `frag:true`; WRITE.md: code panels are complete or marked as a fragment | checker

### D. Engine labels (approved 17 Nov)

The header kicker "UNIT n · LESSON k OF K" (written by book2lesson.py:316 as META.kick) and the question-card label
"QUESTION n · UNDERSTAND / APPLY / ANALYZE" (lesson_template.html:916 to 927) are on all 337 lessons; 11 subjects flagged
the header and 10 flagged the label. Approved: the kicker shows the subject and topic, with no unit or lesson number, and the
card shows "QUESTION n" only. The unit and Bloom regexes above also run on the kicker and the card labels.

### Seen in one subject only (no rule proposed)

"metres" in say (AR/VR, WRITE.md:39 already covers it); a real organisation's name on screen, "IRCTC" (OOP, and DS's
"IRCTCTRAINS", so this is now two subjects: add "IRCTC" to the checker word list); "the usual Indian text" (OOP); "Your
turn" with no pause before the answer (Quantum); a writer's "(from memory; check)" note on screen (Web); "Colours" on
cards under a "colors" title (Web); a sources line copied from another lesson (Web 2, TOC 1).

### On YouTube

AI and DBMS are on YouTube; neither is rebuilt. None of the 337 audited lessons is: every audited subject's pipeline.json has
live: false for every unit (Web has no pipeline.json), and the video link fields (upload_sheet.json or videos*.json) are
empty. So every fix can be made in place before upload, with no re-upload.

### Order (approved)

1. Fix the 17 Nov must-fix facts, in the lessons and the unit books (done).
2. Checker text rules (A), run on say and rendered text, since they fail the build by themselves.
3. Generator lines 316, 324, 369, 389, 485, 498, 501, with a rebuild of the generator's sample to confirm the checker passes.
4. Checker layout rules (B) and the engine capbox fit.
5. WRITE.md lines for C, and the trap and code rules; the fact-review step in the subject pipeline.

## Step 6: text rules on the earlier subjects (17 Nov, script only, report only)

The approved text rules (`lesson_build.py --check`, engine commit 5038bd3) run by script on every lesson source of the
subjects built before the 17 Nov audits: 13 CSE subjects and 3 Biotech subjects, 342 lessons (Microbiology's sources were
taken out of its built pages with lesson_extract.py). Each cell counts lessons with at least one hit. AI and DBMS are on
YouTube: reported only, never rebuilt. Nothing was changed.

subject | lessons | pass | sources line | other "book" | unit (outro) | unit (other) | Bloom said | site line | ^ or _ maths | warn: built-in icons | warn: mixed grouping | warn: filler
--- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---
Artificial Intelligence (on YouTube) | 22 | 0 | 22 | 8 | 5 | 5 | 5 | 2 | 4 | 2 | 0 | 1
Algorithms | 25 | 1 | 21 | 13 | 6 | 2 | 6 | 0 | 4 | 2 | 0 | 0
Cloud Computing | 23 | 1 | 20 | 18 | 5 | 1 | 13 | 1 | 6 | 3 | 1 | 0
Computer Networks | 22 | 1 | 15 | 11 | 5 | 1 | 10 | 0 | 10 | 3 | 0 | 0
Computer Organization | 22 | 0 | 22 | 12 | 5 | 1 | 2 | 0 | 6 | 4 | 0 | 0
Compiler Design | 19 | 0 | 18 | 7 | 5 | 3 | 5 | 0 | 1 | 2 | 0 | 1
Computer Vision | 24 | 0 | 24 | 5 | 6 | 2 | 23 | 0 | 11 | 1 | 0 | 0
Data Science | 21 | 2 | 14 | 9 | 5 | 2 | 8 | 0 | 6 | 0 | 1 | 0
DBMS (on YouTube) | 23 | 0 | 23 | 15 | 5 | 2 | 17 | 0 | 1 | 3 | 0 | 2
Deep Learning | 21 | 0 | 21 | 18 | 5 | 1 | 13 | 0 | 13 | 1 | 0 | 3
IoT | 19 | 0 | 17 | 12 | 5 | 1 | 13 | 0 | 12 | 0 | 1 | 0
Operating Systems | 23 | 0 | 21 | 12 | 5 | 1 | 10 | 2 | 5 | 5 | 0 | 1
Security | 22 | 0 | 22 | 17 | 5 | 1 | 16 | 1 | 7 | 2 | 1 | 1
Biochemistry | 22 | 0 | 22 | 22 | 5 | 22 | 13 | 6 | 3 | 20 | 0 | 1
Cell Biology | 15 | 0 | 8 | 15 | 4 | 15 | 8 | 5 | 2 | 12 | 0 | 0
Microbiology | 19 | 0 | 12 | 19 | 5 | 19 | 11 | 6 | 5 | 12 | 0 | 0
**All** | **342** | **5** | **302** | **213** | **81** | **79** | **173** | **23** | **96** | **72** | **4** | **10**

Read with it:
- 5 of 342 lessons pass every failing rule. The sources line ("Sources the book draws on") alone is in 302; a fix in
  the generator and a scripted edit of each lesson's `figs` note clears it with no voice change.
- Other "book" wording (213 lessons) is mostly the agenda star "Chapters x to y of your book" (screen only), plus spoken
  lines such as "Your book's figure" and AI's "this book picks the rational agent".
- Unit numbers: 81 lessons have "Next time, Unit N" and the NEXT UNIT card in the outro. In Biotech every lesson also
  shows a "Biochemistry · Unit 4"-style label on its notes page (the "unit (other)" column).
- Bloom levels are spoken in 173 lessons ("An understand question", "Question three, analyze."). The engine's question
  card label and the "UNIT n · LESSON k OF K" kicker are on every built page as well; the new engine removes both on any
  rebuild, so they are not counted above.
- Site or finder lines: 23 lessons (AI 2, OS 2, Cloud 1, Security 1, Biotech 17).
- Caret or underscore maths on screen: 96 lessons (worst in Deep Learning 13, Computer Vision 11, IoT 12, Networks 10).
- Warnings: built-in recap icons in 72 lessons (44 of them Biotech, whose recaps were built on the stock set), mixed
  number grouping in 4, filler words in 10.
- Seen while making the notes PDFs: the PDFs carry the book's prerequisite boxes ("You need Unit 1, for where input sits
  among the components of a VR system"), so the notes still name unit numbers. make_site.py should drop or reword them.

Most of these hits are mechanical (sources line, agenda star, outro card and line, Bloom openers): the same script that
cleared the 25 rebuilt lessons (rules_fix: no new words beyond "Question one", "Next time:" and "from your free notes")
clears them, and `--revoice` voices only the changed lines (in the rebuild, 0 to 7 lines a lesson).

Rebuild of the 25 lessons not on YouTube (17 Nov): built with `--revoice`, then once more with `--reuse` for the final
header fit. All 25 pass `--check`; every sheet has 0 page errors, 0 cue failures, nothing outside the safe area, and the
play-through check passes. Re-voiced lines per lesson: 0 to 7 (68 in all). Layout warnings left are older design, not
rebuild damage: small recap pictures, book figures under half the stage, and text-over-text hits on hidden layers
(c-oop-u6-L1 scenes 13 and 17).

## Artificial Intelligence (17 Nov, first audit)

Checked all 22 c-ai lessons (every scene, narration and frame). Facts, numbers and layout were clean. Found:

1. Non-existent site: c-ai-u5-L4 and c-ai-u6-L4 outros say "Find this unit in your own syllabus on the University free n easy
   site"; u6-L4 also shows "Find your syllabus on the site". Rule: no site or finder line until the site is live.
2. "Chapters x to y of your book" on the title page (agenda `star`) in u3-L1, u3-L3, u5-L4, u6-L2, u6-L3, u6-L4.
   Rule: always "of your free notes"; never "book".
3. Stock recap icons with no meaning: u1-L4 (recycle for Search, shield for Toy problems), u3-L2 (shield for Alpha-Beta,
   timer, up arrow). Rule: recap pictures drawn from the lesson's own content (tree, board, table), no stock icons.
4. Tiny or faint recap pictures: u2-L2 (all three), u6-L4 (Clustering; MYCIN card is an empty dashed "engine" box).
5. Caret maths on screen: "O(b^(d/2))", "b^(m/2)" in u2-L2 (4 places) and u3-L2. Rule: real superscripts.
6. Spoken Bloom levels: "Question two, at the apply level" (9 lines in u1-L2, u2-L1, u3-L1, u4-L3). Rule: no Bloom words in narration.
7. Unit numbers spoken or shown ("Next time, Unit two", "use probability (Unit 5)"). Rule: name the topic, not the unit number.

Published videos stay as they are (no re-upload). The two "site" videos get a description line until the site is live.
Fixed already: the recycle icon's arrowhead (engine, data pack v44).

## Data Structures (audited 17 Nov 2026, 25 lessons, every scene, frame, worked example, model answer and trap)

Facts: clean. About 120 worked numbers and model answers recomputed (addresses, recurrences, Big-O constants, heaps,
AVL and red-black steps, B-tree splits, BFS/DFS, Kahn, Kruskal/Prim, Dijkstra, Floyd-Warshall rounds, sort passes,
Shell shifts, radix passes, hashing and probe counts, KMP lps and comparisons, Boyer-Moore shifts, trie nodes): no error.
All 52 exam traps checked: every "Don't write" is wrong and every "Write" is right. No checker errors on any sheet.

lesson | scene | what's wrong | severity
--- | --- | --- | ---
c-ds-u6-L5 | outro (24) | says and shows "Find this unit in your own syllabus on the University free n easy site" and "Every Data Structures unit book and lesson on the University free n easy site" (no such site; unit books not offered) | misleading: should fix
c-ds-u6-L5 | bookfig (5) | spoken "Your book's figure" | should fix
c-ds-u1-L4, u4-L3, u4-L5, u5-L1, u5-L2, u5-L4, u6-L1, u6-L5 | agenda (1) | "Chapters x to y of your book" (must be "of your free notes") | should fix
c-ds-u1-L4, u2-L4, u3-L3, u4-L5, u5-L4 | outro | "Next time, Unit two/three/…" spoken; "NEXT UNIT, Unit N" card | should fix
c-ds-u1-L1 | pa (20) | model answer says "balanced trees come in unit four" / "(hence AVL trees, Unit 4)" | should fix
c-ds-u2-L3, u4-L2 | pq (17, 19 / 15, 17) | "Question two, at the apply level", "at the analyze level" spoken | should fix
c-ds-u1-L3 | recap | stock icons: up arrow (Notations), stopwatch (Cases), green tick (Linear search) | cosmetic
c-ds-u4-L5 | recap | plain "4 KB" box and up arrow | cosmetic
c-ds-u6-L3 | notebook (4) | "Θ(n^1.5)" typed with a caret | cosmetic

Not slop (checked): "booking site" (u4-L5 hook) and "train site" (u5-L4 hook) are story words.
Same patterns as the AI lessons, so the rules proposed above (no site line, "free notes" never "book", topic not unit
number, no Bloom words, real superscripts, recap pictures from the lesson) would have caught all of them.

## Data Structures (18 Nov)

Second pass over the same 25 lessons (B.Tech/CSE/Data Structures/html, staged from the PC). It builds on the 17 Nov section
above: rows already listed there are not repeated, and lines added to a pattern the 17 Nov rows only partly covered say so.
Method: dumped every scene's say and the rendered text of its last frame at 0.995 (581 scenes), script-checked them for
book wording, site lines, unit numbers, Bloom words, caret or underscore maths, filler and repeats, ran lesson_sheet.py on
all 25 at 0.92 and 0.995 and looked at every sheet. Checker: 0 page errors, 0 cue failures, 0 text outside the safe area on
every lesson. Recomputed every trace and number again, by hand and in Python: addresses, step counts, Euclid, Θ constants,
recurrences (Hanoi, fib(40) calls, T(1024) = 11), sparse and fast transpose, array-list moves, Josephus (survivor 4),
polynomial add and R(2) = 68, first and best fit, every stack, queue, circular-queue and deque trace, infix to postfix and
prefix, postfix 52 and 9, tree counts, inorder traces, BST deletes, AVL RL (preorder 30 20 10 25 40 50), heap build,
deleteMin and insert 8, red-black inserts, B-tree order 3 and the 2-3 tree, CLRS t = 51 (4 reads), degrees, matrix vs list
memory (4 MB vs 168 KB), BFS/DFS, Kahn and DFS topological orders, components and cycles, Kruskal and Prim (21), Dijkstra
and Floyd-Warshall rounds, Bellman-Ford, binary search, the three simple sorts, merge sort (17 comparisons, 24 copies),
Lomuto, heap sort, Shell 11 vs 21 shifts, radix passes, log₂ n! (7 and 22), external sort k = 9, every hash and probe
(Knuth's 1.75, 2.5, 50.5, 10, 1.39), mod 13, 17011 prime, KMP lps [0,0,1,2,3,0] and [0,1,0,1,2,2,3] with 9 comparisons vs
13 naive, Boyer-Moore NEEDLE (shifts 5, 6, 4, found at 15, 10 comparisons, 16 of 24 never read), the trie (8 nodes + root).
The 17 Nov "facts: clean" no longer holds: the stack dry run below is wrong, and three statements are misleading.
Sheets: no overflow, overlap or faint picture; one more recap uses engine stock icons (u5-L4). Not on YouTube:
pipeline.json has live: false for all six units and the upload sheet has no video links.

lesson | scene | what's wrong | severity
--- | --- | --- | ---
c-ds-u3-L1 | notebook (11) | stack dry run, MAX = 4: after push 5, 8, 2, 9 and the overflowing push 4, it says and shows "pop, pop, peek, pop, pop print 9, 2, 8, 8, 5" and "The last pop finds top at minus one: underflow". Those five calls (four pops) empty the stack exactly, so nothing underflows. The book's question has a fifth pop (pop, pop, peek, pop, pop, pop); the lesson dropped it | wrong fact: must fix
c-ds-u6-L1 | bookfig (8), figs (19) | spoken and captioned "Only insertion sort does less work when the data is nearly sorted", against the same lesson's notebook (9) and trap2 (11): bubble sort with the swapped flag is O(n) on sorted input. The caption is the book's Figure 6.2.1, so the unit book needs the same fix | misleading: should fix
c-ds-u2-L3 | recap (14) | card "Keep tail: both ends O(1)": deleting the last node still walks to the node before tail, O(n), as the lesson's own notebook (11) says; only insert at both ends and delete at the front are O(1) | misleading: should fix
c-ds-u5-L3 | pa (16) | "When is the MST unique?" answered "When all the edge weights are distinct": that is sufficient, not necessary (a graph with tied weights can still have one MST). Say "It is unique if all weights are distinct" | misleading: should fix
c-ds-u4-L4, u4-L5, u5-L3 | calc (11), calc (6), bookfig (3) | spoken "Now the book's example", "Now the book's number", "Here is the book's figure" (adds 3 lessons to the 17 Nov book rows) | should fix
c-ds-u1-L3, u2-L4, u5-L2 | pq (18/20/22, 16/18/20, 15/17/19) | spoken Bloom levels: "An understand question", "An apply question", "An analyze question" | should fix
c-ds-u5-L1 | pq (15, 17, 19) | spoken Bloom levels: "An understand question", "Question two, apply level", "Question three, analyze level" | should fix
c-ds-u2-L3, u4-L2 | pq (15 / 13) | "An understand question" spoken; the 17 Nov row listed only their Question two and three lines | should fix
c-ds-u6-L5 | outro (24) | "That completes all six units" spoken and an "All six units" card title (unit reference; the 17 Nov row covers only the site and unit-book lines on this card) | should fix
c-ds-u3-L2, u4-L2 | hookArt (0) | same calculator hook twice, same picture: "2 + 3 × 4 gives 14, not 20" and "(2 + 3) × 4 = 20" | should fix
all 25 lessons | figs (19 to 26) | "Sources the book draws on: …" on screen | cosmetic
all 25 lessons | META | META.subject is "biotech" | cosmetic
c-ds-u2-L3, u4-L2 | agenda (1) | "Chapters x to y of your notes" without "free" | cosmetic
c-ds-u4-L5 | bookfig (12) | spoken "Your notes draw the same story" without "free" | cosmetic
c-ds-u5-L4 | recap (14) | engine stock icons: 'map' network on "Single-Source Shortest" and 'stop' red ✗ on "Negative Edges" | cosmetic
c-ds-u1-L1 | hookArt (0) | "To find the fortieth mark … forty pointer hops" with "Linked list: 40 pointer hops" on screen: the fortieth mark is index 39, so 39 hops; the lesson's own calc (6) uses roll 41 → index 40 → 40 links | cosmetic
c-ds-u1-L1 | outro (22) | next-lesson card "Static and dynamic memory allocation · Algorithms" leaves out the third chapter, time and space complexity, that Lesson 2 covers | cosmetic
c-ds-u1-L4, u2-L1, u2-L2 (hooks); u2-L4 hook, u3-L3 bookfig (4) (jokes) | hookArt (0), bookfig (4) | three hooks set in a cinema row (your row number; row six, seat twelve; a late friend wants the middle seat) and two cinema jokes ("booking a whole cinema for two friends", "a cinema turning you away from empty seats"): different stories, same setting | cosmetic
c-ds-u3-L2, u4-L2 | trap2 (13 / 11) | the same trap twice, "the first pop is the right operand / right child", also in both recaps and outros (the second is the tree form of the first, so it can stay if the lesson says so) | cosmetic
c-ds-u6-L5 | pa (18) | example text "IRCTCTRAINS" uses a real organisation's name (as OOP's IRCTC) | cosmetic

Count: 1 must fix, 9 should fix (3 misleading), 10 cosmetic (20 lines). With the 17 Nov rows, Data Structures has 1 must
fix, 15 should fix and 13 cosmetic. For the synthesis brackets: book wording DS 9 → 12 lessons (plus 25 sources lines),
spoken Bloom DS 2 → 6 lessons, unit references DS 1 → 2, stock recap icons DS 2 → 3, repeats DS 0 → 2 (calculator hook,
first-pop trap), META.subject DS 25. Patterns: one dropped step in a trace (the narration kept the book's ending), one
book caption that contradicts its own chapter, recap and model-answer wording that turns "only for insert" or
"sufficient" into "always".

## Linux and Shell Programming (17 Nov)

Audited 17 Nov 2026: all 16 c-unix lessons, every scene, narration and frame (sheets at 0.92 and re-rendered at 0.995; the
cut-off lines at 0.92 were typing animations and render whole at 0.995). Checker: 0 page errors, 0 cue failures, 0 text
outside the safe area on every sheet. About 60 worked numbers and model answers recomputed (dates, install/clone minutes,
licence saving, syscall counts, ls -lah sizes, chmod/umask, link counts, count.sh, the cut|grep|sort|head and grep|sed|awk
pipelines, return 300 = 44, /24 hosts, ping loss, 120 MB in bytes, cron cut-off, PID hash buckets, jiffies wrap, 32-bit page
translation, pipe fill, ext2 limits and byte 300000, dev_t, CPU shares). All 30 exam traps checked; every command and
flag shown (chmod, umask, ln, find, setfacl, usermod -aG, passwd -l, apt, systemctl, ss, ip, mount -t nfs, scp, docker -p,
virt-install, subprocess.run, crontab, set -e/-u/-x, pipefail) is right. Scene = 0-based SC index (the Lnn.png number).
No site/finder line, college name, TODO, placeholder, caret maths or repeated non-template sentence found.

lesson | scene | what's wrong | severity
--- | --- | --- | ---
c-unix-u1-L1 | notebook (5) | says and shows "1991: Linus Torvalds announces a kernel, under the GPL"; Linux 0.01 (1991) had Torvalds' own no-commercial-use licence, GPLv2 came with 0.12 in 1992 | wrong fact: must fix
c-unix-u4-L1 | bookfig (14), calc (16) | "apt upgrade -y: 12 upgraded, 45 − 12 = 33 still waiting" with no reason given; apt upgrade installs every available upgrade except held-back or phased ones, so students learn that upgrade is partial | misleading: should fix
c-unix-u4-L1 | pa (22) | Q2 asks for PID, PPID and STAT after kill -9 5010; the answer never states them (5010, 5000, Z briefly, then no row) | misleading: should fix
c-unix-u2-L2 | calc (10) | (d) Priya is refused lab (drwxr-x---) as "other", but lab's group is never given and scenes 13 and 15 put Priya in students, ravi's group; with that group she would get r-x | misleading: should fix
c-unix-u5-L3 | pa (19) | Q2 answer (write returns 10536, "pipe full at 65536 B") treats the pipe as a byte-counted ring; Linux fills whole 4 KB page slots, so a real O_NONBLOCK write here returns 8192. State the byte-buffer assumption | misleading: should fix
c-unix-u5-L1 | notebook (4), calc (5), trap2 (6) | "bucket = PID mod B" and the trap's "right" answer (task list + PID hash) are the pre-4.15 model; the hash was hash_long, and PIDs now live in an IDR radix tree. Say "classic kernels" | misleading: should fix
c-unix-u5-L3 | notebook (3), recap (15) | "A socket is a pipe with an address": a pipe is one-way, a socket is a two-way endpoint with a domain and type | misleading: should fix
c-unix-u1-L2 | bookfig (5) | Figure 1.3.1 shows "ls calls open, read" to list a directory; read() on a directory fails (EISDIR), ls uses getdents64 | misleading: should fix
c-unix-u3-L4 | hookArt (0), calc (5) | hook asks "who scored sixty or more?", but the pipeline first drops every name starting with R (grep -v '^R'), which has nothing to do with the question; a Ravi with 65 would be missed | misleading: should fix
c-unix-u5-L1 | recap (14) | Signals card shows a big red X for "blocked = pending, not ignored": the picture says discarded | misleading: should fix
c-unix-u1-L1, u2-L1, u3-L1, u3-L3, u5-L2, u5-L3, u5-L4 | agenda (1) | "Chapters x to y of your book" (must be "of your free notes") | should fix
c-unix-u2-L1 | bookfig (3) | spoken "Here's the tree from your book." | should fix
c-unix-u3-L4 | bookfig (3) | spoken "Here is the pipeline from your book." | should fix
c-unix-u3-L3 | calc (5, 11) | spoken "Try the book's example", "Now the book's sales example" | should fix
c-unix-u1-L3, u2-L2, u3-L4, u4-L3 | outro (22, 25, 22, 22) | "Next time, Unit two/three/four/five" spoken; "NEXT UNIT, Unit N" card | should fix
c-unix-u1-L1, u3-L1, u4-L1, u5-L2, u5-L3, u5-L4 | pq (u1-L1 18/20/22; u3-L1, u5-L2, u5-L3 16/18/20; u4-L1 19/21/23; u5-L4 14/16/18) | spoken Bloom levels: "An understand question", "Question two, apply", "at the apply level", "at the analyze level" (18 lines) | should fix
all 16 | figs (second to last) | "Sources the book draws on: …" shown | cosmetic
c-unix-u1-L3, u4-L2 | agenda (1) | "of your notes" (house wording is "your free notes") | cosmetic
c-unix-u1-L1 | recap (17) | stock stopwatch for "90 processes ÷ 2 cores = 45 per core" | cosmetic
c-unix-u3-L4 | recap (14) | stock shield for "Safe scripts"; "Key numbers" card (0, 1, 126, 127, 128+n) shows the awk output "3 229" | cosmetic
c-unix-u4-L2 | recap (14) | stock clock for "Services", stock shield for "The path" | cosmetic
c-unix-u5-L2 | recap (15) | stock shield for "Kernel locks", generic network graph for "Paging", plain tick for "The rules" | cosmetic
c-unix-u5-L1 | recap (14) | "Kernel data" picture is loose coloured dots, no list, hash or tree | cosmetic
c-unix-u2-L1 | recap (13) | all three recap pictures tiny and faint (outline tree, small terminal, small "÷1024 5.0M" box) | cosmetic
c-unix-u3-L3 | recap (13) | "Order" picture is two tiny dots and an arrow; "Pipes" is a small bar | cosmetic
all 16 (engine) | every scene header | "UNIT n · LESSON x OF y" shown on every page: unit number on screen (decide whether the rule covers the header) | cosmetic
all 16 (engine) | pq, pa | on-screen label "QUESTION n · UNDERSTAND / APPLY / ANALYZE": Bloom level shown (decide whether the rule covers labels) | cosmetic

Not slop (checked): "just", "simply", "actually", "unlock(s)" hits are plain usage (spinlock unlock, "the shell is just a
program"). Same patterns as AI and Data Structures (book wording, unit numbers, spoken Bloom, stock recap icons, tiny recap
pictures); new here: facts that are dated or simplified kernel models stated as plain Linux fact (GPL date, PID hash, pipe
bytes), and answers that skip part of their own question.

## Computer Fundamentals and Programming (17 Nov)

Audited 17 Nov 2026: all 16 c-fund lessons, every scene, narration and frame (sheets at 0.92; the three suspect frames
re-rendered at 0.995 were typing animations and render whole). Checker: 0 page errors, 0 cue failures, 0 text outside the
safe area on every sheet. Every worked example and model answer recomputed (Moore's law, laptop ad, bus bottleneck, address
lines, disk read, base conversions, binary + − × ÷, complements, IEEE 754 encode/decode, chop/round error, BCD, Gray, UTF-8
bytes, Full HD size, truth tables, minterms, De Morgan, NAND-only circuits, ripple-carry adder, digit sums, bill ladder,
row/column-major addresses, struct/union sizes, endianness, SQUARE macro); all correct. The C on screen was compiled and run
with gcc 13 (main.c + total.c and nm, the predict-the-output programs, 17 % 5 * 2 + 3 < 10 && 4, switch fall-through,
reverse 1234, pointer arithmetic, sizeof of every struct and union shown): outputs match. All 32 exam traps checked: every
"Write" is right and every "Don't write" is wrong, except the two lines below. No site/finder line, college name, TODO or
placeholder, and no repeated sentence beyond the template lines. Scene = 0-based SC index (the Lnn.png number).

lesson | scene | what's wrong | severity
--- | --- | --- | ---
c-fund-u5-L2 | bookfig (3) | Figure 5.3.1 shows `char s[10] = "HELLO";` with cells 6 to 9 as "?" and the narration says they "hold leftover junk"; a string initializer zero-fills the rest of the array, so they are all '\0' (same "?" cells on names[3][8]) | wrong fact: must fix
c-fund-u5-L3 | trap2 (7) | "Forget the ampersand or the star, and you get ten twenty": swap_r(a, b) without & passes ints as pointers, which gcc 13 warns about, gcc 14 refuses to compile, and which segfaults when run (checked). Only the missing star prints 10 20 | wrong fact: must fix
c-fund-u4-L2 | pa (15) vs pa (19) | A1 says double keeps rounding error small "as in money totals"; A3 in the same lesson says never use float or double for money | misleading: should fix
c-fund-u3-L1 | notebook (10) | Worked example 1 never shows or says the expression being simplified (the book's F = A·B + A·(B + C) + B·(B + C)); the board starts at "Distribute: …", so the step and the "3 AND + 3 OR" gate count can't be followed | misleading: should fix
c-fund-u4-L1 | trap2 (12) | "A missing header gives an implicit declaration warning instead": since GCC 14, implicit function declaration is an error by default in C99 and later; true only for older compilers | misleading: should fix
c-fund-u6-L1 | bookfig (4) | Figure 6.1.1 puts pointer parameters x and y at addresses 3000 and 3004 (4-byte pointers); the same lesson's answer 1 (pa 14) says a pointer is 8 bytes | misleading: should fix
c-fund-u6-L1 | notebook (3) | the picture puts int a and the int array both at address 1000, and item 4 and the picture use an undeclared q while the narration talks about p | cosmetic: later
c-fund-u1-L1, u1-L3, u2-L1, u2-L2, u4-L2, u4-L3, u5-L1, u5-L3 (8) | agenda (1) | "Chapters x to y of your book" on the title page (book2lesson.py:324 writes it) | cosmetic: later
c-fund-u3-L1, u3-L2 (2) | agenda (1) | "Chapters 3.x to 3.y of your notes": "free" missing | cosmetic: later
c-fund 14 of 16 (all but u2-L3, u4-L1) | figs (last but one) | on-screen note "Sources the book draws on: …" (book2lesson.py:389) | cosmetic: later
c-fund-u1-L1, u1-L3, u2-L1, u3-L2, u4-L3, u5-L1, u6-L1, u6-L2 (8) | pq (all three) | spoken Bloom levels, 24 lines: "An understand question", "Question two, apply", "Question three, at the analyze level" | cosmetic: later
c-fund-u1-L3, u2-L3, u3-L2, u4-L3, u5-L3 (5) | outro (last) | "Next time, Unit two: …" spoken, and "NEXT UNIT / Unit 2" shown (book2lesson.py:501) | cosmetic: later
c-fund-u3-L1 | trap2 (6) | "Carries belong to binary addition, back in Unit two" spoken; picture label "Binary addition (Unit 2)" | cosmetic: later
c-fund all 16 | every scene | engine header "COMPUTER FUNDAMENTALS AND PROGRAMMING · UNIT n · LESSON m OF k" shows the unit number on every frame (lesson_template.html); decide whether the unit-number rule covers it | cosmetic: later
c-fund-u2-L2 | bookfig (10), recap (14) | caret maths on screen: "2^(129 − 127)" in Figure 2.4.1 and "1.f × 2^(e − 127)" on the recap card | cosmetic: later
c-fund-u4-L3 | recap (19) | stock recap icons: smiley faces labelled "a+b" and "if" for Operators and Decisions, a refresh arrow for Loops; nothing drawn from the lesson (expression tree, ladder, loop shapes) | cosmetic: later
c-fund-u1-L2 | hookArt (0) | filler: "Imagine rewiring your phone to open the calculator" | cosmetic: later
c-fund-u4-L3 | pq (24), pa (25) | asks for "two one-token fixes", but the answer's fixes are a reorder and a (float) cast, neither one token | cosmetic: later
c-fund-u1-L3 | bookfig (16), cfCode (19) | "seven-line C file" / "7-line C source", but the main.c shown is 8 lines; the nm listing "U total · U printf · T main" is not the order nm prints (T main, U printf, U total) | cosmetic: later
c-fund-u4-L2 | bookfig (3) | "±1.8 × 10³⁰⁸" renders with the last digit dropped low, reading as 10³⁰₈ (fallback glyph) | cosmetic: later
c-fund-u1-L2 | bookfig (4) | the lower crop of Figure 1.3.1 slices the control-unit, register and ALU boxes at the top edge | cosmetic: later
c-fund-u6-L2 | pq (16), pa (17) | names the union's char array "tag" ("the six-byte tag") right after Q1 used "tag field" for the type tag | cosmetic: later

Counts: 2 must fix, 4 should fix, 16 cosmetic (22 lines). Patterns shared with AI, Data Structures and Linux: "your book" /
"the book" wording (generator), unit numbers in outros (generator), spoken Bloom levels, caret maths, stock recap icons.
New here: C behaviour stated for one compiler era (implicit declaration as a warning; a missing & that "still prints"),
an initializer rule got wrong in a figure, two answers in one lesson that contradict each other, and a worked example whose
starting expression never appears on screen. Not slop (checked): "really" (u3-L1 pq 18) and "magic 18" (u4-L2, the term
"magic number") are plain usage. YouTube: pipeline.json has live: false for all six units and upload_sheet.json holds no
video links, so none of these 16 lessons is published.

## Quantum Computing (17 Nov)

Audited 17 Nov 2026: all 20 c-quantum lessons (6 units), every scene, narration and frame (sheets at 0.92, re-rendered at
0.995; the half-written highlight lines at 0.92 render whole at 0.995). Checker: 0 page errors, 0 cue failures, 0 text
outside the safe area on any lesson. Scene numbers below are the 0-based SC index (the Lnn.png number).
Facts: every worked example and model answer recomputed (memory for n qubits, eigenvalues, tensor amplitudes, e^(iA),
Born-rule and ± basis probabilities, partial trace of |Φ+⟩, Bloch angles, CHSH E and 0.8536, Robertson bound, H Z H,
three-CNOT swap, H S H, T⁴, teleportation and superdense branches, Qiskit counts and bit order, kickback signs,
Deutsch-Jozsa, Bernstein-Vazirani for s = 101 and 1011, Simon equations, QFT|01⟩, order finding for 15 and 21, Grover
P(k) for N = 16, counting for N = 100 and 64, one-time pad, BB84 sifting, entropies 0.469 and 0.8113, bit-flip χ, Hamming
(7,4) codeword, bit-flip syndromes, 3p² failure rate, VQE energy, kernel eigenvalues, Ising form of the portfolio, AES and
RSA bits). All 46 exam traps checked: every "Don't write" is wrong and every "Write" is right. One stated method is wrong.
Clean (scripted): no filler words (hits were "take a dive" in a joke, "unlocks" a lock, "landscape" the optimisation term),
no site or finder line, no college names, no TODO or placeholder, no repeated sentences beyond template lines.
YouTube: pipeline.json has live: false for all six units and videos.json has no video link, so none is published.

lesson | scene | what's wrong | severity
--- | --- | --- | ---
c-quantum-u3-L1 | pa (21) | "Multiply by H on the left: one half times zero, two, two, zero, which is X"; board hint "multiply HZ first, then H on the left". H·(HZ) = Z; H Z H = (HZ)·H needs H on the right. The matrix shown is right, the method said is wrong | wrong fact: must fix
c-quantum-u3-L3 | pa (17) vs bookfig (9) | answer for m1m2 = 11 says "XZ: apply Z first, then X", but the lesson's own circuit applies X (from m2) and then Z (from m1); both work up to a global sign, but the answer contradicts the picture | misleading: should fix
c-quantum-u1-L2 | bookfig (11) | box "H\|0⟩ = \|+⟩, first row: 0.7071, 0.7071": H\|0⟩ is the first column (same numbers only because H is symmetric); u2-L2 pa (19) says "second column" correctly | misleading: should fix
c-quantum-u4-L2, u4-L3, u5-L2 (3) | bookfig (4); calc (10); bookfig (3, 8, 13), calc (5, 10, 16) | spoken "the book's picture / example / figure / channel / repetition code", 8 lines (must be "your free notes") | should fix
c-quantum-u1-L3, u2-L1, u2-L4, u3-L3, u4-L1, u4-L3, u6-L1 (7) | pq (all three) | spoken Bloom levels, 21 lines: "at the understand level", "An understand question", "Question two, apply", "Question three, analyze" | should fix
c-quantum-u1-L3, u2-L4, u3-L4, u4-L4, u5-L3 (5) | outro (last) | "Next time, Unit two/three/…" spoken, and "NEXT UNIT / Unit N" shown (book2lesson.py:501) | should fix
c-quantum-u6-L1 | pa (22) | on screen "QPE (Unit 4) reads an eigenvalue of H into ancillas" | should fix
c-quantum-u6-L2 | outro (25) | "THAT'S A WRAP / All six units" card (unit count shown) | cosmetic: later
c-quantum all 20 | figs (last but one) | on-screen red note "Sources the book draws on: …" (book2lesson.py:389) | cosmetic: later
c-quantum-u1-L1, u1-L3, u2-L1, u2-L2, u3-L2, u4-L1, u4-L2, u4-L3, u4-L4 (9) | notebook, calc, trap2, recap, pq/pa, bookfig text | caret maths on screen, about 100 strings: "e^(iθ)", "e^(−iHt/ħ)", "a^(r/2)", "2^(n/2)", "N^(1/3)", "(−1)^(s·x)", "e^(2πijk/N)" (u1-L3 alone has it in 8 scenes) | cosmetic: later
c-quantum-u2-L1, u2-L3, u2-L4, u3-L1, u4-L1, u4-L2, u4-L3, u5-L2, u5-L3 (9) | notebook, bookfig, calc, pa | underscore subscripts on screen: "ρ_A", "tr_B", "P_m", "H_A ⊗ H_B", "S_z", "F_z", "U_f", "U_w", "U_CNOT", "d_min" (u2-L3 in 12 scenes); same problem as caret maths, for subscripts | cosmetic: later
c-quantum-u5-L3 | recap (14) | stock recap icons: orange shield (Error correction), six scattered dots (Fault tolerance, the "chain" icon), red down arrow (The threshold); nothing from the lesson (three-qubit code, transversal CNOT, threshold curve) | cosmetic: later
c-quantum-u6-L2 | recap (17) | stock-looking recap icons: refresh arrow with a tick (Industry), padlock (Security), a bare "U" gate (Quantum AI); small and faint | cosmetic: later
c-quantum-u1-L3, u3-L2, u4-L2 (3) | recap | tiny recap pictures: icons about a tenth of the card in faint circles (u4-L2's QFT card is a generic four-way arrow) | cosmetic: later
c-quantum-u1-L3, u4-L2 (2) | recap | header pill wider than its card: "OPERATOR FUNCTIONS" and "BERNSTEIN-VAZIRANI" run into the next card (still there at 0.995) | cosmetic: later
c-quantum-u2-L4 | bookfig (9) | the view crops off the z magnet, so a stray "½ down" arrow points at a "blocked" box; the rest of the frame is three lines of text | cosmetic: later
c-quantum-u2-L2 | bookfig (4) | three pairs of probability bars with no headings (the \|0⟩, H\|0⟩, ZH\|0⟩ labels are outside the view) | cosmetic: later
c-quantum-u4-L3 | calc (10) | "Your turn, with the book's next one" on a worked example the board solves at once, with no pause | cosmetic: later
c-quantum-u5-L2 | pa (20) | "So the capacity needs a limit": vague; meant "capacity is a limit over many uses" (the screen says so) | cosmetic: later
c-quantum-u1-L1 | notebook (6) | the "mid-90s" pill touches the "Error correction" label in the timeline picture | cosmetic: later

Counts: 1 must fix, 6 should fix, 13 cosmetic (20 lines). Patterns shared with other subjects: "the book" wording (generator
note on all 20 figs pages plus 8 spoken lines), unit numbers in outros (generator), spoken Bloom levels, caret maths, stock
or tiny recap pictures. New here: underscore subscripts typed on screen (9 lessons, the subscript twin of caret maths);
recap header pills wider than the card (engine, long upper-case labels); a matrix-order method stated backwards while the
numbers are right; an answer whose gate order contradicts the lesson's own circuit.

## Mobile Application Development (17 Nov)

Audited 17 Nov 2026: all 17 c-mobile lessons, every scene, narration and frame (sheets at 0.92; every line that looked cut off
re-rendered at 0.995, where all render whole, so they were typing animations). Checker: 0 page errors, 0 cue failures, 0 text
outside the safe area on every sheet. About 70 worked numbers and model answers recomputed (transmission and delay times,
generation download times, GSM slots and frame rate, N/D/Q/SIR, handover loss, tunnel overhead, 802.11 efficiency, RREQ counts,
weights and dp/px, fitCenter/centerCrop, header-row positions, byte counts, cursor order, 1.5 MB in bytes, SMS parts and cost,
camera centre and spans, location filter rates, PIN lockout times, versionCode/versionName, card fees, Swift fares, stack-view
widths, constraint conflicts): no arithmetic error. All 40 exam traps checked: every "Don't write" is wrong and every "Write"
is right, except where listed. Scene = 0-based SC index (the Lnn.png number). No site/finder line, college name, TODO,
placeholder or filler word found; the only repeated non-template sentences are the spoken Bloom lines below.

lesson | scene | what's wrong | severity
--- | --- | --- | ---
c-mobile-u3-L1 | pa (17) | model answer: "Return false, and the event falls through, so the command looks dead". The handler code has already run; false only lets the click go on to fragments or the item's intent, so nothing "looks dead" | wrong fact: must fix
c-mobile-u6-L3 | bookfig (3), notebook (5) | fare written as "8 km × ₹11.50 = ₹92.00" (no booking fee, outstation rate), while scene 8/11 of the same lesson and u6-L1/L2 price 8 km as 20 + 8 × 9.0 = ₹92; same answer from two contradicting fare rules | misleading: should fix
c-mobile-u6-L1 | bookfig (10), calc (13) | fareLabel shows "fare = 20 + km * rate" with no parameter type; the same lesson just taught that km = 8 is an Int and km * rate stops the build. The book has fareLabel(km: Double); the lesson never shows it | misleading: should fix
c-mobile-u5-L2 | bookfig (15) | caption "A lockout delay matters more than PIN length"; by the lesson's own numbers two more digits (100× = 100,000 s) beat the lockout (61×) | misleading: should fix
c-mobile-u5-L2 | pa (23) | cause given as "the network provider with no GPS view of the sky": the network provider never uses the sky; the cause is that only the network (cell/Wi-Fi) provider is giving fixes | misleading: should fix
c-mobile-u2-L1 | trap2 (15) | "compileSdk is build time only, never in the manifest": aapt2 has written android:compileSdkVersion into the merged manifest since build tools 28. The point (it does not set run-time behaviour) is right; "never in the manifest" is not | misleading: should fix
c-mobile-u2-L1 | pa (18) | "a retail phone has no Linux package manager or shell tools": every Android phone ships /system/bin/sh and toybox; only the package manager part is right | misleading: should fix
c-mobile-u2-L3 | bookfig (4), notebook (5), trap2 (6) | "Check resolveActivity first, start only when not null" is taught as the safe rule; with targetSdk 30+ (the earlier lesson uses 34) package visibility makes resolveActivity return null unless `<queries>` is declared, so Share silently does nothing. Say: declare `<queries>`, or catch ActivityNotFoundException | misleading: should fix
c-mobile-u2-L3 | notebook (5) | code panel would not compile: "Intent.ACTION_DIAL" and "Uri.parse(...)" with no new Intent, setType/putExtra with no receiver, share never declared, resolveActivity(...) != null with no if | should fix
c-mobile-u2-L2 | calc (13, 14), bookfig (11, 12) | question says "launch, Home, recents, Back, then rotate" as one sequence; after Back the activity is destroyed, so there is nothing to rotate (needs a relaunch, 3 more lines). Present the five as separate actions | misleading: should fix
c-mobile-u4-L2 | bookfig (10) | Figure 4.5.1: the ✓ line (what the viewer may do) is orange and the ✗ line (cannot list, cannot write) is green, so the picture reads the forbidden actions as allowed (already noted in done.log, not fixed) | misleading: should fix
c-mobile-u3-L1 | hookArt (0) | hook repeats u2-L2's hook almost word for word ("tap a counter to seven, turn the phone, it reads zero; where did the seven go?") | should fix
c-mobile-u1-L3, u2-L3, u3-L2, u4-L2, u5-L3 | outro (27, 23, 26, 28, 23) | "Next time, Unit two/three/four/five/six" spoken; "NEXT UNIT, Unit N" card (book2lesson.py writes this card itself) | should fix
c-mobile-u1-L1, u1-L2, u1-L3, u2-L1, u2-L3, u3-L1, u3-L2, u4-L2, u5-L1, u5-L2, u5-L3, u6-L4 | pq (u1-L1 18/20/22; u1-L2 15/17/19; u1-L3 20/22/24; u2-L1 17/19/21; u2-L3 16/18/20; u3-L1 16/18/20; u3-L2 19/21/23; u4-L2 21/23/25; u5-L1 14/16/18; u5-L2 18/20/22; u5-L3 16/18/20; u6-L4 14/16/18) | spoken Bloom levels: "An understand question", "Question two, apply", "at the apply level", "Question three, analyze" (36 lines). u2-L2, u4-L1, u6-L1, u6-L2, u6-L3 say only "Question one/two/three" | should fix
c-mobile-u1-L1, u1-L2, u1-L3, u2-L2, u4-L2, u5-L1, u5-L2, u6-L1, u6-L2, u6-L3, u6-L4 | figs (second to last) | "Sources the book draws on: …" shown; the other 6 lessons say "Sources the notes draw on" | cosmetic
c-mobile-u5-L2 | calc (12, 13) | formula board "N = 10^d" typed with a caret | cosmetic
all 17 (engine) | every scene | header strip shows "MOBILE APPLICATION DEVELOPMENT · UNIT n · LESSON k OF K" on every frame (META.kick from book2lesson.py); u6-L4 outro also shows "All six units" | cosmetic
all 17 (engine) | pq, pa | question cards print the Bloom level on screen ("QUESTION 1 · UNDERSTAND", "· APPLY", "· ANALYZE") from lv, even where the narration avoids it | cosmetic
all 17 | META | META.subject is "biotech" (book2lesson.py default --subject biotech); not shown today, wrong if the engine ever uses it | cosmetic
c-mobile-u2-L1 | bookfig (6) | second half of a split figure: the three columns have no platform names (Android, iOS, Windows Phone sit on the previous scene) | cosmetic
c-mobile-u2-L2 | bookfig (12) | second half of Figure 2.4.1: five line counts under empty space and two orphan boxes (onStart, onResume) cut from the rotate column | cosmetic
c-mobile-u4-L2 | bookfig (4, 10) | split-figure halves start with an orphan arrow from nothing; scene 4 is a small table in a mostly empty box | cosmetic
c-mobile-u6-L2 | notebook (13), trap2 (14) | the index-out-of-range trap repeats u6-L1's trap (0...count reads one past the end) one lesson later | cosmetic
c-mobile-u1-L1 | calc (5, 10) | two conventions in one lesson: "1 KB = 1024 bytes" in example 1, "1 MB = 10⁶ bytes" in example 2 (each hinted, but not explained) | cosmetic
c-mobile-u2-L1 | notebook (10) | "a stack of six layers" but the narration lists five (native libraries and ART share one) | cosmetic
c-mobile-u4-L1 | figs (25) | sources line cut: "Sources the notes draw on: Bill Phillips (SQLite databases and content providers)", no book title | cosmetic
c-mobile-u6-L1 | outro (23) | next card reads "Swift structures · Building" (chapter titles cut mid-name) | cosmetic
c-mobile-u5-L2 | recap (17) | "Key numbers" card uses a generic clock and padlock for two unrelated numbers (3 updates a minute; PIN 1,000 s → 61,000 s) | cosmetic

Recap pictures otherwise come from each lesson's own content (towers, hexes, tunnels, stacks, tables, fare boxes); no shield,
refresh arrow or up-arrow stock icon. No picture contradicts its narration except Figure 4.5.1's colours above (the colour
cues spoken in u1-L3, u2-L2, u5-L1 and u6-L4 match their figures). YouTube: pipeline.json has live: false for all six units
and videos.json has an empty video link for all 17 lessons, so none is published.

## AR/VR (17 Nov)

Audited 17 Nov 2026: all 21 c-xr lessons (6 units, built 17 Nov), every scene, narration and frame. SC arrays dumped with
Playwright; sheets at 0.92, every overlap re-rendered at 0.995. Checker: 0 page errors, 0 cue failures, 0 text outside the
safe area on any lesson. Scene numbers below are the 0-based SC index (the Lnn.png number).
Facts: every worked example and model answer recomputed (frame budgets, latency sums, samples per frame, ultrasonic d = vt,
mocap counts, tilt from gravity, gyro drift, lighthouse angle, lens 1/f = 1/v − 1/u, pixel arcmin, shutter rates, stereo
disparity, ITD and samples, spring and saturation, pin counts, b > kT/2, mesh bytes, Rz(90°) placement, sphere penalty
force, record counts, projection, culling chain, quaternion rotation and m00, ray–sphere t and d, Go-Go, route length,
weighted success, scene-graph positions, draw calls, impulse, A/B rates, overlay slip, marker depth, precision/recall,
normalised gain, round-trip distance); all arithmetic is right. The PushCube C# script compiles as shown (legacy Input).
Recap icons: the stopwatch (u1-L2, u4-L4, u5-L4) and refresh arrow (u1-L2) each sit on a timing or loop card, so not flagged.
YouTube: pipeline.json has live: false for all six units and upload_sheet.json has no video link, so none is published.

lesson | scene | what's wrong | severity
--- | --- | --- | ---
c-xr-u2-L2 | bookfig (10, 11), calc (13), recap (15) | hysteresis "enter 145°, leave 135° → one fist, one event", but the held fist reads 137–143° (the figure draws it never reaching the 145° line), so it never fires: zero events, not one. The band must sit around a reading that crosses it (e.g. enter 140°, leave 130° for a fist held at 140 ± 3°). Same error in the unit book's Figure 2.4.1 | wrong fact: must fix
c-xr-u5-L1 | trap2 (8) | "Don't write: ray selection picks the object nearest along the ray (small t)" marks a true statement wrong: ray casting does take the first hit along the ray (u2-L2 trap (7) and u5-L1 notebook (5) say so; the book says "selects the first object it hits"). The wrong-side picture also shows an off-ray sphere labelled "nearest along the ray". Trap is writer-made, not in the book | wrong fact: must fix
c-xr-u2-L2 | bookfig (4), calc (5, 6), pa (19) | linear "virtual = D + k(d − D)" taught as Go-Go; the book says this is a simplified linear form and the original Go-Go gain grows with d (quadratic); the lesson drops that caveat | misleading: should fix
c-xr-u4-L3 | calc (12) | "54 million triangles a second" drops "per eye" (book and figure 4.6.1 say per eye); both eyes need 108 million, and the hook says the city is drawn twice | misleading: should fix
c-xr-u6-L1 | bookfig (12), calc (13, 14) | "video view is 3.4 times worse" drops the book's "until the camera frame is delayed to match the render" (video can delay the real view to match); and "the difference is the camera capture" while 68 − 20 = 48 ms, not 33 | misleading: should fix
c-xr-u3-L4 | bookfig (4) | "the rule: pin pitch ≈ the two-point threshold" but the narration gives the palm threshold as 10 mm and the palm array uses a 5 mm pitch (book has the same) | misleading: should fix
c-xr-u2-L3 | bookfig (13), calc (15) | lighthouse timing (four 4.17 ms sweeps per 16.67 ms frame, a 120° fan, 28,777°/s) is the book's toy model, stated as how lighthouse works; real v1 rotors turn at 60 rev/s (21,600°/s). Say "a simplified model" | misleading: should fix
c-xr-u1-L2, u2-L1, u2-L2, u3-L1, u3-L3, u4-L1, u4-L2, u4-L3, u4-L4, u5-L1, u5-L2, u5-L3, u5-L4, u6-L2, u6-L3 (15) | pq (all three) | spoken Bloom levels, 45 lines: "Exam practice! An understand question.", "Question two, apply.", "Question three, analyze." (u4-L3: "Question one, understand.") | should fix
c-xr-u1-L3, u2-L3, u3-L4, u4-L4, u5-L4 (5) | outro (21, 25, 22, 23, 24) | "Next time, Unit two/three/four/five/six: …" spoken, and "NEXT UNIT / Unit N" shown (book2lesson.py:501) | should fix
c-xr-u4-L3, u5-L3, u5-L4, u6-L3 (4) | bookfig (3, 8); codeBoard (14, 15); bookfig (5, 7, 14); bookfig (4, 10) | "the book's figure / chart / script / safe first session", 9 spoken lines; u5-L3 also shows "The book's script: PushCube" as the title of two scenes | should fix
c-xr-u2-L2 | calc (12, 13) | caret maths on the formula board: "resolution = range ÷ 2^bits" (the hint on the same board writes 2⁸ correctly) | should fix
c-xr all 21 | figs (last but one) | on-screen red note "Sources the book draws on: …" (book2lesson.py:389) | cosmetic: later
c-xr-u6-L3 | outro (21) | "THAT'S A WRAP / All six units" card (unit count shown) | cosmetic: later
c-xr all 21 | META | META.subject is "biotech" on CSE lessons (book2lesson.py:485 defaults --subject to biotech); not drawn, but anything reading META gets the wrong subject | cosmetic: later
c-xr-u3-L1 | hookArt (0) | filler "A walk-in CAVE looks amazing" | cosmetic: later
c-xr-u1-L3 | calc (11) | narration says "metres" (WRITE.md: US spelling in say) | cosmetic: later
c-xr-u1-L1 | bookfig (9) | "Here are four landmarks on one time line" names three; the fourth dot (1968) has no label until the next scene | cosmetic: later
c-xr-u1-L1 | trap2 (12) | "CAVE, 1992: about two decades later" for a 24-year gap (the lesson's own worked example) | cosmetic: later
c-xr-u5-L3 | codeBoard (15) | "OnTriggerEnter checks the Wall tag and calls haptics" while the body is only a comment | cosmetic: later
c-xr-u4-L3, u4-L4, u5-L3, u5-L4, u6-L1, u6-L2 (6) | bookfig (8, 9); (4); (11); (5, 7); (5, 12); (15) | small figure in a mostly empty panel: one thin strip or a few text lines in the top third of the stage | cosmetic: later
c-xr-u3-L1, u4-L4, u5-L3, u4-L2 (4) | bookfig (11); (4); (11); (5) | overlaps still there at 0.995: sight lines run through the "L img / R img" labels; the 11.1 ms budget line cuts "show"; "AddForce 1.6 N·s, Impulse" fills its box edge to edge; the two spheres are cut off at the bottom by the zoom | cosmetic: later
c-xr-u1-L1, u1-L2, u6-L3 (3) | recap (14, 13, 13) | small recap pictures: icons about a fifth of the card (u1-L1's "Three waves" is four dots on a line) | cosmetic: later

Counts: 2 must fix, 9 should fix, 11 cosmetic (22 lines). Patterns shared with other subjects: spoken Bloom levels (15 of 21
lessons, the most of any pattern here), "the book" wording (generator note on all 21 notes pages plus 9 spoken lines),
unit numbers in outros (generator), caret maths, small figures and recap pictures. New here: META.subject defaults to
biotech for every non-biotech subject; a writer-made exam trap that marks a true statement wrong; lessons that drop the
book's own caveat ("simplified linear form", "per eye", "until the camera frame is delayed") and so overstate the fact.

## Parallel and Distributed Computing (17 Nov)

Audited 17 Nov 2026: all 21 c-dist lessons, every scene, narration and frame (sheets at 0.92 and re-rendered at 0.995; every
line cut off at 0.92 was a typing animation and renders whole at 0.995). Checker: 0 page errors, 0 cue failures, 0 text
outside the safe area on every sheet. About 90 worked numbers and model answers recomputed (Amdahl, PRAM rounds and cost,
mesh/tree/cube degree-diameter-bisection, block loads and imbalance, transpose pairs, 2×2 products, doubling scan, p-ary
search, median-of-medians, bitonic depth, Gaussian elimination, Borůvka, OpenMP block sums, Scatter/Reduce, CUDA indices,
copy timelines, NDRange ids, message cost, RPC slowdown, NTP θ/δ, Lamport and vector stamps, 12 concurrent pairs, snapshot
totals, causal delivery, Ricart–Agrawala and Suzuki–Kasami counts, OM(1), the domino rollback, quorums, semi-join bytes,
2PC counts, IaaS/PaaS bills, pre-copy rounds, elastic sizing, grid schedules, edge-cache latency). Both code samples build:
the OpenMP sum compiles with gcc -fopenmp and prints S = 500000500000; the MPI sum passes a syntax check against MPI
prototypes. All 44 exam traps checked. Scene = 0-based SC index (the Lnn.png number). No site/finder line, college name,
TODO, placeholder, caret maths or repeated non-template sentence found ("site" hits are distributed-system sites).
YouTube: pipeline.json has live: false for all six units and upload_sheet.json holds no video links, so none is published.

lesson | scene | what's wrong | severity
--- | --- | --- | ---
c-dist-u5-L3 | pa (16) | "At-most-once sends the request once and never retries, so it may lose it": that is maybe semantics. At-most-once retries with duplicate filtering, exactly what the same lesson shows in scenes 3 to 6 | wrong fact: must fix
c-dist-u2-L2 | pa (20) | two-level scan with n = 10⁶, p = 1000 "takes about 1000 + 10 ≈ 1010 steps": every block is passed twice (local scan, then add the offset), so ≈ 2n/p + log p ≈ 2010. The order O(n/p + log p) is right | wrong fact: must fix
c-dist-u3-L3 | bookfig (3, 4), calc (6) | shared-memory sum step 1: thread 0 does s[0] = s[0] + s[1] while thread 1 writes s[1] = s[2] + s[3], same step, no barrier: a read-write race on s[1] in the lesson about barriers. Use s[0] += s[2], s[1] += s[3], barrier, s[0] += s[1] | wrong fact: must fix
c-dist-u4-L1 | trap2 (10) | "Write: 8 × 5000 × 2 ms = 80 s, not 10 s" assumes every message is serialised; eight machines each sending 5000 messages in parallel add about 10 s of wall time, so the "Don't write" can be right. The serial-messages assumption is never stated | misleading: should fix
c-dist-u5-L2 | notebook (3), trap2 (8) | "Crash faults: N ≥ 2f + 1, and f + 1 rounds" mixes two models: the synchronous f + 1-round algorithm tolerates any f < N; 2f + 1 is the asynchronous/partially synchronous (Paxos, Raft) majority bound. The trap's "Write" repeats it | misleading: should fix
c-dist-u5-L1 | notebook (15, 16), trap2 (17) | Chandy–Misra–Haas probe written as (waiting, waited-on, initiator); textbooks write probe(initiator, sender, receiver) and detect deadlock on probe(i, j, i). In the textbook notation the lesson's first probe(P1, P2, P1) already reads as "deadlock" | misleading: should fix
c-dist-u1-L4 | calc (13, 14) | "Data parallel ≈ 28 × faster" compares 32 images per 80 ms against a micro-batch of 1 image per 40 ms; the on-screen question never gives the micro-batch size, and with 32-image micro-batches model parallel gives 0.8 images/ms, faster than 0.711 | misleading: should fix
c-dist-u1-L4 | pq/pa (17, 18) | "Why does data parallelism match Flynn's SIMD model?": multi-GPU data parallelism is SPMD/MIMD (each GPU runs its own instruction stream). Contradicts the u1-L1 trap "multicore is MIMD, not SIMD" | misleading: should fix
c-dist-u3-L2 | bookfig (3), calc (5, 6) vs bookfig (9), calc (11, 12) | same add<<<2, 4>>> launch: C[5] = 11 + 3 = 14 in Figure 3.3.1 and example 1, but C[5] = 13 + 3 = 16 in Figure 3.4.1 and example 2 (there A[4] = 11) | misleading: should fix
c-dist-u2-L2 | notebook (11), trap2 (13) | selection "with p = n: time Θ(log n)": the median-of-medians rounds shown each need a prefix-sum compaction (Θ(log n)) over Θ(log n) rounds, so Θ(log² n); Θ(log n) needs a different algorithm | misleading: should fix
c-dist-u2-L2 | bookfig (9), notebook (11) | "p = 4 processors" but only 3 probes, and ⌈logₚ(n + 1)⌉ steps; the usual result uses all p probes: ⌈log₍ₚ₊₁₎(n + 1)⌉. Same answer (2) here, different formula in an exam | misleading: should fix
c-dist-u6-L2 | notebook (5), pq/pa (20, 21) | "3PC: a partition still blocks it" and "neither group can decide alone": 3PC's failure under a partition is that the two sides can decide differently (unsafe), not that it blocks | misleading: should fix
c-dist-u1-L3 | notebook (10) | picture label "idle time: E ≈ 0.588": the value is efficiency, not idle time | misleading: should fix
c-dist-u2-L1 | pa (15) | "swapping the diagonal can cause a double write, or a race": one processor owns each diagonal cell, so there is no race; it is only wasted work | misleading: should fix
c-dist-u1-L1, u4-L1, u4-L4 | agenda (1) | "Chapters x to y of your book" (generator default, book2lesson.py:324) | should fix
c-dist-u2-L1 (5, 12), u3-L3 (3, 9, 14), u5-L2 (11) | calc, trap2, bookfig | spoken "the book's example", "the book's model", "Your book's figure", "Your book's timeline", "the book's run" | should fix
c-dist-u1-L4 (24), u2-L3 (25), u3-L3 (26), u4-L4 (22), u5-L3 (22) | outro | "Next time, Unit two/three/…" spoken; "NEXT UNIT, Unit N" card (generator, book2lesson.py:501) | should fix
c-dist-u2-L1 (21), u6-L4 (24) | outro | "two building blocks of this unit" spoken; "All six units" on the wrap card | cosmetic
c-dist-u1-L1, u3-L1, u4-L3 | pq (17/16, 19/18, 21/20) | "An understand question", "Question two, at the apply level", "at the analyze level" spoken | should fix
c-dist-u4-L1, u4-L2, u4-L4 | pq (19/20/15, 21/22/17, 23/24/19) | "An understand question", "Question two, apply.", "Question three, analyze." spoken (a second phrasing the old pattern misses) | should fix
all 21 | figs | "Sources the book draws on: …" on screen (generator, book2lesson.py:389) | cosmetic
all 21 | every page, pq | engine shows "UNIT n · LESSON n OF n" in the header and "QUESTION 1 · UNDERSTAND/APPLY/ANALYZE" on question cards: shown unit numbers and Bloom words, outside the narration rule | cosmetic (decide)
c-dist-u1-L3 | recap (14) | stock icons: stopwatch (Performance), red X (Amdahl's ceiling); tiny cube for Networks | cosmetic
c-dist-u4-L1 (18), u4-L4 (14) | recap | stopwatch for "Key numbers" | cosmetic
c-dist-u4-L2 | recap (19) | stopwatch for "Models" | cosmetic
c-dist-u4-L3 | recap (15) | green tick for "The test" | cosmetic
c-dist-u1-L4 (10), u2-L2 (10), u4-L1 (4), u4-L2 (9) | bookfig | figure halves drawn as a thin strip or a bare time axis, two thirds of the stage empty | cosmetic
c-dist-u6-L2 | bookfig (4) | "figure" is a text paragraph with no picture; narration says "Below the timelines" but no timeline is on screen | cosmetic
c-dist-u6-L2 (3), u4-L4 (3), u5-L2 (11) | bookfig | overlaps: the three prepare and abort arrows run into one bundle; cut S1 runs along the message arrow through "₹30 in transit"; label C2,1 touches m4's arrowhead | cosmetic
c-dist-u1-L2 | bookfig (12) | priority CRCW "highest index P7 wins"; the common convention is lowest index, so say it is a chosen priority | cosmetic
c-dist-u4-L4 | pq/pa (17 to 20) | Q2 and Q3 repeat the worked example's numbers (₹100 each, ₹30, S1/S2); practice tests nothing new | cosmetic
c-dist-u5-L3 (13), u6-L3 (13) | trap2 | the same R + W > N trap in two lessons | cosmetic
c-dist-u6-L2 | hookArt (0) | filler "Now imagine" | cosmetic

New here: a model answer that contradicts its own lesson (u5-L3 at-most-once; u1-L4 SIMD against u1-L1's trap; u3-L2's two
values of C[5]), comparisons whose result depends on an assumption never put on screen (u1-L4 micro-batch, u4-L1 serial
messages), and a second spoken Bloom form ("Question two, apply.") that a check for "at the … level" alone misses.
Generator defaults (book2lesson.py:324 "of your book", :389 "Sources the book draws on", :501 "NEXT UNIT / Unit N") are
the source of three of the text patterns.

## Blockchain (17 Nov)

Audited 17 Nov 2026: all 20 c-block lessons (482 scenes), every scene, narration and frame (sheets at 0.92 and re-rendered
at 0.995; the cut-off lines at 0.92 were typing animations and render whole at 0.995). Checker: 0 page errors, 0 cue
failures, 0 text outside the safe area on every sheet. None is on YouTube yet (pipeline.json: all draft, live false).
About 70 worked numbers and model answers recomputed (2¹²⁷ key search, SHA-256 padding to 1024 bits, 2⁶³ hashes in years,
ECC doubling of P = (5, 1) on y² = x³ + 2x + 2 over F17 and all 18 plotted points, toy ECDSA with n = 11, Base58Check
25 bytes, flooding hops, fee rates, BFT quorums for n = 7, 10, 13, Tendermint rounds, 16⁴ nonce tries, retarget × 1.1667,
PoS share 28.93%, fork 355.76 → 356, change and fee in satoshi, P2PKH stack, halving reward in BTC and rupees, UTXO
selection, 6.67 tx/s, gas and wei to ETH, GHOST weights, insurance payouts with deductible and cap, supply-chain
percentages, fridge sensor hashes, 83.33 tx/s and 3.6 GB/day): no arithmetic error. All exam traps checked; the one
whose "Don't write" is not wrong is listed below. Agendas all say "free notes". Scene = 0-based SC index (the Lnn.png
number). No site/finder line, college name, TODO, placeholder or caret maths found.

lesson | scene | what's wrong | severity
--- | --- | --- | ---
c-block-u4-L2 | notebook (3), trap2 (5), recap (16), outro (24) | "scriptSig and scriptPubKey are joined and run once"; Bitcoin has run scriptSig, then scriptPubKey on the copied stack, separately since 2010, so the trap marks the real behaviour as the wrong answer | wrong fact: must fix
c-block-u5-L4 | calc (7) | says a transaction's "return value and events" are in the receipt once mined; a receipt holds status, gas used and logs, the return value is not stored (only a call or an event gives it back) | wrong fact: must fix
c-block-u5-L3 | notebook (3) | SimpleBank code does `emit Paid(msg.sender, msg.value);` with no `event Paid(...)` declared: does not compile | wrong fact: must fix
c-block-u1-L1 | trap2 (6), pa (17) | "3 January 2009: the network" / "ran live from 3 Jan"; 3 Jan is the genesis block's timestamp, the software and block 1 came on 9 Jan 2009 | misleading: should fix
c-block-u3-L2 | bookfig (5), calc (8) | "a 40% miner cannot outrun the honest chain" said and drawn as absolute; a 40% miner wins short races often ((q/p)^z = 0.67 for one block behind); only the calc step says "for long" | misleading: should fix
c-block-u4-L2 | trap2 (15) | narration "a 51% miner can reverse or censor its own transactions": it reverses its own but censors anyone's | misleading: should fix
c-block-u2-L3 | notebook (11), recap (14) | private key is d and k is the nonce in Part 1, then "P = k × G" in Part 2; the recap shows "P = k × G" beside "Fresh k every time", so the key and the nonce look the same | misleading: should fix
c-block-u5-L2 | notebook (10), pq/pa (18, 19) | teaches "a call only reads", then the question's CALL opcode changes storage (eth_call vs CALL message call never told apart) | misleading: should fix
c-block-u5-L3 | calc (11, 12) | "the fee goes to the miner"; u5-L1 teaches base fee burned and tip to the block producer, and there are no miners since the Merge | misleading: should fix
c-block-u5-L3 | bookfig (10) | private network steps "geth init … unlock A … mine block 1"; current Geth has no PoW mining or account unlock, a private net needs --dev or a consensus client | misleading: should fix
c-block-u5-L4 | notebook (11), pq/pa (15, 16) | uncle (ommer) blocks taught in the present tense (none since the Merge, Sept 2022); "uncle rewards also discourage selfish mining", but they make selfish mining more profitable | misleading: should fix
c-block-u6-L1 | trap2 (15) | "Don't subtract the deductible before the cap. That gives 1,70,000": subtracting before the cap gives the same 1,75,000 here (only subtracting twice gives 1,70,000), and deductible first, then limit, is common practice | misleading: should fix
c-block-u4-L4 | notebook (4) | "Co-spending: one signer held both keys" stated as certain; the next scene teaches CoinJoin, which breaks exactly that heuristic | misleading: should fix
c-block-u1-L3 | notebook (4) | "Merkle root: one hash for every transaction" reads as one hash per transaction (meant: one hash covering all) | misleading: should fix
c-block-u4-L2 | recap (16) | Scripts picture shows a stack of TRUE over pubkey over sig; after OP_CHECKSIG only TRUE is left: picture contradicts the narration | misleading: should fix
c-block-u5-L2 | recap (13) | EVM picture shows the stack 5 / 3 / 2 after ADD, which leaves only [5]: picture contradicts the narration | misleading: should fix
c-block-u2-L2, u2-L3, u3-L2, u6-L3 | bookfig (u2-L2 5, 11; u2-L3 3; u3-L2 4, 12), calc (u6-L3 15) | spoken "In the book's figure", "the book's toy example"; hint "decimal units, as in the book" (must be "your free notes") | should fix
c-block-u1-L3, u2-L3, u3-L3, u4-L4, u5-L4 | outro (24, 22, 25, 23, 22) | "Next time, Unit two/three/four/five/six" spoken; "NEXT UNIT, Unit N" card | should fix
c-block-u1-L1, u1-L2, u2-L2, u3-L2, u5-L2, u6-L3 | pq (u1-L1 14/16/18; u1-L2 18/20/22; u2-L2 16/18/20; u3-L2 19/21/23; u5-L2 14/16/18; u6-L3 18/20/22) | spoken Bloom levels: "An understand question", "at the apply level", "at the analyze level", "Question two, apply", "Question three, analyze" (18 lines) | should fix
all 20 | figs (second to last) | "Sources the book draws on: …" shown | cosmetic
all 20 (engine) | every scene header | "UNIT n · LESSON x OF y" on every page (same open question as Linux) | cosmetic
all 20 (engine) | pq, pa | on-screen "QUESTION n · UNDERSTAND / APPLY / ANALYZE" label (same open question as Linux) | cosmetic
c-block-u6-L3 | outro (25) | "All six units" card: unit count on screen | cosmetic
c-block-u1-L1 | recap (13) | stock shield for "Faults" | cosmetic
c-block-u3-L2 | recap (18) | generic document block for "PoW"; calendar for "Difficulty", though the retune is every 2016 blocks, not by date | cosmetic
c-block-u6-L3 | recap (17) | stock network graph for "Platforms" | cosmetic
c-block-u5-L4 | recap (14) | label "GHOST and side chains" runs past its card | cosmetic
c-block-u2-L2 | notebook (10) | repeats the six-item list of the scene before it word for word | cosmetic
c-block-u2-L2 | bookfig (11) | curve points faint grey; label backgrounds sit off their labels | cosmetic
c-block-u2-L2 | trap2 (14) | calculator shows 38.5 while the narration says 38 | cosmetic
c-block-u2-L1 | bookfig (13) | genesis block shows "prev: none"; elsewhere it is "32 zero bytes" | cosmetic
c-block-u3-L1 | calc (6), pa (18) | hops counted 1/2/3 in the worked example but round 0/1 in the Q2 answer | cosmetic
c-block-u4-L1 | notebook (3, 6), calc (9, 11) | 1 BTC written 10,00,00,000 sat (Indian grouping) in two scenes and 100,000,000 sat in two others | cosmetic
c-block-u1-L1, u4-L1 | hookArt (0) | same hook in both (photo sent to two friends as the double-spend story) | cosmetic
c-block-u2-L1, u2-L2 | notebook (5), (9) | "don't wait up" line repeated | cosmetic
c-block-u2-L3, u4-L1 | notebook (11), (3) | "there is no forgot password button" repeated | cosmetic
c-block-u5-L2 | hookArt (0) | opens on "Imagine …" | cosmetic
c-block-u5-L3 | pq (17) | "Give Alice balance, Bob balance": reads as a machine-made sentence | cosmetic
c-block-u2-L3 | bookfig (3) | split crop leaves the figure's boxes open at the bottom | cosmetic

Not slop (checked): "unlock(s)" (Bitcoin locking and unlocking scripts), "robust", "Site 1 / Site 2" (bank branches in a
story), "bloom" (the receipt's bloom filter). Same patterns as the other subjects (book wording, unit numbers in outros,
spoken Bloom, stock recap icons, generator lines on every lesson). New here: dated facts stated as current (pre-Merge
miners, uncles and PoW geth private nets in Ethereum; the pre-2010 joined-script model in Bitcoin), recap pictures that
show a state the lesson says can't exist (stacks), a code snippet missing a declaration, one symbol (k) reused for two
things, and a trap whose wrong answer isn't what the stated mistake produces.

## Computer Graphics (17 Nov)

Audited 17 Nov 2026: all 23 c-graphics lessons (06_Deliver/cse/c-graphics), every scene, narration and frame (sheets at
0.92; the frames that looked cut off, u2-L4 L05, u4-L1 L11 and u6-L2 L11, re-rendered at 0.995: the first two were typing
animations and render whole). Checker: 0 page errors, 0 cue failures, 0 text outside the safe area on every sheet. Every
worked example and model answer recomputed (frame-buffer and data rates, dpi/ppi, Bresenham and midpoint-circle traces,
scan-line spans, RGB→CMY→HSV, every 2D/3D matrix product, window-to-viewport, Cohen–Sutherland codes and Liang–Barsky u1/u2,
Sutherland–Hodgman lists, perspective divide, cross-product plane, sphere expansion, blob field, Bezier/de Casteljau, knot
counts, Phong sum, ray–sphere roots, raw media sizes, Huffman 224 bits, MP4/DVD sizes, motion-vector bits, skew, squash
volume, tweens, morph, composite alpha, motion blur, link capacity, L1/precision/recall, jitter, segments, U and the RM
bound, camera storage, LSB/PSNR). All 47 exam traps checked. Scene = 0-based SC index (the Lnn.png number).
No filler word, site/finder line, college name, TODO, placeholder, "your book" or repeated non-template sentence found.

lesson | scene | what's wrong | severity
--- | --- | --- | ---
c-graphics-u6-L4 | bookfig (3), calc (5), trap2 (6) | says "so RM fails" and "only EDF guarantees every deadline" for 4/10, 10/40, 5/20 (U = 0.90 > 0.7798). The periods 10, 20, 40 are harmonic, so RM schedules them up to U = 1 (response times 4, 9, 36 ms, all in time); above the Liu–Layland bound the test is only inconclusive. The trap's "Don't write: U ≤ 1, so RM meets every deadline" is true for this very task set | wrong fact: must fix
c-graphics-u6-L3 | notebook (8), calc (9), recap (18) | a leaky bucket that "drains at one fixed rate" is given a burst: "largest release over 0.5 s = r × T + b = 1,008,000 bits, 2.016 Mbit/s, just above r". A fixed-rate leaky bucket releases at most r × T (1,000,000 bits); r × T + b is the token-bucket bound. Contradicts the lesson's own Q3 answer (24: a leaky bucket allows no burst) | wrong fact: must fix
c-graphics-u1-L2 | bookfig (15), calc (17) | "The vertex shader scales each corner by two hundred, so the triangle lands at (0,0), (200,0), (0,200)": the shader outputs clip coordinates (−1 to 1); the move to window pixels is the fixed viewport transform after it | misleading: should fix
c-graphics-u2-L1 | trap2 (13) | marks [1 0 0; 0 1 0; tx ty 1] as wrong ("W′ is no longer one, the point is distorted"). That is the right matrix in the row-vector convention (P′ = P·T) that many syllabus books use; say "with column vectors, P′ = T·P" | misleading: should fix
c-graphics-u3-L3 | bookfig (15) | Figure 3.8.1: the eye ray meets the sphere head-on along its normal (d = (0,0,−1) at (0,0,−4)), yet the reflected ray is drawn leaving up-left and the refracted ray bending up-right; at normal incidence both go straight (back to the eye, and straight through) | misleading: should fix
c-graphics-u5-L1 | pq (20), pa (21) | Q3 gives no data ("an equal-step line and a slow-in curve"), but the answer quotes y = x²/12 and "0.25 units from frame 1 to 2" from a graph the question never shows; also calls a slow start "slow-in" (the principle "slow in" means slowing into a pose; the lesson itself calls a slow start ease-in) | misleading: should fix
c-graphics-u5-L3 | calc (11, 12) | hint "dpi is pixels per inch" contradicts u1-L1 Q1 (dpi = printer dots, ppi = image pixels); should say ppi | misleading: should fix
c-graphics-u5-L3 | bookfig (10) | figure text "4 × 300 = 1200 × 1200 px" and "4 × 150 = 600 × 600 px": false equalities on screen | misleading: should fix
c-graphics-u5-L4 | bookfig (3) | Figure 5.7.1 colours contradict the numbers: "blue fill (0, 0, 255)" drawn pale lavender, "background (200, 100, 50)" (orange-brown) drawn pale green; no swatch of the result (160, 80, 91) | misleading: should fix
c-graphics-u6-L2 | bookfig (11) | narration "Unit six leads down to Notes", but Notes is not drawn: the arrow from Unit6 ends in empty space (Notes only appears on the next scene); still missing at 0.995 | misleading: should fix
c-graphics-u6-L3 | trap2 (10) | "Don't write: Jitter = d max − d min": peak-to-peak delay variation is a standard jitter measure; the lesson's mean |d − d̄| is one definition. Say "here jitter means …; d max − d min is the spread" | misleading: should fix
c-graphics-u1-L1, u1-L2, u2-L2, u2-L3, u4-L1, u4-L2, u4-L3, u4-L4, u6-L2, u6-L3, u6-L4 | pq (each lesson's three questions, e.g. u1-L1 17/19/21) | spoken Bloom levels: "An understand question", "Question two, apply", "at the apply level", "an analyze question" (33 lines in 11 lessons) | should fix
c-graphics-u1-L4, u2-L4, u3-L3, u4-L4, u5-L4 | outro (23, 20, 27, 25, 25) | "Next time, Unit two/three/four/five/six" spoken; "NEXT UNIT, Unit N" card (book2lesson.py writes both) | should fix
c-graphics-u4-L1, u5-L2 | outro (26, 22) | next-lesson card cut at a comma: "Multimedia hardware and software · Image" (chapter "Image, graphics and animation file formats"), "Authoring metaphors and tools · Painting" (book2lesson.py splits titles on [:;,]) | cosmetic
c-graphics-u1-L1, u3-L1, u4-L3, u6-L4 | pq/pa (19, 20), notebook/calc (14, 16), pq/pa (20, 21), bookfig/calc (3, 5) | caret maths on screen: "1 MB = 10^6 bytes" (u1-L1, u4-L3), "e^(−d²)", "e^(−4)", "Σ e^(−|p − cᵢ|²)" (u3-L1), "3(2^(1/3) − 1)", "n(2^(1/n) − 1)" (u6-L4) | cosmetic
c-graphics-u1-L1, u1-L2, u1-L4, u3-L1, u3-L2, u4-L1, u4-L2, u4-L3, u5-L2, u5-L3, u6-L3, u6-L4 | figs (second to last) | "Sources the book draws on: …" shown (the other 11 say "the notes") | cosmetic
c-graphics-u4-L4 | recap (17) | stock pictures: plain film strip for Compression (no vector or residual), pale grey CD for MPEG family, clock for Sync | cosmetic
c-graphics-u6-L4 | recap (17) | stock clock for "OS support", stock padlock for "Security" (the lesson has a CPU-share bar and LSB bits to draw) | cosmetic
c-graphics-u6-L3 | recap (18) | "Four numbers" picture is two blank rectangles, a small clock and an X | cosmetic
c-graphics-u6-L2 | recap (15) | tiny, faint pictures: two pale boxes for "Hypermedia links", three pale dots for "Two rules" | cosmetic
c-graphics-u6-L1 | recap (17) | "Key numbers" picture is a small pale bar labelled "÷ (1 + o)" while the card says "rate × (1 + o)" | cosmetic
c-graphics-u1-L3 | bookfig (9), calc (11, 12) | "seven pixels in the octant" counts (6, 5), which lies past y = x (the mirror of (5, 6)); the first octant is (0,8) to (5,6), six pixels | cosmetic
c-graphics-u4-L2, u6-L3 | bookfig (4, 4) | figure split over two scenes leaves orphans: "× 7,200 s = 1.3824 GB" with its audio label on the other half (u4-L2); dashed lines leading to a play row drawn only three scenes later (u6-L3) | cosmetic
c-graphics-u2-L4 | notebook (9) | "View matrix: eye at the origin, looking along +z" with no word that OpenGL looks along −z | cosmetic
c-graphics-u2-L2, u3-L1, u5-L2, u5-L4 | bookfig (9), bookfig (13), bookfig (9), hookArt (0) | same joke twice: "elevator" (u2-L2, u3-L1), "before lunch" (u5-L2, u5-L4) | cosmetic
all 23 (engine) | every scene header | "UNIT n · LESSON x OF y" shown on every page (decide whether the unit-number rule covers the header) | cosmetic
all 23 (engine) | pq, pa | on-screen label "QUESTION n · UNDERSTAND / APPLY / ANALYZE" (decide whether the Bloom rule covers labels) | cosmetic

Not slop (checked): "site" and "Unit6" in u6-L2 are the hypermedia example's own page names; "robust" in u6-L4 is the
watermarking term; "elevator" is a joke, not filler. YouTube: pipeline.json has live: false for all six units and every
publish field in upload_sheet.json is empty, so none of the 23 is on YouTube. Same patterns as the other subjects (book
wording, unit numbers in outros, spoken Bloom, caret maths, stock and faint recap pictures). New here: a scheduling claim
that ignores harmonic periods, a leaky bucket given the token bucket's formula, figures whose drawn geometry or colours
contradict their own numbers, next-lesson titles cut at a comma by the generator, and convention-dependent traps (row vs
column vectors, jitter definition) stated as absolute.

## Object Oriented Programming (17 Nov)

Audited 17 Nov 2026: all 23 c-oop lessons (6 units, 544 scenes, built 17 Nov; the delivered copies in
06_Deliver/cse/c-oop are byte-identical to the audited ones). Each lesson's SC array was dumped with Playwright and every
scene's narration and screen text was read. Sheets were rendered at 0.92, and at 0.995 for every frame that looked cut. All
lines that looked cut at 0.92 were typing animations and render whole at 0.995. Checker: 0 page errors, 0 cue failures and
0 text outside the safe area on every sheet. Every worked example, model answer and trap was recomputed, and the C++ outputs
were re-run with g++ (setw/setfill/setprecision, the overflow and modulo lines, the fstream trace, what() overrides).
None is on YouTube yet (pipeline.json: every unit "live": false).

c-oop-u6-L1 | bookfig (10) | narration says ios::in|ios::ate lets you "seek back and write anywhere", but in|ate opens read-only and every write fails (g++: put() after seekp sets failbit). Writing needs in|out|ate | must fix
c-oop-u6-L3 | bookfig (14) | "The hollow diamond means any number of them": the hollow diamond means aggregation, and the 0..* multiplicity means "any number" | must fix
c-oop-u2-L4, u3-L4, u5-L1, u6-L3 | agenda (1) | star "Chapters x to y of your book" | should fix
c-oop-u4-L2 | agenda (1) | star "Chapters 4.3 to 4.4 of your notes" (missing "free") | should fix
c-oop-u5-L3 | bookfig (3, 10) | spoken "Your book's figure." | should fix
c-oop-u1-L4, u2-L4, u3-L4, u4-L4, u5-L4 | outro (23, 22, 26, 20, 26) | "Next time, Unit two/three/four/five/six" spoken; "NEXT UNIT, Unit N" card | should fix
c-oop-u2-L1 | bookfig (8) | "class Topper : public Student (derived, Unit 3)" on screen | should fix
c-oop-u3-L3 | notebook (5), pa (20) | "(Unit 4)" on screen twice | should fix
c-oop-u4-L1 | bookfig (3) | "Templates · Unit 5", "Overriding (Java) · Unit 3" in the figure | should fix
c-oop-u2-L1, u2-L2, u3-L1, u3-L3, u4-L2, u6-L3 | pq (u2-L1 13/15/17; u2-L2 15/17/19; u3-L1 17/19/21; u3-L3 15/17/19; u4-L2 14/16/18; u6-L3 19/21/23) | spoken Bloom levels: "at the understand/apply/analyze level", "An understand question", "Question two, apply", "Question three, analyze" (18 lines) | should fix
c-oop-u2-L2 | trap2 (7) | narration opens "Don't write that c equals b calls the copy constructor", then says "Box c equals b … the copy constructor runs": reads as a contradiction until the last sentence | should fix
all 23 | figs (second to last) | "Sources the book draws on: …" shown | cosmetic
all 23 (engine) | every scene header | "UNIT n · LESSON x OF y" on every page (same open question as Linux) | cosmetic
all 23 (engine) | pq, pa | on-screen "QUESTION n · UNDERSTAND / APPLY / ANALYZE" label (same open question as Linux) | cosmetic
c-oop-u1-L3 | figs (22) | note "(control structures and pointers in the same order as this unit.)": unit wording and a stray full stop | cosmetic
c-oop-u5-L1 | figs (21) | note calls Balagurusamy "the usual Indian text": regional claim | cosmetic
c-oop-u3-L4 | recap (18) | "Has-a" picture draws a plain line and a filled diamond, but the card text is "Hollow ◇ … Filled ◆": no hollow diamond drawn | cosmetic
c-oop-u4-L3 | bookfig (4) | the "p->area(): follow p …" callout runs past the bottom of its panel (still cut at 0.995) | cosmetic
c-oop-u1-L2 | pq, pa (20, 21) | "IRCTC booking" on screen: a real organisation's name (the voice says "train booking") | cosmetic
c-oop-u6-L1 | hookArt (0) | ends "Let's take control." | cosmetic

Not slop (checked): "super" (the Java keyword, 60 hits), "just" and "really" in ordinary use, "bits"; Chennai, Delhi, Pune
and Agra (city names in worked examples, not colleges); "null" and "undefined behaviour" (C++ terms); the one caret
(u1-L2 scene 13 "^ 11" is the XOR operator, and the result is right). None of the listed filler words appear (delve,
journey, unlock, crucial, essentially, imagine, amazing). No site or finder line, no TODO or placeholder, no college names.
No sentence repeats across lessons beyond the template lines ("See you there", the agenda count line, "Your free notes
are linked …"). Facts: every number, output, truth claim and trap checks out apart from the two must-fix lines above.
No stock recap icons (shield, refresh arrow, stopwatch, up arrow) and no tiny or faint pictures. Patterns shared with the
other subjects: book wording, unit numbers in outros and cross-references, spoken Bloom levels, and the generator's
"Sources the book draws on" line. New here: unit numbers inside figures and on-screen cross-references ("(Unit 4)"),
and a narration sentence that names the wrong UML symbol for a multiplicity.

## Digital Logic Design (17 Nov)

Audited 17 Nov 2026: all 22 c-digital lessons (518 scenes), every scene, narration and frame (sheets at 0.92 and re-rendered
at 0.995; the cut-off lines at 0.92 in u2-L1 sc4 and u2-L4 sc9 were typing animations and render whole at 0.995). Checker:
0 page errors, 0 cue failures, 0 text outside the safe area on every sheet. None is on YouTube yet (videos.c-digital-uN.json:
every "video" field empty). Every number, base conversion, complement, IEEE 754 encoding, truth table, K-map, QM chart, adder,
CLA, BCD adder, comparator, MUX table, FSM table, counter sequence, flip-flop conversion, memory sizing, LUT, CMOS power,
fan-out, noise margin, DAC/ADC and SAR value was recomputed (mostly in Python); the Verilog was traced by hand (no simulator
installed). Two wrong facts survived.

c-digital-u2-L3 | notebook (6) | SOP B′D′ + B′C′ + A′C′D called "8 literals"; it has 7 (2 + 2 + 3); the POS map caption repeats "6 literals, against 8" (from book 2.5) | wrong fact: must fix
c-digital-u3-L2 | trap2 (11) | dropping K "makes 9 + 9 read digit two with a carry: twelve" and the display shows 12; without K, C = 0 and the second adder's carry-out is unused, so it reads 02 with no carry | wrong fact: must fix
c-digital-u2-L1 | notebook (11) | "the complement of G": G = A(B′C + BC′) is never shown before G′ = A′ + BC + B′C′ | misleading: should fix
c-digital-u2-L2 | notebook (5) | prime-detector braces span rows 4–6 for AC′ and 5–7 for AC, so each covers a row its term doesn't (AC′ is rows 4, 6; AC is rows 5, 7): picture contradicts the narration | misleading: should fix
c-digital-u4-L1 | notebook (5) | text says "Z = Q" but the table's Z column copies Q⁺ (1, 0, 0, 1), not the present-state Q column (0, 1, 0, 0) | misleading: should fix
c-digital-u4-L3 | calc (6) | "On a warm day, dt is seven": heat raises gate delay, it doesn't lower it (same wording in book 4.5) | misleading: should fix
c-digital-u5-L4 | pq/pa (15, 16) | Q2 says the table "has rows 00 and 11 only", then lists rows 01 and 10 | misleading: should fix
c-digital-u6-L2 | calc (13, 14) | question board lists only the currents; the 11 ns gate delay, 15 ns clock-to-Q and 20 ns setup used later appear from nowhere (the book gives them) | misleading: should fix
c-digital-u6-L3 | bookfig (9) | R-2R figure has no bit switches, no op-amp + input and no Rf, while the narration says each bit switch ties its leg to the reference and the figure shows V_out = −I·R_f (book fig 6.7.1 also lacks Rf) | misleading: should fix
c-digital-u2-L1, u2-L2, u3-L3, u4-L1, u4-L2, u5-L1, u5-L3, u6-L2 | agenda (1); bookfig (u3-L3 3, u5-L3 3) | "Chapters x to y of your book" on the agenda; spoken "the figure from your book", "Your book's Mealy detector" (must be "your free notes") | misleading: should fix
c-digital-u1-L1, u1-L2, u3-L1 | pq (u1-L1 15/17/19; u1-L2 17/19/21; u3-L1 15/17/19) | spoken Bloom levels: "An understand / apply / analyze question", "Question two, at the apply level", "Question three, analyze" (9 lines) | should fix
c-digital-u1-L3, u2-L4, u3-L4, u4-L4, u5-L4 | outro (22, 22, 25, 28, 20) | "Next time, Unit two/three/four/five/six" spoken; "NEXT UNIT, Unit N" card (book2lesson.py line 548) | should fix
c-digital-u4-L2 | part (8) | "this unit" in the narration | should fix
all 22 | figs (second to last) | "Sources the book draws on: …" shown (book2lesson.py lines 433/436); u2-L2 (20) and u2-L3 (23) notes also say "this unit" | cosmetic
all 22 (generator) | every scene header | "UNIT n · LESSON k OF K" kicker on every page (book2lesson.py line 358) | cosmetic
all 22 (engine) | pq, pa | on-screen "QUESTION n · UNDERSTAND / APPLY / ANALYZE" label | cosmetic
c-digital-u1-L2, u5-L1 | calc (12, 13), notebook (3) | caret maths on screen: "2^(e − 127)", "2^(m+n)" | cosmetic
c-digital-u1-L3, u3-L1, u3-L4, u4-L4, u5-L1, u5-L2, u6-L2, u6-L3 | u1-L3 10; u3-L1 8; u3-L4 3; u4-L4 5, 6, 7, 17, 18; u5-L1 5; u5-L2 4, 5, 6, 11, 13; u6-L2 3, 4, 11, 12; u6-L3 9, 10 | underscore subscripts on screen (t_cq, f_max, V_out, D_A, C_in, d_min, NM_H …) instead of real subscripts | cosmetic
c-digital-u5-L2 | recap (13) | stock icons: network graph for "Design", refresh arrows for "Reduction", stopwatch for "Timing" | cosmetic
c-digital-u2-L3 | recap (16) | plain green check mark for "The cover" | cosmetic
c-digital-u1-L2 | recap (16) | tiny 4-bit boxes and a faint float bar; "SUBTRACT BY ADDING" tab runs past its card into the IEEE tab (confirmed at 0.995) | cosmetic
c-digital-u2-L2 | recap (13) | truth-table picture too small to read | cosmetic
c-digital-u6-L1 | recap (17) | bare decoder lines and small AND/OR boxes: faint, says little | cosmetic
c-digital-u3-L2 | bookfig (8) | Z wire runs through the "adds 0 C C 0" label (confirmed at 0.995) | cosmetic
c-digital-u4-L3 | hookArt (0) | opens on "Imagine …" | cosmetic
c-digital-u3-L3 | outro (22) | narration promises "decoders, encoders and priority encoders"; the next card says "Decoders · Code converters and seven-segment" | cosmetic
c-digital-u5-L3 | outro (22) | narration promises "flow tables, races, cycles and race-free assignment"; the next card says "Flow tables · Hazards" | cosmetic

Not slop (checked): no college names, TODO, placeholder or site/finder lines; "undefined" (u6-L2) is the TTL undefined
band; "essential" is essential prime implicants and essential hazards; no repeated sentences beyond the template lines;
"<" and "<=" in u3-L3 Q3 and the u6-L3 Verilog are real operators. Same patterns as the other subjects (book wording,
unit numbers in outros, spoken Bloom, generator lines on every lesson, stock recap icons). New here: errors carried
straight from the unit book (literal count, warm-day delay, R-2R figure without Rf), so the book needs the same fix as
the lesson; pictures that disagree with their own table (braces over the wrong rows, Z copied from the wrong column);
calc boards that hide givens used later; trap answers that don't follow from the stated mistake; outro promises that
don't match the next lesson's card; ASCII maths (^, _) on screen.

## NLP (17 Nov)

Audited 17 Nov 2026: all 27 c-nlp lessons (B.Tech/CSE/Natural Language Processing/html), every scene, narration and frame
(sheets at 0.92; u6-L1 re-rendered at 0.995 where two number-line labels sat close: they render apart). Checker: 0 page
errors, 0 cue failures, 0 text outside the safe area on every sheet. Recomputed every worked example and model answer
(edit-distance tables cat→cart and book→back, DFA traces, token/type counts, Porter step 1a, FST counts, bigram MLE,
add-one, interpolation, perplexity, Brill net gain, Viterbi trellis, MEMM softmax, CRF Z, NER and relation P/R/F1,
leftmost derivations, CNF rule counts, CYK cells and split checks, PCFG tree products, UAS/LAS, chunk P/R/F1,
shift-reduce action counts, lexicalised ratio, model checks for ∀∃/∃∀, lambda order, path and Wu-Palmer similarity,
Lesk overlaps, MFS baseline, coreference link P/R/F1, TF-IDF matrix, Naive Bayes, spam metrics, lexicon score, cosines,
vector analogy, k-means, CNN filter, scalar RNN, attention with and without mask, scaled dot-product, temperature and
top-k, BLEU-2, EM/F1, TF-IDF ranking, AP, sample/byte/frame counts, mel values, MFCC rates, WER, unit-selection cost,
accuracy/UAR, F0 declination). All 54 exam traps checked. Scene = 0-based SC index (the Lnn.png number).
No filler word, college name, TODO, placeholder or repeated non-template sentence found. "site" hits are content
(the e-mail rao@site.in, "site layout" of crawled pages); "university" is a stemming example. None of these lessons is
on YouTube (pipeline.json: every lesson "draft", live false; videos.json: 0 of 27 video links).
Checker blind spot: on-screen text drawn by each lesson's own art functions (e.g. NLt(..., 'the book’s order') in u7-L3)
is not in SC, so an SC-only check misses it; scan the art code's string literals too.

lesson | scene | what's wrong | severity
--- | --- | --- | ---
c-nlp-u3-L3 | calc (13) | UAS/LAS board: "IF ate → quickly (dobj): right head, wrong label → UAS 0.8333 · LAS 4 ÷ 6 = 0.6667". With quickly on ate every head is right, so UAS = 6/6 = 1.0 and LAS = 5/6 = 0.8333 (the narration's "change only a label, and just the labeled score falls" is right; the board is not) | wrong fact: must fix
c-nlp-u3-L1 | pq/pa (19, 20), also (17, 18) | Q3 model answer "No PP rule, no P → in" for "G above", but the lesson shows PP → P NP twice (notebook 4 "Recursion: NP → NP PP and PP → P NP", calc 12 grammar). "G above" is never shown: the last grammar on screen (calc 12) has no "saw" and puts a PP in every S, so Q2's "the girl saw the boy" is not derivable from it either | wrong fact: must fix
c-nlp-u6-L4 | bookfig (3), calc (5, 6) | Figure 6.7.1 and worked example: predicted "the cat" vs gold "cat" given EM = 0, F1 = 0.667. The standard SQuAD scorer strips articles before comparing, so this pair scores EM 1, F1 1. Say "no normalisation" or use an example without an article | misleading: should fix
c-nlp-u2-L1 | bookfig (8), calc (11, 12), trap2 (13) | Part 2 counts (N = 10, V = 6, c(the) = 4; bar chart the/cat/sat/on/mat/dog) do not match Part 1's corpus "the cat sat on the mat the cat sat" (the × 3, 9 words), which Q3 (20) uses again with c(the) = 3; reads as the same corpus | misleading: should fix
c-nlp-u4-L2 | bookfig (3) | Figure 4.3.1 (top): narration "four edges down, you reach carnivore", but the picture shows only "entity", a depth axis that stops at 3 and a "4 edges" label beside depth 2; no carnivore, no node at depth 4 | misleading: should fix
c-nlp-u4-L3 | pa (16) | co-training views given as "the words left of the target and the words right of it"; the usual two views for WSD co-training are local collocations and wider topical context | misleading: should fix
c-nlp-u2-L4 | bookfig (3) | spoken "Here is the book's figure" (must be "your free notes") | should fix
c-nlp-u4-L1 | bookfig (3), notebook (6) | spoken "The book draws two models", "Work it with the book's model" | should fix
c-nlp-u7-L4 | bookfig (4, 10) | spoken "Here is the book's picture of unit selection", "This is the book's confusion matrix" | should fix
c-nlp-u7-L3 | trap2 (7) | on-screen label "the book’s order" under the Write card (lesson art code, not in SC) | should fix
c-nlp-u1-L4 | outro (23) | "Next time, Unit two: n-gram models…" spoken; "NEXT UNIT · Unit 2" card | should fix
c-nlp-u2-L4 | outro (22) | "Next time, Unit three…" spoken; "NEXT UNIT · Unit 3" card | should fix
c-nlp-u3-L4 | outro (23) | "Next time, Unit four…" spoken; "NEXT UNIT · Unit 4" card | should fix
c-nlp-u4-L4 | outro (23) | "Next time, Unit five…" spoken; "NEXT UNIT · Unit 5" card | should fix
c-nlp-u5-L3 | outro (23) | "Next time, Unit six…" spoken; "NEXT UNIT · Unit 6" card | should fix
c-nlp-u6-L4 | outro (23) | "Next time, Unit seven…" spoken; "NEXT UNIT · Unit 7" card | should fix
c-nlp-u3-L4 | notebook (4) | cross-reference by unit number: spoken "so Unit two's taggers work unchanged"; on screen "HMM · MEMM · CRF, as in Unit 2" | should fix
c-nlp-u2-L2 | pq (16, 18, 20) | spoken Bloom levels: "Question one, understand", "Question two, apply", "Question three, analyze" | should fix
c-nlp-u2-L4 | pq (15, 17, 19) | spoken Bloom levels: "Question one, at the understand level", "Question two, apply", "Question three, analyze" | should fix
c-nlp-u3-L1 | pq (15, 17, 19) | spoken Bloom levels: "An understand question", "Question two, apply", "Question three, analyze" | should fix
26 lessons (all but u4-L1) | figs (20–26, the "For your notes" scene) | "Sources the book draws on: …" in red on screen; u4-L1 already says "Sources the notes draw on" | cosmetic
c-nlp-u2-L2 | bookfig (3), calc (5, 6, 7), trap2 (8), recap (15), pa (17, 19), figs (22) | caret maths on screen: "PP(W) = P(W)^(−1/m)", "0.1^(−1/3)", "e^0.7675", "0.01^(1/3)", "PP = 2^H" (18 places) | cosmetic
c-nlp-u1-L4 | recap (15) | stock shield on the "Two traps" card (a match adds 0; dedupe before the split) | cosmetic
c-nlp-u6-L4 | recap (15) | all three cards are generic icons (a document, list blocks, a bar chart), not the lesson's own figures (EM/F1 pair, index, AP list) | cosmetic
c-nlp-u4-L2 | recap (15) | "WordNet" card is a generic document/list icon, not a synset | cosmetic
c-nlp-u7-L4 | outro (22) | end card "THAT'S A WRAP · All seven units" counts units | cosmetic

Count: 2 must fix, 18 should fix, 6 cosmetic (26 lines). Patterns: "book" wording (26 sources lines + 4 lessons with
spoken or drawn "the book's …"), unit numbers in outros and one cross-reference (7 lessons), spoken Bloom levels
(9 lines in 3 lessons), caret maths (1 lesson, 18 places), generic recap icons (3 lessons), and two lessons whose exam
or worked example silently switches to a different grammar or corpus (u3-L1, u2-L1).

## Web Technologies and Full Stack Development (18 Nov)

Audited 18 Nov 2026: all 23 c-web lessons (04_Lessons/cse/c-web/_work/uN/out; this subject has no B.Tech/CSE folder yet),
every scene, narration and the rendered last frame of each scene (dumped at 0.995), plus lesson_sheet.py sheets at 0.92 for
all 23 (the 3 lines that looked cut on a sheet render whole at 0.995: u1-L2 (5), u6-L4 (4), u4-L3 (12)). Checker: 0 page
errors, 0 cue failures, 0 text outside the safe area on every sheet. Recomputed every worked example, model answer and trap
(DNS chain and TTL, request-rate and server counts, status-code classes, box model and border-box, hex/rgb/HSL of #FF6347,
flex grow shares with gaps, Bootstrap 80 px columns, auto-fit grid 4 × 210 px, specificity, element counts, colspan totals,
GET URLs, JS outputs ('5' == 5, x += '5', sort [1,10,9], splice/slice, var/let loops, f(5)/f(5,3), event-loop orders),
readyState/status, PHP 885 bill, "Pay: " . 885 vs + (TypeError in PHP 8), 0 == "" in PHP 8, fact(5), regex with and
without anchors, cookie 1800 s, servlet init/service/destroy counts, 405 from default doGet, JSX call counts, setCount
batching, login-form length 16, router matches, TS2322/TS2345, Angular totals, PWA cache 132 KB, Redux counts, debounce
700 ms, caret/tilde ranges, 64 KB chunks 16,384 and 8,192, mysql2 insertId/affectedRows/changedRows, Mongo
matched/modified, JWT lateness 600 s and 100 s, CI 110 s vs 1200 s). Ran the disputed snippets: jQuery 3.7.1 in Chromium
($('li').text() on Pen/Book/Bag gives "PenBookBag"; .html() gives "Pen"), the nested-p parse in Chromium (body becomes
`<p>one</p><p>two</p><p></p>`), and fs.readFile on a 2 GiB file in Node 22 (ERR_FS_FILE_TOO_LARGE). Scene = 0-based SC index
(the Lnn.png number). Sheets: no stock recap icons, no tiny or faint pictures, no overflow or overlap; every hook and recap
picture is the lesson's own. No filler word, college name, TODO, placeholder or caret maths outside code found.
No pipeline.json or videos.json exists for c-web, so none of these lessons is on YouTube.

lesson | scene | what's wrong | severity
--- | --- | --- | ---
c-web-u3-L4 | notebook (9) item 3, trap2 (12) | ".text() reads the first; .text('x') sets them all" and the trap "Write: .text() returns the first element's text only; use .each() to collect every text". Backwards: the jQuery .text() getter returns the combined text of every matched element ("PenBookBag", run in Chromium with jQuery 3.7.1); the struck-out "Don't write" line is the true one. .html(), .val() and .attr() are the getters that read only the first | wrong fact: must fix
c-web-u3-L2 | pa (23) | event-delegation model answer: "row = event.target.closest('tr'); if not null, delete that row" deletes a row on any click anywhere in the row, not only on its delete button. The check must be on the button (e.target.closest('button.delete')), then remove that button's tr | wrong fact: must fix
c-web-u5-L3 | hookArt (0), bookfig (3), calc (7), figs (22) | `Total: {{ price * qty \| currency }}` shown as "₹7,497.00". With no currency code the pipe uses DEFAULT_CURRENCY_CODE, which is USD, so it prints "$7,497.00"; needs `currency:'INR'` like the price line. The template also says price while the class field is product.price | wrong fact: must fix
c-web-u6-L3 | trap2 (12) | trap "Write: a plain object replaces the document; updateOne(filter, {marks: 88}) leaves only _id and marks". In the Node driver and mongosh, updateOne without update operators throws "Update document requires atomic operators"; replacing a document is replaceOne (only the old update() replaced) | wrong fact: must fix
c-web-u5-L4 | trap2 (8) | the rule (return a new object) is right but the picture's case is wrong: a mutating reducer doing count++ and a badge reading useSelector(s => s.count) does re-render, because the number changed. The stale case is a selector that returns the mutated object or array (s.items) | misleading: should fix
c-web-u6-L1 | bookfig (11), figs (20) | caption "The tilde locks the minor number: only 1.2.9 is allowed" and "Allowed: 2 for ^4.18.2 … and 1 for ~1.2.3 (1.2.9)": the filled 1.2.3 end (and every 1.2.x) is allowed too. The caret count includes its own lower bound 4.18.2, the tilde count leaves it out | misleading: should fix
c-web-u6-L2 | pa (24) | "4 × readFile of a 2 GB file = 4 × 2048 MB = 8 GB, out of memory": fs.readFile refuses any file over 2 GiB with ERR_FS_FILE_TOO_LARGE (checked on Node 22), so each call fails and no 8 GB is ever held. Use a 1.5 GB file or say "would try to hold" | misleading: should fix
c-web-u4-L4 | notebook (17) | Student entity shown with package-private fields, no getters or setters and a package-private constructor; Jackson finds no properties, so the 200 {"id":1,…} and 201 replies on screen cannot come from this code, and JPA wants a public or protected no-arg constructor. Add getters/setters (or a record DTO) or label it a fragment | misleading: should fix
c-web-u2-L1 | bookfig (3) | spoken "Under head: title, meta and link, dashed because they're void": title is not void (the picture is right, only meta and link are dashed) | misleading: should fix
c-web-u2-L1 | pa (25) | nested-p model answer: "the tree has two sibling paragraphs". The stray </p> makes a third, empty p (Chromium: `<p>One</p><p>Two</p><p></p>`); the picture shows two | misleading: should fix
c-web-u2-L2 | pa (18) | "the heading … gives it a place in the outline": the HTML outline algorithm was never implemented by browsers or screen readers and was removed from the spec in 2022 | misleading: should fix
c-web-u5-L1 | bookfig (3, 4), recap (16), pa (18), figs (23) | "Babel turns each JSX tag into a React.createElement call" stated as how it works now; since React 17 the default automatic runtime emits jsx()/jsxs() from react/jsx-runtime. Say "classic runtime" (Q2's createElement exercise can stay) | misleading: should fix
c-web-u5-L3 | notebook (5), pq/pa (18, 19) | *ngIf, *ngFor and trackBy taught as current Angular. Angular 17 added @if/@for (track required) and v20 (2025) deprecated *ngIf/*ngFor; name the version or teach both | misleading: should fix
c-web-u6-L4 | outro (24) | site/finder line on the end card "Find this unit in your own syllabus" with the spoken "on the University free and easy site", plus "end of unit six" and a "COURSE COMPLETE · Units 1 to 6" card | should fix
c-web-u3-L2 | figs (24) | writer's note on screen: "Sources the book draws on: … Jon Duckett, JavaScript and jQuery (both from memory; check)." | should fix
c-web-u1-L3 | calc (6), bookfig (12) | spoken "Now the book's worked example" (twice) | should fix
c-web-u2-L4 | bookfig (5, 12) | spoken "Your book's figure" | should fix
c-web-u4-L2 | bookfig (4, 11) | spoken "fact of four from your book", "Now your book's figure" | should fix
c-web-u5-L4 | bookfig (4, 12) | spoken "Your book's figure" | should fix
c-web-u2-L2, u3-L1, u3-L2, u3-L3, u6-L2, u6-L3 | agenda (1) | "Chapters x to y of your book" on the agenda card (the other 17 say "of your free notes") | should fix
c-web-u1-L3 | outro (22) | "Next time, Unit two…" spoken; "NEXT UNIT · Unit 2" card | should fix
c-web-u2-L4 | outro (24) | "Next time, Unit three…" spoken; "NEXT UNIT · Unit 3" card | should fix
c-web-u3-L4 | outro (21) | "Next time, Unit four…" spoken; "NEXT UNIT · Unit 4" card | should fix
c-web-u4-L4 | outro (27) | "Next time, Unit five…" spoken; "NEXT UNIT · Unit 5" card | should fix
c-web-u5-L4 | outro (25) | "Next time, Unit six…" spoken; "NEXT UNIT · Unit 6" card | should fix
c-web-u1-L1, u1-L3, u3-L1, u4-L2 | pq (15/17/19; u3-L1 18/20/22; u4-L2 17/19/21) | spoken Bloom levels: "An understand question", "Question two, an apply question", "Question three, an analyze question" | should fix
c-web-u2-L1, u6-L2, u6-L3 | pq (u2-L1 20/22/24; u6-L2 19/21/23; u6-L3 14/16/18) | spoken Bloom levels: "Question one, understand.", "Question two, apply.", "Question three, analyze." | should fix
c-web-u3-L2, u3-L3 | pq (u3-L2 18/20/22; u3-L3 17/19/21) | spoken Bloom levels: "at the apply level", "Question one, at the understand level" | should fix
all 23 lessons | figs (the "For your notes" scene) | "Sources the book draws on: …" on screen | cosmetic
all 23 lessons | META, kicker, pq cards (engine) | META.subject is "biotech"; kicker "UNIT n · LESSON k OF K" and "QUESTION n · UNDERSTAND/APPLY/ANALYZE" labels on every question card | cosmetic
c-web-u1-L1 | outro (22) | next-lesson card "Web browsers · HTTP and HTTPS" cut from "Web browsers, web servers and application servers" | cosmetic
c-web-u1-L2 | outro (25) | next-lesson card "Front end · Developer tools" while the narration says "front end, back end and full stack roles, and the MERN stack" | cosmetic
c-web-u1-L3 | bookfig (12) | caption "Only bytes that crossed count: 34 KB, not 46": 46 is never derived (app.css's size is not shown) | cosmetic
c-web-u2-L1, u2-L3, u6-L1 | bookfig (u2-L1 10, 16; u2-L3 3; u6-L1 3, 10); u1-L3 bookfig (3) | spoken "your notes'" / "from your notes" without "free" | cosmetic
c-web-u2-L3 | agenda (1), part, recap | title "Box model, colors and fonts" but "Colours and fonts", "Colour" on the part and recap cards | cosmetic
c-web-u3-L3, u6-L1 | pq/pa (u3-L3 19, 20; u6-L1 16, 17) | the same question twice: "console.log(1); setTimeout(…2, 0); Promise.resolve().then(…3); console.log(4)", same answer 1, 4, 3, 2; the A/D/C/B worked example is also in both | cosmetic
c-web-u1-L3, u3-L2 | hookArt (0) | same hook twice: "You tap Add to cart", cart badge 2 → 3 | cosmetic
c-web-u4-L2 | bookfig (12), trap2 (15) | "^ and $ make the whole string count": in PCRE $ also matches before a final \n (use \z or the D modifier) | cosmetic
c-web-u4-L3 | calc (13, 14) | Set-Cookie line "PHPSESSID=abc123; Max-Age=1800; HttpOnly" drops the SameSite=Lax that the flags step sets | cosmetic
c-web-u5-L1 | trap2 (6) | `<div class>` / `<label for>` imply failure; React 16+ renders them with a dev warning | cosmetic
c-web-u5-L3 | notebook (12) | "hydrateRoot adds the handlers" in an Angular lesson (React API, unnamed); "a PWA needs a service worker" to install is dated (Chrome dropped that in 2023) | cosmetic
c-web-u6-L2 | notebook (16) | "Safe (changes nothing): GET only" vs u1-L2 "GET, HEAD, OPTIONS" (only GET is among the five methods shown) | cosmetic
c-web-u6-L3 | notebook (4) | "createPool: 10 ready connections": mysql2 opens them lazily up to connectionLimit 10 | cosmetic
c-web-u6-L3, u6-L4 | figs | sources "Casciaro (streams and modules); Brown (REST APIs and deployment)" copied from u6-L2; they do not match a MySQL/MongoDB or a security/Docker lesson | cosmetic

Count: 4 must fix, 24 should fix, 16 cosmetic (44 lines). Patterns: four wrong technical facts (jQuery .text(), event
delegation, Angular currency pipe, Mongo updateOne), version-dependent behaviour stated as current (JSX runtime,
*ngIf/*ngFor, the HTML outline, PWA install), "book" wording (6 agendas, 4 lessons spoken, 23 sources lines), unit numbers
in 6 outros plus one site/finder line, spoken Bloom levels in 9 lessons, and one writer's "from memory; check" note on screen.

## Machine Learning (18 Nov)

Audited 17–18 Nov 2026: all 19 c-ml lessons (04_Lessons/cse/c-ml/_work/u1–u6/out, byte-identical to the PC copy
B.Tech/CSE/Machine Learning/html), every scene, narration and last frame (SC dump plus rendered text at 0.995; sheets
at 0.92 and again at 0.995). Checker: 0 page errors, 0 cue failures, 0 text outside the safe area on every sheet.
Recomputed every worked example and model answer: accuracy and train/test gaps, the 90%/recall-0 loan model, Find-S
and candidate elimination (S, G, version space), least squares (Sxy, Sxx, b0, b1, SSE, MSE), every gradient-descent
step and J value, sigmoid values and the decision boundary, logistic gradients, ridge/lasso values, confusion-matrix
precision/recall/F1/specificity, CV mean, entropy and information gain, ID3 split, Naive Bayes scores and posterior,
Laplace smoothing, Bayes optimal classifier, Bayes-net joint and P(S), kNN distances and weights, SVM w, b and margin,
AdaBoost ε, α and reweighting, LWR normal equations, k-means distances, centroids and SSE, single linkage, EM
responsibilities and means, PCA covariance, eigenvalues and projections, LDA S_W, S_B, w and projections, silhouettes,
fuzzy c-means memberships and centres, perceptron runs and MP units, 2–3–1 and 3–4–2 parameter counts, XOR outputs,
softmax and cross-entropy, sigmoid backprop (δ and the updated weight), momentum steps, L2 decay, vanishing-gradient
products, convolution and max-pool maps, CNN parameter counts, RNN states and gradient factors, discounted returns,
TD error, Q-learning and SARSA updates, rule precision and FOIL gain. All exam traps checked; the script found no
near-duplicate traps. Scene = 0-based SC index (the Lnn.png number).
No spoken Bloom words (every pq says "Question one/two/three"), no site/finder line, no filler, no TODO; next-lesson
cards are whole titles. None of these lessons is on YouTube (live false, not uploaded).
META.subject is "biotech" on all 19 lessons (should be the ML subject id).

lesson | scene | what's wrong | severity
--- | --- | --- | ---
c-ml-u1-L2 | notebook (4) | art (u1/out/c-ml-u1-L2.js, writer-made) shows the MAP rule as "h* = arg max P(h) over H", which picks by the prior alone; MAP is argmax_h P(D\|h) P(h) (the notes: argmax [log P(D\|h) + log P(h)]) | wrong fact: must fix
c-ml-u1-L2 | notebook (4) | design-cycle snake numbered 1 T,P,E · 2 collect · 3 prepare · 4 features · 5 deploy · 6 test once · 7 algorithm · 8 space H: row 2 is numbered backwards, so deploy comes before H, algorithm and test, against the narration and card ("data, features, H, algorithm, test, deploy") | misleading: should fix
c-ml-u1-L3 | pa (17) | Find-S "why ignore negatives": "No step rejects a negative, so its final hypothesis may cover one", and the picture shows a covered negative. The reason is the opposite: if the target is in H and the data has no noise, the most specific consistent h can never cover a negative, so negatives need no update | misleading: should fix
c-ml-u2-L2 | trap2 (7) | "Don't write: the answer is p = 0.73", but worked example (a) asks for p at x = 3, and 0.731 is exactly that answer; the trap only holds when the question asks for the class | misleading: should fix
c-ml-u3-L3 | trap2 (13) | "salary differences are about a million times bigger": the squared terms differ by about 3×10⁶ (8.1×10⁹ vs 2.7×10³); the differences themselves differ by about 1,700× | misleading: should fix
c-ml-u5-L2 | calc (6, 7) | worked example counts a 2–3–1 network (13 parameters), then runs XOR with only two hidden units h₁, h₂; the third hidden unit is never defined (same mismatch in the c-ml-u5 notes, 5.3 worked example) | misleading: should fix
c-ml-u5-L3 | trap2 (8) | "Don't write the L2 gradient as λw", but u2-L3 (notebook 9, calc 10) uses ridge ½λw², whose gradient is λw; the trap should name its λw² convention instead of calling λw wrong | misleading: should fix
c-ml-u5-L4 | calc (13), recap (15) | "Ten steps: 0.1201⁵ ≈ 0.000025" repeats the two-step factor five times; this RNN's real ten-step product (x = 1 each step) is ≈ 3.0×10⁻⁶ (the notes hedge with "ten similar steps"; the lesson does not) | misleading: should fix
c-ml-u6-L2 | bookfig (8), notebook (10) | FOIL gain "3 × [log₂(3/3) − log₂(4/8)] = 3": the binding counts (4 of 8 before, 3 of 3 after) are given on the board but never derived, and they do not follow from the family tree shown | misleading: should fix
c-ml-u6-L1 | bookfig (10) | spoken "the book's Python code" (must be "your free notes") | should fix
c-ml-u1-L3 | outro (23) | "Next time, Unit two…" spoken; "NEXT UNIT · Unit 2" card | should fix
c-ml-u2-L3 | outro (25) | "Next time, unit three…" spoken; "NEXT UNIT · Unit 3" card | should fix
c-ml-u3-L4 | outro (24) | "Next time, Unit four…" spoken; "NEXT UNIT · Unit 4" card | should fix
c-ml-u4-L3 | outro (29) | "Next time, Unit five…" spoken; "NEXT UNIT · Unit 5" card | should fix
c-ml-u5-L4 | outro (23) | "Next time, unit six…" spoken; "NEXT UNIT · Unit 6" card | should fix
c-ml-u6-L2 | outro (25) | "revise all six units" spoken; end card "All six units, with your free notes" | should fix
c-ml-u1-L1, u2-L2, u3-L3 | hookArt (0) | three spam-email hooks | should fix
c-ml-u4-L1, u4-L2, u4-L3 (and u2-L1) | hookArt (0) | shop-customer hook in three lessons in a row (u2-L1 is a shop too) | should fix
c-ml-u1-L2, u2-L3 | hookArt (0) | same joke twice: model looks great, the team celebrates ("orders cake" / "high-fives"), then it fails | should fix
all 19 lessons | META | META.subject = "biotech" | should fix
all 19 lessons | figs ("For your notes" scene) | "Sources the book draws on: …" on screen | cosmetic
c-ml-u2-L2 | notebook (4), calc (5, 6), pa (17) | caret maths: "e^(−z)", "e^(−1)", "e^(3)", "e^(−3)" | cosmetic
c-ml-u3-L4 | bookfig (4), calc (6, 7), trap2 (8) | caret maths: "e^α", "e^−α", "e^0.5493" | cosmetic
c-ml-u5-L2 | calc (12) | caret maths: "e^zᵢ" | cosmetic
c-ml-u4-L3 | 3, 6, 7, 8, 10, 16, 17, 18, 21, 24, 25, 27 | underscore subscripts outside code: S_W, S_B, μ_c, N_c, u_ij, d_ij, S_i, M_ij, μ_1 | cosmetic
c-ml-u1-L3, u3-L3, u3-L4, u4-L2 | notebook (12); calc (5, 6, 11, 12); calc (13, 14); notebook (10) | underscore subscripts: n_train, n_test; Σ_S, Σ_F, x_Q, x_i, w_i; S_x, S_xx, S_y, S_xy; W_k | cosmetic
c-ml-u5-L2, u5-L3, u5-L4 | notebook (5, 16); notebook (11); notebook (4), calc (6, 19) | code-style names in prose: a_prev, fan_in, C_in (u6-L2 route_clear is a predicate name and can stay) | cosmetic
c-ml-u1-L2, u2-L2, u2-L3, u3-L4, u4-L2, u5-L1, u5-L2, u5-L3, u5-L4, u6-L2 | recap | tiny pictures: a small icon in a circle, about 1/5 of the card | cosmetic
c-ml-u4-L3, u3-L1 | recap | Fuzzy card is a thin bar; MAP/MLE card is generic bars | cosmetic
c-ml-u3-L1, u3-L4, u6-L1, u1-L2 | bookfig (3); bookfig (3); bookfig (10); bookfig (3) | mostly empty stage: two orphan arrows on an empty card; a small table; a small figure; sparse | cosmetic
c-ml-u4-L1 | notebook (9) | sparse picture | cosmetic
c-ml-u4-L3 | bookfig (4) | caption "w joins the two class means", but the drawn w starts at the origin and passes through neither mean; the "(1, 2)" label covers the y-axis tick "2" | cosmetic
c-ml-u4-L3 | bookfig (11) | "A 0.868" label sits on the axis "0" | cosmetic
c-ml-u4-L1 | bookfig (5) | the 1,000 and 5,000 tick labels sit under the centroid markers | cosmetic
c-ml-u5-L2 | bookfig (10) | the 0.245 value overlaps its probability bar | cosmetic
c-ml-u3-L3 | bookfig (9) | the k circle crosses the "2" tick labels | cosmetic
c-ml-u2-L1 | calc (5) | b₁ = 2 is only spoken, not on the board | cosmetic
c-ml-u5-L3 | pa (19) | Q2 asks for the velocity and the weight after two steps; the board shows only w (v₂ = 0.95 is implicit) | cosmetic

Count: 1 must fix, 19 should fix, 18 cosmetic (38 lines). Patterns: one wrong formula in writer-made art (u1-L2 MAP),
traps and model answers that call a valid convention or the correct answer wrong (u2-L2, u5-L3, u1-L3), worked examples
whose givens are missing or inconsistent (u5-L2 hidden unit, u6-L2 bindings, u5-L4 ten steps), unit numbers in all
6 last-lesson outros, META.subject "biotech" everywhere, repeated spam/shop/celebration hooks (8 lessons), caret and
underscore maths (12 lessons), tiny recap pictures (10 lessons).

## Theory of Computation (18 Nov)

Audited 18 Nov 2026: all 21 c-toc lessons (B.Tech/CSE/Theory of Computation/html: u1 L1–L4, u2 L1–L4, u3 L1–L4, u4 L1–L2,
u5 L1–L3, u6 L1–L4), every scene, narration and the rendered last frame of each scene (dumped at 0.995), plus
lesson_sheet.py sheets at 0.92 for all 21 (u4-L2 re-rendered at 0.995). Checker: 0 page errors, 0 cue failures, 0 text
outside the safe area on every sheet. Recomputed every worked example, model answer and trap in code: every DFA, NFA, ε-NFA,
PDA and TM trace; every regex on its strings (0+1(01)*, 0*(10*10*)*, (0*1)*0*1 = (0+1)*1, the mobile-number regex); ECLOSE
sets, the subset construction and the minimisation passes; Arden's rule; Thompson counts (10 states, 9 ε-moves); the
product DFA and |Q_A| × |Q_B|; every pumping-lemma split; derivations, ambiguity, simplification (8 productions), CNF
(5 rules) and CYK (V[1,3] = {S}); closure constructions; PDA and DPDA runs; leftmost/rightmost parse orders; TM IDs, the
unary adder, two-tape 2n+3 and the storage machine; dovetailing step counts; PCP instances (1,2,3 = aabbab; Q2 = aba);
the diagonal tables, Rice/FIN, Hamiltonian-cycle and SPACE ⊆ TIME arguments. Each wrong fact below was also checked against
the unit book (c-toc-uN.html): the u4-L2 PDA, the u6-L1 step counts and the u1-L1 figure machine are wrong in the book too.
Scene = 0-based SC index (the Lnn.png number). Sheets: no stock recap icons (every recap picture is the lesson's own), no
tiny or faint pictures, no overflow or overlap; no filler word, no repeated hook, joke or trap, no cut next-lesson card.
pipeline.json has live: false for every unit, so none of these lessons is on YouTube.

lesson | scene | what's wrong | severity
--- | --- | --- | ---
c-toc-u4-L2 | bookfig (11, 12), notebook (13) | one-state CFG→PDA for S → aSb \| ε has both δ(q, ε, Z₀) = {(q, SZ₀)} and δ(q, ε, Z₀) = {(q, ε)} on the same state, so after a full match it can push S again and accepts (aⁿbⁿ)*: abab and abaabb are accepted (run in code). The book says the final pop is "safe because S → ε"; it is not. Start with S as the initial stack symbol, or use separate start and end states. The scene also flips stack conventions (stack top-left in one table, "bottom → top" in the next) | wrong fact: must fix
c-toc-u6-L1 | bookfig (3, 4), calc (6, 7), pa (18), figs (21) | dovetailing counts: round k runs "k steps of M, then k of M′", so D stops the moment M accepts at step 6 of round 6: 30 + 6 = 36 steps, not 42 (Q2: 12 + 4 = 16, not 20). The hint "M′ never accepts, so D never waits for it" contradicts 42. Same numbers in the book. Either say D checks only at the end of a round, or use 36 and 16 | wrong fact: must fix
c-toc-u5-L3 | bookfig (3, 4), notebook (6), pa (23) | machine "accepts strings ending in 1" with q1 as its accept state, but its run passes through q1 at move 1. Under u5-L1's definition (entering q_accept accepts and halts) it accepts 10 and 100; it also breaks the lesson's own trap (18) "never make q01 accepting: halts early". The book uses a private convention (accept on halting in q1; a final state may have outgoing moves) the lesson never states | wrong fact: must fix
c-toc-u3-L3 | bookfig (12), calc (13, 14) | pumping-lemma proof "Assume CF, with p equal to five": the book's caveat "let p be its pumping length … the same argument works for every p" is dropped, so students learn to choose p themselves (the adversary picks p) | misleading: should fix
c-toc-u1-L1 | bookfig (14), notebook (15, 16) | Figure 1.3.1 uses a machine where C loops on 0 and 1 (the "contains 01" DFA), straight after trap (12) says that machine is wrong for "ends in 01"; the lesson never says the language changed. Inherited from the book, which reuses the names A, B, C | misleading: should fix
c-toc-u2-L4 | bookfig (8) | Figure 2.9.1 counts "11 live states plus dead state d = 12" (a complete DFA) but draws no q10 → d edge on 0–9, so an 11-digit number has nowhere to go; only q0 → d on 0–5 is drawn | misleading: should fix
c-toc-u3-L4 | notebook (17) | Type 3 example S → aS \| B, B → bB \| ε breaks the strict right-linear shape A → aB \| a given in (15) and Figure 3.9.1 (unit rule S → B and an ε-rule) | misleading: should fix
c-toc-u6-L4 | notebook (3) | "More time or space decides strictly more languages" is false as stated: linear speedup gives TIME(n²) = TIME(2n²); the hierarchy theorems need constructible bounds and a log-factor (time) or strictly larger (space) gap | misleading: should fix
c-toc-u1-L2 | notebook (9) | side picture shows ECLOSE(q0) = {q0, q1, q2}, ECLOSE(q2) = {q2}, while figure (8) and worked example (10) use ECLOSE(q0) = {q0, q1}, ECLOSE(q2) = {q2, q3}: same names, different machine | misleading: should fix
c-toc-u2-L2 | bookfig (9) | "subset construction gives the two-state parity DFA" from a Thompson ε-NFA: it gives more states; minimisation is needed for two | misleading: should fix
c-toc-u6-L4 | outro (21) | "Find this unit in your own syllabus on our site." spoken | should fix
c-toc-u1-L2, u1-L3, u3-L2 | agenda (1) | "Chapters x to y of your book" on the agenda card (the other 18 say "of your free notes") | should fix
c-toc-u1-L2, u1-L3, u2-L2, u3-L4, u5-L1, u5-L2, u6-L1, u6-L2 | u1-L2 (3); u1-L3 (3, 8); u2-L2 (3, 5, 9); u3-L4 (11); u5-L1 (5, 10, also in the cue text); u5-L2 (3); u6-L1 (3, 10); u6-L2 (3, 6) | spoken "the book's figure…" / "from your book" | should fix
c-toc-u1-L4 | outro (23) | "Next time, Unit two…" spoken; "NEXT UNIT · Unit 2" card | should fix
c-toc-u2-L4 | outro (22) | "Next time, Unit three…" spoken; "NEXT UNIT · Unit 3" card | should fix
c-toc-u3-L4 | outro (27) | "Next time, Unit four…" spoken; "NEXT UNIT · Unit 4" card | should fix
c-toc-u4-L2 | outro (29) | "Next time, Unit five…" spoken; "NEXT UNIT · Unit 5" card | should fix
c-toc-u5-L3 | outro (27) | "Next time, Unit six…" spoken; "NEXT UNIT · Unit 6" card | should fix
c-toc-u3-L4 | notebook (17); bookfig (4, 13) | "not recursive (Unit 6)" on screen; section cross-references "(3.6)", "(3.5)" on screen | should fix
c-toc-u1-L3 | pq (14, 16, 18) | spoken Bloom levels: "An understand question", "Question two, apply", "Question three, analyze" | should fix
c-toc-u3-L1 | pq (17, 19, 21) | spoken Bloom levels: "An understand question", "at the apply level", "at the analyze level" | should fix
c-toc-u4-L2 | bookfig (16, 17) | Figure 4.5.1 (parse tree of id + id * id) is split across two moving pages: the first shows the top three levels without F and id, the second only the bottom subtrees, so no frame shows the whole tree with all 8 ↓ and 8 ↑ numbers | cosmetic
c-toc-u6-L4 | outro (21) | card "Unit 6 complete · all six units done" | cosmetic
c-toc-u3-L2 | figs (22) | sources line cites normal forms, PDAs and the pumping lemma; does not match a lesson on ambiguity and simplification | cosmetic
c-toc-u2-L3, u5-L2, u6-L1, u6-L2, u6-L3 | u2-L3 (10–12); u5-L2 (10–12); u6-L1 (5, 8, 10–13, 19–21); u6-L2 (5, 10, 12, 16); u6-L3 (9, 11, 12, 20) | underscore maths outside code on screen: \|Q_P\| = \|Q_A\| × \|Q_B\|, q_accept, L_u, A_TM, E_TM, EQ_TM, M_w, S_P, χ_L (use subscripts) | cosmetic
c-toc-u6-L4 | notebook (18), pa (19) | caret maths 2^(O(s)) on screen | cosmetic
c-toc-u3-L4 | notebook (13, 15) | audio only: the lexicon reads terminal "a" as "A", so "A goes to a B" is heard as A → AB | cosmetic
all 21 lessons | figs (the "For your notes" scene) | "Sources the book draws on: …" on screen | cosmetic
all 21 lessons | META, kicker, pq cards (engine) | META.subject is "biotech"; kicker "UNIT n · LESSON k OF K" and "QUESTION n · UNDERSTAND/APPLY/ANALYZE" labels on every question card | cosmetic

Count: 3 must fix, 18 should fix, 8 cosmetic (29 lines). Patterns: three wrong facts, two of them in the unit book too
(a one-state PDA that loops back to S, dovetailing counts that ignore early stopping) and one from a private TM acceptance
convention; a dropped "for every p" in a pumping proof; figures that quietly switch machines (u1-L1, u1-L2) or leave a
complete DFA incomplete (u2-L4); "book" wording (3 agendas, 8 lessons spoken, 21 sources lines), unit numbers in 5 outros
plus one site line, spoken Bloom levels in 2 lessons, and _ / ^ maths in 6 lessons.

## Software Engineering (18 Nov)

Audited 18 Nov 2026: all 23 lessons in B.Tech/CSE/Software Engineering/html (u1 L1–L3, u2–u6 L1–L4), every scene's
narration and the rendered last frame of each scene (dumped at 0.995), plus lesson_sheet.py sheets at 0.92 for all 23, with
re-renders at 0.995 for every sheet that looked cut (the four recap pills below stay cut at 0.995; the u6-L3 and u5-L2
values that looked blank render at 0.995). Checker: 0 page errors, 0 cue failures, 0 text outside the safe area on every
sheet. Recomputed every worked example, model answer and trap: basic COCOMO (10 KLOC organic E = 26.93 pm, D = 8.74 months,
3.08 staff; 5 KLOC E = 13.0, D = 6.63), CPM (14 days, slack C and E 4) and PERT (5), cyclomatic complexity (V(G) 3 and 5,
basis paths and their inputs), boundary values, loop tests, GST ₹180, availability (99.9 % = 8.76 h, 99.95 % = 4.38 h, 99.01 %,
90.9 %), MTBF 625 and 500 h, DRE, leakage and defect density, break-even 15 runs, test-plan cycles 15.8/23.8/17.9 days,
release report rates, pipeline 41/26/22 min, merge to 26 lines, incremental build 9.23×, Ansible 36/0 changes, risk
exposures, inspection rate 200 lines/h and 83.33 %, re-engineering payback 0.9375 years, QFD 60/44, DFD 12/19, feasibility
(₹3,60,000, ₹1,52,000, ₹2,08,000, 2.88 years), workshop 1080 and 77.78 %, communication paths 10/28/15/45, velocity
4 sprints, semantic versions, and UML notation (composition's filled diamond at Account, multiplicities, aggregation vs
composition): all correct except the lines below. Not slop: "book" as a verb ("book a ticket") or library books in
examples, "ticket site", "the developer's site" / "the user's site" (alpha and beta testing), "a standards book"
(Pressman's myth). No site/finder line and no college names. None of the 23 is on YouTube (pipeline.json live: false,
upload_sheet publish fields empty).

lesson | scene | what's wrong | severity
--- | --- | --- | ---
c-se-u5-L2 | notebook (11), calc (14), bookfig (15) | execution progress "executed 1140 of 1200 = 95%" counts the 60 blocked cases (900 passed + 180 failed + 60 blocked = 1140) as executed, while the same notebook says a blocked case "could not run"; executed is 1080, progress 90% (or change the counts) | wrong fact: must fix
c-se-u4-L4 | hookArt (0); bookfig (4), calc (6, 7) | hook says 10,000 users on the ticket site makes each page take 8 s; the lesson's own graph gives 2.8 s at 10,000 users (the 3 s target holds to about 10,714) | misleading: should fix
c-se-u2-L2 | pa (16) | "verification works on the code [the built system]; validation works on the document" reverses u4-L1 (11, 12, outro): verification is static review of documents and code, validation runs the product | misleading: should fix
c-se-u3-L4 | trap2 (10), pa (23) | numbering the messages on a sequence diagram is called a non-standard, mark-losing error; UML allows sequence numbers there (optional, redundant with the time axis). Only the "time axis on a collaboration diagram" half is wrong | misleading: should fix
c-se-u3-L2 | notebook (14) | "a class adapter needs multiple inheritance, so it is not possible in Java": Java does it when Target is an interface (class Adapter extends Adaptee implements Target) | misleading: should fix
c-se-u6-L3 | pa (23) | answer and board use "a ten person-week impact" ("1.2, I = 10 pw") for a risk the question gives only as exposure 1.2; P would be 0.12, never shown, and no risk in the lesson has P 0.12 | misleading: should fix
c-se-u5-L4 | calc (13), bookfig (14) | host 9 is down (unreachable) but the recap reads "11 ok, 1 failed"; Ansible's PLAY RECAP counts it as unreachable=1, failed=0 | misleading: should fix
c-se-u4-L2 | bookfig (15, 16), calc (18) | the Invoice stub returns ₹1,180 (₹1,000 plus the 18% GST just computed) and GST is charged on it again (₹212.40, total ₹1,392.40) while the narration says "the total comes out right": reads as double taxation | misleading: should fix
c-se-u2-L4 | bookfig (3) | narration "the arrows are named data flows, each carrying a noun" over a level-1 DFD whose arrows carry no names (only "confirmation"); the lesson's own trap says unnamed flows lose marks | misleading: should fix
c-se-u1-L1, u3-L1, u3-L2, u3-L3, u4-L3, u6-L3, u6-L4 | agenda (1) | "Chapters x to y of your book" on the agenda card | should fix
c-se-u2-L4, u3-L1, u4-L3, u6-L1, u6-L4 | bookfig (u2-L4 3, 10; u3-L1 3, 10; u4-L3 3; u6-L1 3, 9; u6-L4 9) | spoken "the book's …": "Here is the book's level one diagram", "In the book's hostel mess", "Here's the book's ticket site", "In the book's figure", "the book's system test", "the book's hostel mess app", "The book's figure", "The book's payroll system" (8 lines) | should fix
c-se-u1-L3, u2-L4, u3-L4, u4-L4, u5-L4 | outro (28, 22, 25, 24, 24) | "Next time, Unit two/three/four/five/six…" spoken; "NEXT UNIT · Unit N" card | should fix
c-se-u1-L1, u1-L2, u2-L2, u3-L3, u4-L1, u4-L4, u5-L2, u5-L4, u6-L2, u6-L3 | pq (three per lesson: u1-L1 18/20/22, u1-L2 16/18/20, u2-L2 15/17/19, u3-L3 18/20/22, u4-L1 20/22/24, u4-L4 17/19/21, u5-L2 19/21/23, u5-L4 17/19/21, u6-L2 19/21/23, u6-L3 18/20/22) | spoken Bloom levels: "An understand question", "Question two, apply" / "at the apply level", "Question three, analyze" (30 lines) | should fix
all 23 lessons | META | META.subject is "biotech" | should fix
all 23 lessons | figs | "Sources the book draws on: …" on screen | cosmetic: later
all 23 lessons | kicker, pq cards (engine) | kicker "UNIT n · LESSON k OF K" and "QUESTION n · UNDERSTAND/APPLY/ANALYZE" labels (open question D) | cosmetic: later
c-se-u1-L2, u4-L4, u5-L2, u5-L4, u6-L2 | agenda (1); bookfig (u1-L2 7, u2-L1 13, u3-L3 12, u5-L1 5, 10, u5-L2 7, 15, u5-L3 4, u5-L4 4, 7, 14, u6-L2 7) | "of your notes" / spoken "Your notes draw it…" without "free" | cosmetic: later
c-se-u6-L4 | outro (26) | "COURSE COMPLETE · Units 1 to 6" card | cosmetic: later
c-se-u1-L2, u3-L3, u4-L2, u4-L3 | outro (23, 25, 28, 23) | next-lesson card cut at a comma: "Waterfall, incremental, spiral · Agile"; "UML interaction diagrams · UML state chart" (3.8 also has activity, component, deployment); "System testing · Regression testing" vs narration "system testing, acceptance testing and debugging"; "Performance · Testing object-oriented" | cosmetic: later
c-se-u5-L2 | calc (13, 14), trap2 (17), pa (22) | underscore subscripts "D_pre", "D_post" on screen outside code (no caret maths in this subject) | cosmetic: later
c-se-u1-L2 | hookArt (0) | filler "a whole journey" | cosmetic: later
c-se-u3-L1, u4-L4; u5-L4, u6-L4 | hookArt (0) | repeated hooks: two "crowd on the ticket site" openers; two "the Friday release breaks production" openers; u2-L1 and u4-L4 share the "Long enough to …" joke shape | cosmetic: later
c-se-u3-L1, u5-L4, u5-L2, u2-L2, u6-L3, u4-L1, u6-L1 | recap (16, 16, 18, 14, 17, 19, 14) | stock or generic recap icons: stopwatch for "99.9 % up allows 8.76 h"; refresh arrow (Declare the state) and stopwatch (The numbers); clock (Break-even) and gauge (Metrics); refresh arrow with tick (Change control); shield and lightning (Risk management); gear and magnifier (QA vs QC); generic list and bar chart (Management spectrum, Metrics) | cosmetic: later
c-se-u4-L4, u3-L4, u5-L3 | recap (16, 17, 17) | tiny or faint recap pictures: Platforms tree (u4-L4), Interaction and Physical (u3-L4), Delivery pipeline boxes (u5-L3) | cosmetic: later
c-se-u5-L4, u6-L1, u2-L1, u5-L3 | recap (16, 14, 16, 17) | header pill overflows its card at 0.995: "DECLARE THE STATE" crosses into the next card, "Management Spectrum" runs past its card, "What, how well" clipped at the pill edge, "Continuous integration" touches the card edge | cosmetic: later
c-se-u6-L1 | recap (14) | "EV 15%" for effort variance; EV normally means earned value | cosmetic: later
c-se-u1-L3, u2-L1, u3-L3, u3-L2, u1-L2 | bookfig (u1-L3 15, 16; u2-L1 5; u3-L3 4; u3-L2 15; u1-L2 7) | split or thin figures: failure-cause boxes cut at the bottom edge (u1-L3 15) and orphaned on a mostly empty stage (16); one box on an empty stage (u2-L1 5); thin strip with cut card tops (u3-L3 4); facade arrow points to nothing (u3-L2 15); deploy box "10" squeezed with its label outside (u1-L2 7) | cosmetic: later
c-se-u3-L3 | pa (23) | eight same-looking buttons called a consistency break; it is a missing visual hierarchy (the buttons are consistent) | cosmetic: later
c-se-u4-L1 | trap2 (9) | "wrong interest at run time" while the example is a withdrawal check (amt < bal) | cosmetic: later
c-se-u6-L2 | bookfig (8) | "26.9 × ₹80,000 = ₹21,54,240": 26.9 × 80,000 = 21,52,000; 21,54,240 uses the unrounded 26.928 | cosmetic: later
c-se-u5-L4 | pa (20) | board label "Link and package = 160 s" is the total (3 × 45 s… = 160 s), not link and package | cosmetic: later
c-se-u4-L1 | pa (25) | chapter reference "new inputs (4.4)" on screen | cosmetic: later
c-se-u3-L1 | bookfig (3) | "up: 99.9 % of 365 × 24 = 8760 h" reads as if uptime were 8760 h | cosmetic: later

Count: 1 must fix, 13 should fix (8 misleading facts, 5 template lines), 21 cosmetic (35 lines). Patterns: one wrong number
(blocked cases counted as executed), contradictions inside a lesson or between lessons (u4-L4 hook vs its graph, u2-L2 vs
u4-L1 on verification and validation, u2-L4 narration vs its own DFD), dated or overstated rules (sequence numbers, Java
class adapter), "book" wording (7 agendas, 8 spoken lines in 5 lessons, 23 sources lines), unit numbers in 5 outros, spoken
Bloom levels in 10 lessons (30 lines), and recap pills too long for their cards.

## Signals and Systems fact review (Nov 2026)

Audited 21 Nov 2026: all 18 lessons on the branches lesson/ec-signals-u1-L1 … u6-L3 (u1 L1–L4, u4 L1–L2, u2, u3, u5, u6 L1–L3), every
scene's narration and on-screen text against the library books books/ece/ec-signals/ec-signals-u1..u6.html on main, and
each lesson's lesson_sheet.py sheet once. Recomputed in python every worked example, model answer, trap, picture number and
recap number: Fourier series (c₁₂ = 4/π, 81 % power share, truncation error 1.190), RC step (y(1) = 0.632, y(2) = 0.865,
10–90 % in 2.2τ), |X(2)| = 0.354, 1/52, bandwidth B = 18.94 rad/s, Butterworth orders N = 12 and N = 3 with 34.1 dB,
sinc(0.425) = 0.728, SQNR 19.82 dB, 1 + 3.706⁶ = 2591, DFTs [3, 1.71 − j1.71, …] and [10, −2+2j, −2, −2−2j], circular
[5, 3, 5, 7] against linear [1, 3, 5, 7, 4] convolution, partial fractions A = −1/3, B = 4/3, plus the convolutions,
Euler steps, Laplace and z ROCs and sampling rates: all correct. Every pq shows its givens; no college, unit, chapter or
lesson numbers. No book errors beyond the two already fixed on main (u1 Q3 model answer 9c725a3, u5 2591), so no book
fixes. Fixed lessons rebuilt with --revoice (u3-L3, u5-L1, u6-L1) or --reuse (u5-L3); each --check OK, cuecheck 0 late
cues, sheet 0 page errors, 0 cue failures, 0 text outside the safe area, play-through OK.

lesson | scene | what's wrong | severity
--- | --- | --- | ---
ec-signals-u1-L1 | pa (Q3) | "3 cos(0.25πn) has no continuous parent": false (it samples 3 cos(0.25πt) at t = n); fixed before this review, lesson 59b639a, book 9c725a3 | wrong fact: fixed
ec-signals-u3-L3 | notebook (5) | "Paley–Wiener forbids a band of exact zeros" drops "causal", right after the ideal (noncausal) filter that has one; now "no causal filter can have a band of exact zeros" | misleading: fixed 4a64e41
ec-signals-u6-L1 | notebook (12) | "It exists when Σ\|x[n]\| is finite" states the sufficient condition as if it were the rule; the book says sufficient, not necessary; now "enough, though not required" | should fix: fixed 8c93284
ec-signals-u5-L1 | hookArt (0) | "The phone keeps 8000 numbers a second": dated (HD voice samples at 16 kHz); now "A classic phone line" | should fix: fixed d6fb762
ec-signals-u5-L3 | notebook (5), panel 4 | "Σ\|h[n]\| = 2 ✓" unlabeled, right after a panel with h = [1, 2] (sum 3); panel now labeled h[n] = (0.5)ⁿu[n] (drawing only, voice kept) | cosmetic: fixed e3761b6
ec-signals-u1-L3 | calc (6, 7) | hint "u(t) = 1 for t > 0" while the book takes u(0) = 1 | cosmetic: later
ec-signals-u2-L3 | notebook (4) | "a step rises 10–90 % in 2.2τ" said generally; true for a first-order (RC) system, which is the page's example | cosmetic: later
ec-signals-u3-L3 | bookfig (5) | figure fills 43 % of the stage (the sheet's own warning) | cosmetic: later

Count: 0 must fix found (1 wrong fact already fixed before the review), 1 misleading fact and 2 should-fix lines fixed, 1
cosmetic fixed, 3 cosmetic left. Clean: u1-L2, u1-L4, u2-L1, u2-L2, u3-L1, u3-L2, u4-L1, u4-L2, u5-L2, u6-L2, u6-L3 (12, with u1-L1 clean after its fix).
Patterns: a condition dropped from a theorem (causal) or a sufficient condition stated as "when", and one dated
everyday fact in a hook.

## VLSI Design fact review (Nov 2026)

Audited 21 Nov 2026: all 24 lessons on the branches lesson/ec-vlsi-u1-L1 … u6-L3 (u1 L1–L3, u2 L1–L4, u3 L1–L5, u4 L1–L5,
u5 L1–L4, u6 L1–L3), every scene's narration and on-screen text against the library books
books/ece/ec-vlsi/ec-vlsi-u1..u6.html on main, and each lesson's lesson_sheet.py sheet once. Recomputed in python every
worked example, model answer, trap, picture number and recap number: MOS charge and threshold budgets (VT0 = 0.036 V,
γ = 0.21 √V, body-effect iteration to 1.098 V), square-law and velocity-saturated currents (0.86 mA against 3.44 mA),
constant-field scaling (6.25 → 1.56 µW, density unchanged), subthreshold 17.8× per 100 mV, FinFET Weff = 70 nm, drive-in
junction at 2.5 diffusion lengths, Y = e^(−AD) = 61 %, γ 0.053 vs 0.53 √V, inverter VM 1.65/1.41 V and margins, logical
effort D = 17.2τ, Elmore 280/130 ps, power crossover 1.11 MHz, adder and Booth recodings, Wallace column heights, refresh
15.625 µs, ±60 mV charge sharing, predecode 2368 vs 10240 inputs, scan test times, NRE break-evens 3,077 / 64,000 /
12 lakh, all Verilog evaluations (53, 59/−5, $signed >>> 2 = 1110, == with x), LUT/ROM/PLA/PAL counts, HPWL 21 → 13,
memory-map ends, DPM 5254/1053, NAND fault collapsing, D-algorithm test 110, JTAG 94 TCK, LFSR period 15, MISR aliasing,
March C− 10n, wafer-sort ₹89.50, TAM 45.4 %, DNL/INL ±0.4: all correct. The two swapped questions (u4-L3, u5-L3) are
the book's own check-yourself questions with their givens. No college names, unit, chapter or lesson numbers. Book fixes
on main cec5f69 (check_book.py --render OK on u1, u2, u3): u2 2.4 worked example 2qεSi·NA = 3.33×10⁻¹⁶ (was 3.31);
u3 3.4 "Here D is the path delay" (was d); u1 Figure 1.6.1 "10 V/µm in both" moved clear of "field VDD/L" (the u1-L3
bookfig already had it clear); u1 1.8 and u2 2.4 "only a few universities teach" reworded to "not every syllabus covers".
Fixed lessons rebuilt with --revoice; each --check OK, cuecheck 0 late cues, sheet 0 page errors, 0 cue failures, 0 text
outside the safe area, play-through OK.

lesson | scene | what's wrong | severity
--- | --- | --- | ---
ec-vlsi-u2-L3 | pa (Q3), line 2 | "area and yield: each NPN with its isolation takes more silicon" is not in the chapter; now "cycle time and yield: every extra step lengthens the run and adds defects", as the chapter says, picture redrawn | must fix: fixed 42e50bc
ec-vlsi-u6-L3 | pq/pa (Q2) | asks for the MATS+ length, but MATS+ is never taught and appeared only in the hint; the question card and narration now give ⇕(w0); ⇑(r0, w1); ⇓(r1, w0) | must fix: fixed 1aea589
ec-vlsi-u2-L1 | hookArt (0) | "Every transistor in your phone sits on silicon dioxide": dated (phone chips use high-k gate stacks, the notes' own beyond-the-syllabus section); now "In a classic CMOS process" | should fix: fixed 259db06
ec-vlsi-u2-L2 | hookArt (0) | "each mask adds one layer" contradicts the notes' own trap that mask count is not layer count; now "each mask patterns one step" | should fix: fixed 7d8c438
ec-vlsi-u2-L3 | recap (17) | "about 10× the gm" drops "at the same current" and the book's 4–10× range | cosmetic: later
ec-vlsi-u3-L1 | hookArt (0) | "billions of inverters on one chip": loose (billions of transistors) | cosmetic: later
ec-vlsi-u6-L3 | bookfig (11) | figure fills 42 % of the stage (the sheet's own warning) | cosmetic: later

Count: 2 must fix (both known from the writers) and 2 should-fix hooks fixed, 3 cosmetic left; 5 book lines fixed on
main. Clean: u1-L1, u1-L2, u1-L3, u2-L4, u3-L2, u3-L3, u3-L4, u3-L5, u4-L1 … u4-L5, u5-L1 … u5-L4, u6-L1, u6-L2 (19, plus
u3-L1 with one cosmetic line). Patterns: a model-answer point added beyond the chapter, an exam question that leans on a
hint for its givens, and hooks that date or overstate an everyday fact.

## Machine Design fact review (Nov 2026)

Audited 21 Nov 2026: all 22 lessons on the branches lesson/me-design-u1-L1 … u7-L3 (u1 L1–L3, u2 L1–L2, u3 L1–L3,
u4 L1–L5, u5 L1–L4, u6 L1–L2, u7 L1–L3), every scene's narration and on-screen text against the library books
books/mech/me-design/me-design-u1..u7.html on main, and each lesson's lesson_sheet.py sheet once. Recomputed in python every
worked example, model answer, trap, picture number and recap number: tie-rod sizing 160/83.3/241.5 mm² and the three
masses and costs, H7/g6 limits and fits, curved-beam Rn and the 36 % inner-fibre rise, principal stresses and the five
failure theories, Marin factors, Goodman/Soderberg lines and the impact factor 113 → 20.7 (180 → 33 MPa), shaft
diameters under combined loads, key and spline stresses, clutch torques (n = 2, uniform wear), band and block brakes,
connecting-rod Rankine design (t = 7.37 mm, Pcr 223 860 N), eccentric bolted and welded brackets, knuckle and cotter
joints, power-screw torque and efficiency, spring index, Wahl factor, deflection and the 3.7 mm gap, concentric and leaf
springs, flywheel energy and rim size, Sommerfeld numbers, e and h₀, Petroff friction, bearing selection (Creq 54 980 N,
P = 6134 N, s₀ = 6.3), belt and chain power, wire-rope stresses, Lewis and Buckingham checks (10 896 / 6 912 / 11 090 N
against 10 737 N), helical and bevel gear forces and epicyclic train ratios: correct apart from the rows below. Every
exam question shows its givens. No college names, unit, chapter or lesson numbers. Book fixes on main 6544046
(check_book.py --render OK on u1, u3, u4, u5, u7): the four errors the writers had reported (u3 3.6 Rankine constant
456 670 in both places and the Apply answer's k² as (419/132) × 64 = 203.2 mm²; u4 Figure 4.6.1 gap 3.7 mm; u5 Figure
5.7.1 "req" subscript back on its line; u7 Figure 7.3.1 failing 6 912 N wear bar in the warning colour, not pass green),
plus u5 5.4 Understand answer rewritten on sensitivity (as in the lesson) and u1 1.2 worked example "about two-fifths
of its cost". Fixed lessons rebuilt (--revoice where a line changed, --reuse for drawing-only fixes); each --check OK,
cuecheck 0 late cues, sheet 0 page errors, 0 cue failures, 0 text outside the safe area, play-through OK.

lesson | scene | what's wrong | severity
--- | --- | --- | ---
me-design-u3-L3 | outro (25) | "Next time, knuckle and cotter joints" and the next card skip a lesson: the next lesson opens with threaded fasteners and bolted joints under eccentric loading; say line and card corrected | must fix: fixed d506e9a
me-design-u5-L2 | pa (Q1, 17) | the model answer argued from size ("r/c ≈ 500 squared: 2.5 × 10⁵, while μn/p is of order 10⁻⁷"), which does not explain why a change in r/c matters more; now S ∝ (r/c)² against μ¹n¹, so 10 % less clearance gives ×1.23 against ×1.10; the book's 5.4 answer had the same flaw and is fixed | must fix: fixed 709c000
me-design-u6-L2 | whole lesson (hook, 0) | 881 narration words, over the 880 cap; "How do you size them both?" now "How do you size both?" (880) | must fix: fixed 0c6ac60
me-design-u2-L2 | trap2 (19), wrong-card picture | label "thicker, stiffer rod = less stress?": a thicker rod does lower impact stress (by √A), so the wrong idea was drawn as partly right; now "stiffer rod", as the book's "stronger, stiffer" | should fix: fixed 3054ed3
me-design-u1-L1 | figs (26) | "alloy steel is almost as light at about a third of its cost": ₹39.2 against ₹97.8 is 0.40, two-fifths; card and book worked example fixed | should fix: fixed cd48b31
me-design-u5-L4 | bookfig (4), calc (7) | life of B (55 300/6134)³ = 732.7 million rev and 10 177 h, shown as 732.6 and 10 175 (book the same) | cosmetic: later
me-design-u2-L1 | hookArt (0) | shafts crack "at the step, never politely in the middle": overstates (keyways and mid-span notches crack too) | cosmetic: later
me-design-u3-L3 | hookArt (0) | a motorcycle beside the "31.4 kN peak" rod force, which is the worked example's 100 mm-bore engine, not a motorcycle's | cosmetic: later

Count: 3 must fix and 2 should fix, all fixed; 3 cosmetic left; 7 book lines fixed on main (4 known from the writers).
Clean: u1-L2, u1-L3, u2-L1, u3-L1, u3-L2, u4-L1 … u4-L5, u5-L1, u5-L3, u5-L4, u6-L1, u7-L1, u7-L2, u7-L3 (17, two with
one cosmetic line). Patterns: an outro that names the topic after next (the same next card as the lesson after
it), a "why" answer that argues from magnitude instead of sensitivity, a word count left one over the cap, a
trap picture whose wrong idea is half true, and a ratio rounded to the wrong simple fraction.

## Internal Combustion Engines fact review (Nov 2026)

Audited 21 Nov 2026: all 25 lessons on the branches lesson/me-ic-u1-L1 … u6-L5 (u1 L1–L4, u2 L1–L5, u3 L1–L4, u4 L1–L3,
u5 L1–L4, u6 L1–L5), every scene's narration and on-screen text against the library books
books/mech/me-ic/me-ic-u1..u6.html on main, and each lesson's lesson_sheet.py sheet once. Recomputed in python every
worked example, model answer, trap, picture number and recap number: Otto 8^0.4 = 2.297 and 689.2 K, valve overlap
1.11 ms, spark advance 22°/31°/58° for 36°/45°/72° spark to peak, nozzle penetration 0.84, E20 2.79 MJ/kg of mixture,
COVimep, delay 10.8° and 17.3 mg, flame 14.4° against delay 17.3°, S/V 2.06 cm⁻¹, thermosyphon 80 Pa and 120.4 °C,
FP 7.54 kW and ηm 74.9 %, Willans FP 3.75 kW and ηmech 84.2/57.1 %, density correction 34.27 kW, Otto ratio 1.039,
NOx 0.078 g/km (30 % over), CO₂ 0.0701/0.0549 kg/MJ (22 % less), CNG 504 MJ = 15.5 L petrol, dual fuel 75 %/75.6 %/72.5 %
and 33.9/33.0 %, λ 1.39, pumping 1375/250 W (7.5 %), coating ΔT 250/33 K, τ900/τ950 = 2.40, τ900/τ930 = 1.71, PRF 80/90,
flame 40 m/s at 0.9°: all correct. No college names, unit, chapter or lesson numbers. Book fixes 98850bb on
claude/project-thread-f4sac2 for main (check_book.py --render OK on u1 … u6, run with the preinstalled Chromium):
u1 1.7 trap reworded so "80.4" is named as the flat-written error, Figure 1.3.1 crankcase wall broken at the inlet port;
u2 Figures 2.2.1 and 2.11.1 stroke-dasharray:True → 6 4, Figure 2.11.1 "72°: impossible advance" → "72° from spark to
peak" (spark 58° is already drawn), 2.7 Remember answer now 3 to 10 holes and pintle for indirect-injection chambers;
u3 E20 "about 8 %" → 9 % (14.7 ÷ 13.5), 3.7 answer 45 %/29 % → 44 %/28 % and "halves" → "nearly halves", Figure 3.1.1
afterburning label clear of the C label and motoring label inside the box, Figure 3.4.1 knock label and arrow on the
ringing trace and pre-ignition label clear of the spark line; u4 4.2 "only a few universities" removed and the cap
paragraph's broken last sentence finished, Figure 4.3.1 note now "motoring torque 24 N·m; firing-test IP 30 kW", 4.7
"interfere; Lightweight" → full stop; u5 5.3 repeated "to 13.5" removed, 5.5 two "only a few universities" removed,
5.6 drop now (1 − 0.8569) × 100 = 14.31 %, 5.7 9.5^0.4 = 2.4609, 5.1 Analyze answer's weaker mixture now said of the
diesel (throttled petrol loses to pumping); u6 6.4 NDIR straight-line guess 6.6 % high, Figure 6.3.1 "200 kW" removed,
6.6 504 MJ and 11.45 kg, 6.8/6.9/6.10 brand names (Honda CVCC, Texaco TCCS, Ford PROCO, Mazda SPCCI) reworded as generic
types (glossary "CVCC" → "Divided-chamber engine"), 6.8 second "Worked example 2" → 3, Figure 6.10.1 mirror redrawn "\".
Already right in the HTML: 2.7 Apply answer superscripts (2<sup>0.25</sup>, Δp<sup>0.25</sup>), the u6 glossary TWC entry
(λ = 1), 6.3 rounding 0.147/0.853 and the Willans caption "worked example 2". Fixed lessons rebuilt with --revoice;
each --check OK, cuecheck 0 late cues, sheet 0 page errors, 0 cue failures, play-through OK.

lesson | scene | what's wrong | severity
--- | --- | --- | ---
me-ic-u4-L1 | pq/pa (Q3) | the answer uses 35 °C air, 160 °C fins and 55 °C shed air, which the question never gave (they come from the book's fin example, not in this lesson); the question card and narration now give them, and the picture's "duct outside air in" label moved inside the panel | must fix: fixed c889d8b
me-ic-u4-L1 | bookfig (16) | "motoring test at 3000 rev/min: indicated power 30 kW": the IP comes from the firing test; now "motoring torque 24 N·m; firing-test IP 30 kW" (same error in the book) | must fix: fixed c889d8b
me-ic-u2-L5 | bookfig (16) | "72°: impossible advance" reads as a 72° advance; the advance is 58°; now "72° from spark to peak" (same error in the book) | must fix: fixed 328756c
me-ic-u6-L2 | bookfig (3) | the EGR loop shows "200 kW", a figure of the SCR example (same error in the book) | must fix: fixed 1869d61
me-ic-u6-L5 | outro (22) | next card "Next lesson: Engine performance parameters and efficiencies" on the subject's last lesson; now "Revise from the start: History and classification of IC engines", as ec-signals-u6-L3 | must fix: fixed 8489c8a
me-ic-u5-L1 | pa (Q3), line 3 | "light load also means a weaker mixture" holds for the diesel, not a throttled petrol engine; now "In a diesel, like this one", picture label too (book line fixed) | should fix: fixed b341777
me-ic-u6-L1 | outro (23) | "every limit is grams per kilowatt hour": cars are limited in g/km; now "every limit comes with its unit and its test", card "g/km OR g/kWh, PER ITS TEST" | should fix: fixed acde05e
me-ic-u1-L3 | hookArt (0) | swapped plug leads: "the engine will not start" is not in the chapter and overstates it (two cylinders still fire); now "the engine shakes and stumbles" | should fix: fixed 7ab86a2
me-ic-u1-L2 | bookfig | Figure 1.3.1 copy draws the crankcase wall unbroken across the inlet port (same error in the book) | should fix: fixed f0d3f5d
me-ic-u3-L1 | notebook | "the lag is chemistry": the book says chemical and physical | cosmetic: later
me-ic-u3-L3 | hookArt (0) | "a petrol car knocks" where the chapter says may knock | cosmetic: later
me-ic-u3-L2 / u5-L4 | notebook | COV stability limit 10 % in one, 5 % in the other; both conventions exist and no answer changes | cosmetic: later
me-ic-u5-L2 | pa (Q3) | the illustration 31.3 → 28.2 comes from the worked example, not the question | cosmetic: later
me-ic-u4-L2 | whole lesson | 884 narration words, just over the 880 aim; not rebuilt | cosmetic: later

Count: 5 must fix (3 known from the brief, 2 new in u4-L1) and 4 should-fix fixed in 8 lessons, 5 cosmetic left; about
30 book lines fixed. Clean: u1-L1, u1-L4, u2-L1 … u2-L4, u3-L4, u4-L3, u5-L3, u6-L3, u6-L4 (11), plus u3-L1, u3-L2, u3-L3,
u4-L2, u5-L2, u5-L4 with one cosmetic line each. Patterns: bookfig scenes copy the book's figure errors verbatim (four
of the five must-fix items were book errors), an exam question that leans on a worked example the lesson never showed,
and outro and hook lines that state a rule more broadly than the chapter does.

## Automotive Electrical and Electronics fact review (Nov 2026)

Audited 21 Nov 2026: all 25 lessons on the branches lesson/au-elec-u1-L1 … u6-L5 (u1 L1–L4, u2 L1–L4, u3 L1–L6,
u4 L1–L3, u5 L1–L3, u6 L1–L5), every scene's narration and on-screen text against the library books
books/auto/au-elec/au-elec-u1..u6.html on main, and each lesson's lesson_sheet.py sheet once. Recomputed in python every
worked example, model answer, trap, picture number and recap number: charging 90 A from 14.2 V on 12.4 V and 0.02 Ω,
alternator Imax 144 A and 72 A at 2000 rpm, cranking points 275 rpm/37.5 N·m and 1.08 kW, coil 0.141 A and 14,100 V,
dwell 3.578 A/51.2 mJ and 2.70 A/29.2 mJ, ADC counts 682/341/348/614, NTC 269 Ω and 111 counts, 10.48 kΩ and 846 counts,
60-2 wheel 333 µs and 1.0 ms gap, brake power 47.12 kW, BMEP 11.78 bar, BSFC 244.04 g/kWh and 34.31 %, BS IV/BS VI and
Euro 4/6 limits, kickdown 1300 → 1857 rpm, ACC gap, crash pulse 161 m/s² (16.4 g) in 86 ms, ABS slip 0.055/0.145/0.40,
cruise PI Kp 500 and Ti 15 s, 28.16/29.75/26.32/29.00 m/s, skyhook 400 N, CAN 66 links/132 drivers, bus load 60 %
→ 70 %, arbitration 0x121 over 0x123 at bit 1, ISO-TP frames, MOST data rates, gateway delay, FTTI 200 − 90 = 110 ms,
ASIL S3+E4+C3 = 10 → D, warning distance 104 m (4 m of latency), greedy hop B (36.1 m), contact times 3.75 s and 45 s,
BSM airtime 0.4 ms: all correct. No unit, chapter or lesson numbers; one city name (Chennai, in u3-L6 and its book);
no lesson says "only a few universities". Standards numbers checked exact (ISO 26262, MISRA C:2012, SAE J1962 with
battery + on pin 16, SAE J1850, IEEE 802.11p, IEEE 1609.2/.3/.4, SAE J2735 BSM, BS IV/BS VI). Book fixes 45613e3 on claude/project-thread-kd5b53
for main (check_book.py --render OK on u1 … u6): u1 1.5 note that the unrounded 0.1412 A gives 14,118 V (the printed
14,100 V follows the rounded 0.141 A), Figure 1.6.1 sense wire now ends on the battery + terminal; u2 2.1 dwell current
e^−2.25 = 0.1054 and i = 3.578 A in the steps, the table and the Analyze answer (3.58² gives 51.3 mJ, not the printed
51.2); u3 3.6 worked example 4 now 0.5449 V and round(111.49) = 111 (round(0.545 × 1023 ÷ 5) is 112), Figure 3.4.1
waveform no longer runs past the last tooth and its stray tick is gone, 3.12 Analyze question "Chennai traffic" → "slow
city traffic"; u4 4.3 BSFC divides by the unrounded 47.124 kW (47.12 gives 244.06), in the steps and the table; u5 5.4
Figure 5.4.1 "ABS band" label moved off "λ = 0.145: hold", Figure 5.6.1 −800 tick removed (it sat on the case 1 label),
5.8 worked example 2 peak force about 3570 N at t = 3.75 s (3550 N was the force at t = 3 s, not the peak); all 14
"only a few universities" sentences (u1 1, u2 4, u3 2, u4 1, u5 3, u6 3) reworded as plain scope notes ("Some syllabi
leave this chapter out", "some cover it only briefly"). Fixed lessons rebuilt with --revoice (screen-only changes: 0
lines voiced again); each --check OK, cuecheck 0 late cues, sheet 0 page errors, 0 cue failures, play-through OK.

lesson | scene | what's wrong | severity
--- | --- | --- | ---
au-elec-u6-L4 | outro (23) | next card split one title over two fields: "VANET architecture" as the heading and "applications and routing · DSRC …" as the subtitle; now "Next lesson" with the whole chapter title, as u6-L5 | must fix: fixed 0463049
au-elec-u3-L6 | pq/pa (Q3, 19–20) | question card names a city ("idles in Chennai traffic"); now "slow city traffic" (the narration already said city traffic; same line in the book) | must fix: fixed 1c20731
au-elec-u2-L1 | calc (8–9) | board "i = 3.58 A, E = 51.2 mJ": 3.58² gives 51.3 mJ; now 3.578 A and e^−2.25 = 0.1054 (voice "three point five eight" unchanged; same in the book) | should fix: fixed dc4baf4
au-elec-u1-L3 | figs (26) | sources line garbled: "Robert Bosch GmbH (ed.) (Networking and Hybrid Drive); Tom Denton (starting and electrical architecture.)"; now the three textbook titles, as u1-L1 | should fix: fixed 1f1664d
au-elec-u1-L4 | figs (24) | same garbled sources line | should fix: fixed 4297084
au-elec-u3-L1, L2, L3, L4, L6 / u5-L3 | figs | sources line ends in ".)" or ")." (title and note run together); now "William B. Ribbens, Understanding Automotive Electronics (sensor and actuator chapters, ECU input and output circuits)" | cosmetic: fixed fffcc48, 7ff0e0f, 4ec7118, e16a11a, 1c20731, 0a6c8fa
au-elec-u5-L1 | calc (ACC gap) | the car settles 50 m behind at 20 m/s (a 2.5 s gap) while the 2.0 s target is 40 m; the book's simplification, no answer changes | cosmetic: later
au-elec-u6-L5 | whole lesson | 913 narration words, over the 880 aim; not rebuilt | cosmetic: later

Count: 2 must fix and 3 should-fix fixed in 5 lessons, 6 cosmetic sources lines fixed, 2 cosmetic left; 26 book lines
fixed across the six books. Clean: u1-L1, u1-L2, u2-L2, u2-L3, u2-L4, u3-L5, u4-L1, u4-L2, u4-L3, u5-L2, u6-L1, u6-L2,
u6-L3 (13), plus u3-L1 … u3-L4 and u5-L3 with only the sources line. Patterns: the lessons had already corrected the
book's figure and rounding errors (Figures 1.6.1, 3.4.1, 5.4.1 and 5.6.1, the 47.124 kW BSFC, 0.5449 V), so this time
the books, not the lessons, carried most of the errors; numbers rounded early and then reused (3.58, 0.545, 47.12)
gave answers one digit off; a generated sources line that splits a textbook title into a note; and a next card that
splits a long chapter title over the heading and the subtitle.

## Engineering Thermodynamics fact review (Nov 2026)

Audited 21 Nov 2026: all 24 lessons on the branches lesson/me-thermo-u1-L1 … u6-L4 (u1 L1–L3, u2 L1–L4, u3 L1–L5,
u4 L1–L3, u5 L1–L5, u6 L1–L4), every scene's narration and on-screen text against the library books
books/mech/me-thermo/me-thermo-u1..u6.html on main, and each lesson's lesson_sheet.py sheet once (all 24 sheets: 0 page
errors, 0 cue failures, 0 text outside the safe area). Recomputed in python every worked example, model answer, trap,
picture number and recap number with W by the system positive and Q in positive: cycle 80 − 30 = +50 and Q₂₁ = −70 kJ,
air R 0.287 and γ 1.3997, tank 28.72 / cylinder 40.20 / gap 11.48 kJ, 8^1.4 = 18.379 and 8^0.4 = 2.2974 (1838 kPa,
689.2 K, −179.0 / −279.5 kJ), n = 1.3 path 1493 kPa, 559.8 K, −248.6 kJ, Q −62.0 kJ, turbine 570.6 kJ/kg and 1141.2 kW,
compressor 10.76 m/s and 80.4 kW, tank filling 419.9 K and 0.830 kg, discharge 252.6 K and 1.785 kg, cup 46.0 kJ and
−0.1415 / +0.1542 kJ/K, Clausius chain 500 kJ, Carnot and COP chains, T-s air 0.6966 kJ/kg·K, mixing 317 K and
+0.08816 kJ/K, exergy 600/660 and 0.909, steam-table rows (1 MPa u 2582.8, v 0.1944, h 2777.1; 10 bar 250 °C h 2943.1;
x = 0.929, h 2513.7), van der Waals 7.264 MPa, Z charts, psychrometric w 0.01052 and φ 0.397, Otto/Diesel/Dual/Brayton,
Rankine, reheat, regenerative and R-134a cycles: correct except the lines below. No college names; city and brand names
only in the books (fixed). Book fixes 075c561 on claude/project-thread-hwtk86 for main (check_book.py --render OK on
u1 … u6, run with the preinstalled Chromium and Python playwright 1.63.0): u1 Figure 1.3.1 path 1→4→3 W = 10 + 0 = +10 kJ;
u2 Apply question gives R = 0.287, "Only a few universities teach this" lead removed; u3 Figure 3.2.1 "net: one
reservoir, all heat → work" in two lines clear of the 200 kJ arrow, Figure 3.6.1 "< 0" escaped, Figure 3.7.1 T axis
broken below 300 K with a 0 and "area to 0 K = heat = … 301.5 kJ/kg", 3.8 total now −0.90076 + 0.98892 = +0.0882,
Figure 3.8.1 hot orange and cold blue, Analyze question gives R = 0.287, "Only a few universities ask for this form" →
"This form is asked less often", two Chennai leads reworded; u4 Figure 4.2.1 "Exergy account" heading raised clear of
the bracket label; u5 Figure 5.2.1 path (b) arrow stops at 330 and the 100 °C boil point sits on the boiling curve
("would boil at 100 °C", dashed), Figure 5.5.1 "250 °C" label moved off the 1 bar line, 5.7 van der Waals "1.5 per
cent low" → 1.4 (1.44 %), two Chennai lines reworded; u6 Brayton Apply gives γ = 1.4 and Analyze gives rp = 8, T₁ = 300 K,
cp = 1.005, γ = 1.4, "Electrolux" → "three-fluid (diffusion-absorption) refrigerator", "a hotel in Chennai" → "a hotel",
COP-trend answer drops "the vapour is less dense" (a capacity point, not COP per kg). Fixed lessons rebuilt with
--revoice (no line re-voiced); each --check OK, cuecheck 0 late cues, sheet 0 page errors, 0 cue failures, play-through OK.

lesson | scene | what's wrong | severity
--- | --- | --- | ---
me-thermo-u3-L5 | outro (21) | next card put the topic in the second slot; now ["UP NEXT", "Next topic", "Available and unavailable energy", "book"] | must fix: fixed 96b8f32
me-thermo-u5-L4 | outro (26) | same; now ["NEXT TIME", "Next lesson", "Gas mixtures: Dalton's and Amagat's laws", "book"] | must fix: fixed 08c30a1
me-thermo-u2-L3 | calc (11, 12) | turbine worked example uses g = 9.81 m/s², given only in the board's hint; the question line now gives it (the book's question already did) | should fix: fixed f8b6633
me-thermo-u3-L4 | bookfig (3) | Figure 3.7.1 copy shades the area only down to the 250 K floor yet labels it 301.5 kJ/kg (heat to 0 K); axis now broken, label "area to 0 K" (same error in the book) | should fix: fixed 93033dd
me-thermo-u3-L4 | bookfig (9) | Figure 3.8.1 copy draws the hot water blue and the cold orange; swapped (same error in the book) | should fix: fixed 93033dd
me-thermo-u5-L1 | bookfig (11) | Figure 5.2.1 copy: the "boils at 100 °C" dot floats in the liquid region off the boiling curve and its label crosses the curve; dot now on the curve, dashed continuation, "would boil at 100 °C" (same in the book) | should fix: fixed 7ab703f
me-thermo-u5-L3 | bookfig (3) | Figure 5.5.1 copy: "250 °C" label sits on the 1 bar line; moved to the open middle of the isotherm (same in the book) | should fix: fixed 3210f67
me-thermo-u4-L1 | bookfig (10) | Figure 4.2.1 copy: "Exergy account" heading touches the bracket label; raised 12 px (same in the book) | cosmetic: fixed 9a02ffa
me-thermo-u5-L3 | pa (Q3) | the answer names 2887 kJ/kg (225 °C line) and 2924 kJ/kg (15 bar) as likely misreads; neither value is shown in the lesson (illustration only, the verdict does not need them) | cosmetic: later
me-thermo-u6-L2 | pa (Q3) | turbine work 630.27 shown as 630.2 inside a rounded chain; the end values are right | cosmetic: later
me-thermo-u6-L1 | whole lesson | 888 narration words, over the 880 aim; not rebuilt | cosmetic: later

Count: 2 must fix (both known from the brief) and 5 should-fix fixed in 7 lessons, 1 cosmetic fixed, 3 cosmetic left;
about 30 book lines fixed. Must checks: u6-L4 next card "Revise from the start" kept; u2-L1 subscript v and p render;
u5-L2 "Steam and dryness" part title fits; every picture's source note names the right book figure. Clean: u1-L1 … L3,
u2-L1, u2-L2, u2-L4, u3-L1 … L3, u4-L2, u4-L3, u5-L2, u5-L5, u6-L3, u6-L4 (15), plus u5-L3, u6-L1, u6-L2 with a cosmetic
line. Patterns: as in the Engines review, bookfig scenes copy the book's figure errors verbatim (all five figure items
were book errors), and a given that lives only in a hint or a worked example the question leans on.

## Circuit Theory fact review (Nov 2026)

Audited 21 Nov 2026: all 22 lessons on the branches lesson/ec-circuits-u1-L1 … u6-L4 (u1 L1–L4, u2 L1–L4, u3 L1–L4,
u4 L1–L3, u5 L1–L3, u6 L1–L4), every scene's narration and on-screen text against the library books
books/ece/ec-circuits/ec-circuits-u1..u6.html on main, each lesson's sheet once and every bookfig scene rendered at 0.995.
Recomputed in python (sympy) every worked example, model answer, trap, picture number and recap number with the passive
sign convention, the drawn current directions and RMS versus peak checked on each: element laws 24 V / 20 V / 20 mA,
KCL/KVL 2, −1, 1 A and 24 W balance, bridge n = 4, b = 6, star 8/4/4 Ω and 3 A, source transformation 3.5 A at 7 V, mesh
6/3 A and supermesh 2/5 A, nodal 8/6 V and supernode, superposition 9 + 9 V (54 W, not 27), Thevenin 24 V / 4 Ω / 6 A,
maximum power 36 W at 50 %, Millman 8 V behind 1 Ω, reciprocity 4 A both ways, compensation 0.909 A and 4.091 A, phasor
mesh 2 + j1 and 1 − j2 A, conjugate match 25 W against 20 W, 325 V peak / 229.8 RMS / 206.9 average, 30.4∠25.3°,
impedance 26.77∠−72.6° and 8.59 A, series RLC 43.28∠−22.5° and 5.31 A, p(t) −460…4140 W, 46.6 µF pf correction,
balanced star 230.9 V and 19.8∠−31° A, two wattmeters 8.0 kW and pf 0.839, harmonic RMS 73.8 V and THD 30 %, resonance
1591.5 Hz, Q and bands (159, 80, 637 Hz), practical tank 1583.6 Hz, RC −3 dB at 1591.5 Hz, band-pass 0.263 at 1.2 kHz,
loci 7.07 A / 500 W and 3.33 / 30 A, coupling M = 1 H, 7 H / 3 H, coupled mesh 9.48∠−58.6° and 2.12∠−32.0° A, ideal
transformer 46 V, 4.6 A, 0.92 A and 250 Ω, magnetic circuit 0.279 mWb and 444/556 A, transients 2 A / 6 V / 4 V and 3.33 A,
τ = 5 ms and 11.5 ms, 6.32 V at τ, damping cases (15.27 V at 0.321 s), poles for ζ = 0.1 … 1.25, sine switch-on 1.2e⁻⁴ᵗ,
Laplace 10 − 6e⁻²ᵗ, peaks 5.03 and 1.15, state matrix roots −2 ± j4, Z/Y/h/ABCD of the 2-3-4 Ω T (Δz 26, Δh 6/7,
AD − BC = 1), cascade Zin 5.06 Ω, series [12 8; 8 14] and the upright [11.2 9.2; 9.2 12.2], terminated Zin 4.4 and 8.2 Ω,
Foster I/II and Cauer I/II of (s² + 1)(s² + 3)/[s(s² + 2)], RC Foster 2.667 Ω: all correct. Every exam question shows the
givens its answer uses; every ribbon's "N worked examples" matches the calc scenes and no recap or answer leans on a
dropped example. No lesson narrates or draws a college, city, university or unit/chapter/lesson number. Book fixes
772acb9 on claude/project-thread-fkbze7 for main (check_book.py --render OK on u3, u4, u5; run with the preinstalled
Chromium and Python playwright 1.63.0): u3 intro and 3.8 lead, u5 intro and state-equations lead "only a few universities"
→ "not every syllabus covers"; u5 5.1 "a Chennai power cut" → "a brief power blink" (a hold-up capacitor rides through
milliseconds, not a cut); u3 (31) and u4 (23) SVG subscripts baseline-shift "sub" → "−20%" so VL, XC, VR sit on their line
(Figs 3.3.1, 3.4.1, 4.1.1); u4 Figure 4.1.1 "equal and opposite" moved below the I = 1 A line, clear of VR = 10 V; u5
Figure 5.7.1 "vC(0⁻) = 4 V" with a small subscript, inside the left panel. u2 Figure 2.4.1 "worked example 1" kept: the
book numbers every chapter's first example "Worked example", then 2. u6 Figure 6.8.1 title measured inside the viewBox
(x 70–471 of 720) and the lesson frame: no change. Fixed lessons rebuilt with --revoice (re-voiced only u4-L3 hook,
u5-L1 hook and two trims, u3-L2 and u3-L4 notes lines); each --check OK, cuecheck 0 late cues, sheet 0 page errors,
0 cue failures, 0 text outside the safe area, play-through OK.

lesson | scene | what's wrong | severity
--- | --- | --- | ---
ec-circuits-u6-L1 | outro (23) | next card put the topic as the headline; now ["NEXT TIME", "Next lesson", "Hybrid (h) and inverse hybrid (g) parameters", "book"] | must fix: fixed e905377
ec-circuits-u6-L1 | calc (12, 13) | second example (Y test) titled "Worked example" again while the agenda says two; now "Worked example 2" | should fix: fixed e905377
ec-circuits-u2-L1 | bookfig (12, 13) | figure titles say "Worked example 1/2" over the nodal and supernode examples, which the calc scenes call 3 and 4 | should fix: fixed e264cda
ec-circuits-u2-L3 | bookfig (10, 11), calc (13–15) | Millman and reciprocity examples numbered 1 and 2 again after examples 1 and 2 on maximum power; now 3 and 4 | should fix: fixed e7c1d91
ec-circuits-u2-L4 | bookfig (11, 12) | AC mesh and Thevenin figure titles "Worked example 1/2" against calc 3 and 4 | should fix: fixed eff7af6
ec-circuits-u4-L3 | hookArt (1) | "Your phone charger … two coils share one iron core … a low AC voltage": a phone charger is switch-mode (ferrite, kHz) and gives DC; now "An old wall adapter" | should fix: fixed 3614019
ec-circuits-u5-L1 | hookArt (1) | "The power cuts out, but a capacitor keeps your router running, and your video call survives": a hold-up capacitor rides through a blink of milliseconds, not a cut (book 5.1 said "a Chennai power cut"); now "The power blinks off" | should fix: fixed 7ef683c
ec-circuits-u3-L1 | bookfig (3, 4) | one-cycle figure halves each carry the other half's curve (a tail below the axis and a stroke through "20 ms"; a stroke at 0); curve cut to its own half, label moved | should fix: fixed 53bcdc0
ec-circuits-u6-L3 | bookfig (10) | network a carries the junction dot where network b joins (the other half's item); removed | cosmetic: fixed ec3d967
ec-circuits-u3-L2, u3-L3, u3-L4, u4-L2, u4-L3 | bookfig | figure subscripts (VL, XC, IB) sit low on the next line, as in the book; baseline-shift −20 % | cosmetic: fixed 990d99e, 3f4e610, 55c46e6, 2eee82c, 3614019
ec-circuits-u5-L3 | bookfig (4) | "vC(0⁻) = 4 V" ran past its panel (sheet: text past its card), as in the book | cosmetic: fixed 63c8a7d
ec-circuits-u3-L2, u3-L3, u3-L4, u4-L2, u4-L3, u5-L3, u6-L3, u6-L4 | figs | sources line cut (".)", chapter names in place of book titles, or no titles); now whole author-and-title lines | cosmetic: fixed in the commits above and 8511959
ec-circuits-u5-L1, u3-L2, u3-L4 | whole lesson | 891, 881, 881 narration words (aim 880); trimmed to 879, 880, 880 | cosmetic: fixed 7ef683c, 990d99e, 55c46e6
ec-circuits-u5-L2 | whole lesson | 895 narration words; not rebuilt | cosmetic: later
ec-circuits-u4-L1 | bookfig (3) | phasor subscripts sit low (same SVG style); not rebuilt | cosmetic: later
ec-circuits-u1-L4 | bookfig (5) | panel (b) "2 Ω" sits between the 3 ∥ 6 equivalent and the load, whose "load" tag floats below | cosmetic: later
ec-circuits-u4-L2 | hookArt (1) | hook repeats u4-L1's radio-tuning idea; "−1.44 dB" from the rounded 0.847 (exact −1.445) | cosmetic: later
ec-circuits-u4-L2, u4-L3, u6-L3 | bookfig | sheet notes figures filling 36–49 % of the stage (wide circuits) | cosmetic: later

Count: 1 must fix (known from the brief) and 7 should-fix fixed in 9 lessons, 6 cosmetic rows fixed, 5 cosmetic left;
about 60 book lines fixed (54 of them subscripts). Must checks: u6-L4 next card "Revise from the start" kept; every
picture's source note names the right book figure; every bookfig scene shows a whole circuit or plot after the two fixes.
Clean: u1-L1 … L3, u2-L2, u5-L2 (words only), u6-L2 (6), plus u1-L4, u4-L1 with a cosmetic line. Patterns: worked-example
numbering restarts when a lesson takes two book chapters (u2-L1, u2-L3, u2-L4, u6-L1), split figures keep a long curve or
a join from the other half, and everyday hooks overstate the device (phone charger, router through a power cut).

## Power Electronics fact review (Nov 2026)

Audited 21 Nov 2026: all 21 lessons on the branches lesson/ee-pe-u1-L1 … u6-L3 (u1 L1–L3, u2 L1–L5, u3 L1–L4,
u4 L1–L3, u5 L1–L3, u6 L1–L3), every scene's narration and on-screen text against the library books
books/eee/ee-pe/ee-pe-u1..u6.html on main, each lesson's sheet once and every bookfig scene at 0.995. Recomputed in python
every worked example, model answer, trap, picture number and recap number, with RMS against peak, phase against line
voltage and where α is measured from checked on each, and every extinction angle solved numerically by bisection (u5 R-L
controller β = 224.155°, so 2β = 448.3° exactly and 448.4° from the printed 224.2°; Io = 14.605 A gives 2133 W). Also
checked: bridge Vdc 207.07 V, FF 1.1107, RF 0.483; capacitor filter ripple 20 V; delta line current 14.94 A; zero net
output at α = 111.14°; 25 % power at α = 1.98665 rad; induction skin depth 12.3 mm at 2 kHz (1945 Hz for 12.5 mm). Every
exam question shows the givens its answer uses (u5-L3 Q2 included); every ribbon's "N worked examples" matches its calc
scenes. No lesson narrates or draws a college, city, publisher, university count or unit/chapter/lesson number. Book fixes
a331d75 on claude/project-thread-549h21 for main (check_book.py --render OK on all six, Python playwright 1.63.0): u1
Fig 1.4.1 tq label moved off the 20 µs tick, Fig 1.7.1 "½CsV²fs" (was ½C with "sV" as one subscript); u2 2.1 FF = 1.1107,
Fig 2.8.1 "rectifier" above zero on the left, "inverter" below zero on the right (each sat in the other's sign region);
u3 3.4 check answer D below about 0.85 (body said 0.85, answer 0.9), 3.7 total loss names the magnetics term that falls
with fs (conduction plus switching alone has no minimum); u4 4.6 WE2 sums −0.0007 and −0.0009 (printed +), trap "Fix the
fundamental, and N angles remove N − 1", Figs 4.5.1 and 4.6.1 info-box line pitch 21 so subscripts clear the next line;
u5 5.1 "14.605² × 10 = 2133 W", "sin 448.4°", Fig 5.3.1 legend wrapped inside the 0–60° band and point labels kept inside
the 90–150° band; u6 induction figure δ = 12.3 mm, 6.x "α = 1.987 rad", publishers (Wiley, Pearson, Khanna, Oxford
University Press, IEEE Press, New Age) dropped from the sources; "only a few universities/syllabi" scope sentences removed
in u2 2.x lead, u3 3.6 and 3.7, u4 4.6 lead, u5 note, u6 6.3 lead and 6.7. Fixed lessons rebuilt with --revoice (no line
re-voiced: every fix is on screen); each --check OK, cuecheck 0 late cues, sheet 0 page errors, 0 cue failures, 0 text
outside the safe area, play-through OK.

lesson | scene | what's wrong | severity
--- | --- | --- | ---
ee-pe-u1-L3 | bookfig (4, 5) | snubber figure split through the circuit: top had link, load and diode with a wire to nowhere, bottom the IGBT, Cs, Rs and driver; both scenes now show the whole circuit (scene 4 adds the switch leg at s4, scene 5 builds its half on the whole) | must fix: fixed b00549d
ee-pe-u5-L3 | bookfig (12) | nine-switch array top: output columns end in mid-air (output boxes were only in the bottom half); boxes and load line added at s3 | must fix: fixed 91140ce
ee-pe-u6-L3 | bookfig (4) | home-system top: bidirectional converter with no battery; battery and BMS added at s4 ("Below the bus, the battery converter") | must fix: fixed 04d75df
ee-pe-u6-L1 | bookfig (induction heater) | "hot layer: δ = 12.5 mm" at 2 kHz; 12.5 mm is the target, 2 kHz gives 12.3 mm (book too) | must fix: fixed c94117e
ee-pe-u5-L3 | bookfig (13), figs | "worked example 2" over the matrix on-time bar; the lesson calls it worked example 4 | should fix: fixed 91140ce
ee-pe-u2-L1 | calc (WE1, WE3) | "FF = 1.111" printed where the brief asks 1.1107; WE3 "(0.482 with no filter)" against WE1's 0.483 | should fix: fixed 5e2ac94
ee-pe-u3-L3 | pa (Q3 picture) | "rise 0.4 T, reset 0.4 T" reads as tesla; now 0.4 Ts | should fix: fixed de77952
ee-pe-u1-L2, u1-L3, u3-L1 … L4, u4-L2, u5-L2, u6-L3 | figs | sources line gave chapter notes in place of titles, stray ".)", a garbled "Ned Mohan (and Design); … (Devices and Applications)" (u4-L2) or a chapter as a title (u5-L2, u6-L3); now whole author-and-title lines | cosmetic: fixed e339fba, b00549d, b3102a5, 0fc3a25, de77952, 3a5c080, caa4d19, cddbb4b, 04d75df
ee-pe-u1-L3 | hookArt (1) | "Its gallium nitride switch" said of any fast charger (many are silicon) | cosmetic: later
ee-pe-u2-L1 | bookfig (capacitor filter) | "Vdc ≈ 315.3 V" is the textbook approximation; the exact average is 316.5 V (dip 307.3 V, 35.4 A peak) | cosmetic: later
ee-pe-u2-L4 | bookfig (overlap) | caption writes γ0 with a plain 0 | cosmetic: later
ee-pe-u4-L1 | whole lesson | 899 narration words (aim 880); not rebuilt | cosmetic: later
ee-pe-u1-L2, u1-L3, u3-L1, u3-L4 | bookfig | sheet notes figures filling 31–45 % of the stage (wide circuits) | cosmetic: later
ee-pe-u5-L2 | bookfig (4, 5) | sheet flags "text past its card" on the RMS plot labels; the frame shows them inside the plot card | cosmetic: no change

Count: 4 must fix and 3 should-fix fixed in 6 lessons, 9 cosmetic source lines fixed, 5 cosmetic left; 22 book lines
fixed. Must checks: Fig 1.4.1's tq bar runs 0–30 µs in the lesson; Fig 2.8.1 labels are right in u2-L4; u4-L2 trap
already says "N angles remove N − 1" with the fundamental fixed; u5-L1 shows "14.60² × 10 = 2.13 kW" (true to 3
figures); u5-L3 Q2 has its givens; u6-L3 next card kept. Clean: u1-L1, u2-L2, u2-L3, u2-L5, u4-L1 (words only), u4-L3,
u5-L1, u6-L2. Patterns: split bookfig halves cut a circuit or block diagram where the split line runs through a loop
(u1-L3, u5-L3, u6-L3); the figs-note generator cut source titles at commas and kept chapter notes; an example's target
value is printed where the chosen design's value belongs (12.5 against 12.3 mm).

## Antennas, RF and Microwave Engineering fact review (Nov 2026)

Audited 21 Nov 2026: the 7 lessons on the branches lesson/ec-antenna-u4-L1 … L3 and lesson/ec-antenna-u1-L1 … L4, every
scene's narration and on-screen text against the library books books/ece/ec-antenna/ec-antenna-u4.html and
ec-antenna-u1.html on main, each lesson's sheet once. Recomputed in python every worked example, model answer, trap, picture
number and recap number: RL 13.98 dB, IL 0.92 dB, magic tee 9 W / 1 W, coupler 19.54 dBm, 6.02 dB, 74 %; 25.12 mW,
10.99 dBm, circulator 9.5 / −15 dBm, duplexer 45.5 / 45.0 / 35 dBm, klystron v0 2.054e7 m/s, βi 0.939, θ0 36.70 rad,
V1 128.2 V, 21 W; Gunn L 10 µm, n0L > 1e12 cm⁻², η 2.5 %, slotted line S 2.5, |Γ| 0.429, λg 39.8 mm, f 9.99 GHz,
tan 54.27° = 1.390, zL 0.896 − j0.892, MIM 6024 µm²; Z0 50 Ω, vp 2e8 m/s, WE2 50.0∠−0.14°, 1.09 dB, Γ 0.4 + j0.2,
VSWR 2.62, Vmax 0.037λ, Vmin 0.287λ; Zin 50 − j50, +j68.8 Ω / 10.95 nH, −j36.3 Ω / 4.38 pF, 70.71 Ω, band 1.46–3.34 GHz,
stub d 0.1988λ / 0.375λ; Smith WTG 0.463 / 0.162 / 0.199, εeff 3.32, Z0 50.8 Ω, W 3.06 mm, W/h = 2 bracket 4.218,
48.9 Ω; fc10 6.56 GHz, λg 3.98 cm, 5 modes at 18 GHz, f101 9.965 GHz, Rs 0.0260 Ω, Q0 7821, QL 100, Qe 125. Every "Don't
write" is false under each common convention and every stated wrong result is what the mistake gives. Book fixes 3ef3b65
(check_book --render OK on both): u4 4.8 WE1 tan 54.27° = 1.390 (was 1.392) and j3.475; u1 1.6 bracket 0.825 / 4.218
(the denominator stays 7.709 = √3.34 × 4.218 as printed; 7.711 only with the unrounded εeff 3.3425; Z0 48.9 Ω either
way); u1 1.1 trap now says the total L with the per-metre C gives √20 too large; u1 1.1 duplicate "An infinite line has
no backward wave…" paragraph removed; u1 Fig 1.4.1 label backgrounds made taller so the f0 subscripts sit inside them
(the width was already enough). Fixed lessons rebuilt with --revoice (u4, one line each) or --reuse (u1-L2); each --check
OK, cuecheck 0 late cues, sheet 0 page errors, 0 cue failures, 0 text outside the safe area, play-through OK.

lesson | scene | what's wrong | severity
--- | --- | --- | ---
ec-antenna-u4-L1 | notebook (Three kinds of tee) | "No lossless three-port is matched everywhere": drops "reciprocal", and the circulator is a lossless three-port matched at every port; now "No lossless reciprocal three-port", as the book and the card say | must fix: fixed 529378d
ec-antenna-u4-L2 | hookArt (1) | "A ferrite part keeps it out of the receiver": the lesson's own duplexer page leaks 35 dBm and reflects 45.0 dBm into the receiver, and the book adds a limiter; now "A ferrite circulator steers it to the antenna" | should fix: fixed db8781f
ec-antenna-u4-L3 | hookArt (1) | "A police speed gun needs a steady ten gigahertz signal… no vacuum tube": true of the classic X-band gun, not of today's K/Ka-band transistor guns; now "A classic police speed gun" | should fix: fixed 0c3f385
ec-antenna-u4-L2 | calc (klystron, row 4) | "J₁(1.841) of V₀I₀ = 36 W" reads as J₁ times 36 W; now "J₁(1.841) = 58.2 % of V₀I₀ = 36 W" | cosmetic: fixed db8781f
ec-antenna-u1-L2 | bookfig (quarter-wave, bottom) | label backgrounds behind "VSWR ≤ 1.5 …" and "matched again at 3f0" end above the f0 subscripts (same in the book) | cosmetic: fixed be6e7bb
ec-antenna-u1-L2 | bookfig (quarter-wave, bottom) | sheet flags "text past its card" on the two labels; the "card" is the shaded VSWR band they sit over, and the labels are on their own backgrounds | cosmetic: no change
ec-antenna-u4-L3 | bookfig (15) | sheet notes the figure fills 45 % of the stage | cosmetic: later

Count: 1 must fix and 2 should-fix fixed in 3 lessons, 2 cosmetic fixed, 2 cosmetic left; 5 book lines fixed. Must checks:
u4 4.8 WE1 tan 1.390 already right in u4-L3; u1 W/h = 2 already 0.825 / 4.218 / 48.9 in u1-L3 Q2; u1 1.1 per-metre trap
not used in u1-L1. Clean: u1-L1, u1-L3, u1-L4 (and u1-L2 on facts). Patterns: a hook line that states more than the
lesson later shows (a ferrite "keeps it out", any speed gun "has no tube"); a theorem quoted without one of its conditions
(lossless reciprocal three-port).

## Analog and Digital Communication fact review (Nov 2026)

Audited 21 Nov 2026: all 15 lessons on the branches lesson/ec-comm-u1-L1 … u4-L4 (u1 L1–L3, u2 L1–L4, u3 L1–L4,
u4 L1–L4), every scene's narration and on-screen text against the library books books/ece/ec-comm/ec-comm-u1..u4.html on
main, each lesson's sheet once and every bookfig scene at 0.995. Recomputed in python every worked example, model answer,
trap, picture number and recap number: AM, DSB, SSB and VSB powers and efficiencies, Friis noise figure and noise
voltages, Bessel line amplitudes and Carson bands (β = 2 at 5 kHz: 10 Jn(2) V lines, 30 kHz holds 99.8 %), the
Armstrong chain (×75, ×50, 7.5 MHz mixer to 96 MHz), Foster-Seeley outputs, figures of merit and FM threshold powers
(−111.4 and −114.4 dBm), pre-emphasis gains, sampling and aliasing, PCM SQNR (6.02n + 1.76 dB), μ-law and A-law curves
(μ = 255 at 0.01: ln 3.55 / ln 256 = 0.2285), DPCM and DM slope overload, TDM rates and line-code power spectra (AMI
share 79.6 %, total power V²/4, checked numerically). Every "Don't write" is wrong and every "Write" right; every exam
question shows the givens its answer uses. No lesson narrates or draws a college, university or unit/lesson number.
Book fixes 58baa31 on claude/project-thread-squ3hy for main (check_book.py --render OK on u1, u3, u4, Python
playwright 1.63.0): u1 1.6 WE2 "√(32.02 + 80.05) = 10.59 µV", Fig 1.3.1 carrier exponent e^(−j2πf_c t) with c as a
subscript (was a flat "fct"); u3 Fig 3.2.1 n = −4 line labelled 0.340 like n = +4 and its six subscripts raised
(baseline-shift sub sat low), Fig 3.6.1 β = 5 threshold label on two lines left of its knee (its box covered the β = 2
line); u4 4.8 WE2 AMI share 79.6 % with total power V²/4 ("half-width pulses carry only the 1s"), answer "80 to 90 %",
μ-law 0.01 → 0.228 in all five places (was 0.229). Fixed lessons rebuilt with --revoice (no line re-voiced: every fix
is on screen); each --check OK, cuecheck 0 late cues, sheet 0 page errors, 0 cue failures, 0 text outside the safe
area, play-through OK.

lesson | scene | what's wrong | severity
--- | --- | --- | ---
ec-comm-u4-L2 | bookfig (4) | μ-law curve label "0.01 → 0.229"; ln 3.55 / ln 256 = 0.2285 gives 0.228 (book too) | must fix: fixed 52463d0
ec-comm-u3-L1 | bookfig (10) | wideband FM spectrum: n = −4 line had no value while n = +4 showed 0.340 (book too) | should fix: fixed 8798de2
ec-comm-u3-L3 | bookfig (10) | β = 5 threshold label box drawn over the β = 2 line (book too) | should fix: fixed ef596b2
ec-comm-u1-L2 | bookfig (4) | Hilbert figure exponent read e^(−j2πfct), c not a subscript (book too) | cosmetic: fixed 463d008
ec-comm-u3-L2, u3-L3 | figs | sources line "Simon Haykin (4th: angle modulation and noise in continuous-wave modulation.)", a chapter note as a title; now the four textbooks by author and title | cosmetic: fixed 7d35cb0, ef596b2
ec-comm-u1-L2 | notebook (5) | "Remove the carrier, only the taxi" (a dropped word in the joke) | cosmetic: later
ec-comm-u1-L3 | trap2 | picture shows "scale: 1 µV = 38 px", a drawing note on screen | cosmetic: later
ec-comm-u3-L2 | bookfig (Armstrong, split) | top half's last arrow leads off the view; bottom half carries on | cosmetic: later
ec-comm-u3-L2 | figs | "V1 = 1.526 V, V2 = 1.267 V, vo" with plain digits for subscripts | cosmetic: later

Count: 1 must fix and 2 should-fix fixed in 3 lessons, 3 cosmetic fixed, 4 cosmetic left; 5 book items fixed beyond
the lesson ones (1.6 WE2 sum, AMI share and power, answer range). Clean: u1-L1, u1-L3 (words), u2-L1 … u2-L4, u3-L4,
u4-L1, u4-L3, u4-L4. Patterns: every lesson error was inherited from a book figure (label left off, label box over a
line, subscript shift); the figs-note generator again kept a chapter note in place of source titles.

## Optical Fiber Communication fact review A (Nov 2026)

Audited 21 Nov 2026: all 12 lessons on the branches lesson/ec-optical-u1-L1 … u3-L4 (u1 L1–L4, u2 L1–L4, u3 L1–L4),
every scene's narration and on-screen text against the library books books/ece/ec-optical/ec-optical-u1..u3.html on
main, each lesson's sheet once and every bookfig scene. Recomputed in python every worked example, model answer, trap,
picture number and recap number: NA and acceptance angle (n₁ 1.48, n₂ 1.46: NA 0.2425, 14.0°), skew-ray acceptance,
the slab V (5.90, two TE modes) with the TE eigenvalues solved by bisection (n_eff 1.4968989 and 1.4882333; 1/γ 0.92
and 1.32 µm), fiber V and mode counts, cutoff wavelength, group index and delay, strip-guide and Bragg-mirror stop band
numbers; dB/dBm budgets, Rayleigh 1/λ⁴ scaling, bend loss, intermodal spread (49.3 ns/km), D(λ) = (S₀/4)(λ − λ₀⁴/λ³)
(1310⁴/1550³ = 790.84, D = 17.46), Δλ = λ²Δf/c, PMD √L, DCF length and span loss, L_eff = 21.17 km and the SBS and
SRS thresholds (1.59 mW, 0.864 W); Einstein ratios at 300 K (hf/kT = 56.52, exp(−56.52) = 2.84 × 10⁻²⁵, R = 1 at
69 µm), LED photon chain (3.13 × 10¹⁷ /s, η_ext 0.14, 9.8 mW, flat-chip escape 1/[n(n+1)²] = 1.3 % at n = 3.6), laser
threshold and slope numbers, quantum-well levels (E₁ₑ 0.0562 eV, E₁ₕ 0.0075 eV, 1.488 eV, 833 nm), Lambertian
coupling (0.25 × 0.04 = 1 %, 20 µW), joint losses (lateral 0.59 dB, tilt 0.12 dB, gap 0.68 dB with 0.33 dB Fresnel,
1.13 dB total, 1.27 dB at x = 0.2) and the push-pull MZM curve (1.0 mW at V = 2 V, null at Vπ = 4 V). Every "Don't
write" is wrong under every common convention and every "Write" right; every exam question shows the givens its answer
uses. No lesson narrates or draws a college, university or unit/lesson number; the seven "Only a few universities …"
sentences live in the books only.
Book fixes 9314777 on main (check_book.py --render OK on u1, u2, u3, Python playwright 1.63.0): u1 1.4 WE TE₁ n_eff printed
1.48823 in the question, guided check, γ step, answer, model answer and Fig 1.4.1 label, with γ = 4.833 × 0.1563 =
0.755 µm⁻¹ (the printed 0.756 needed the unrounded root; 1/γ 1.32 unchanged), and the convention trap reworded
("Mixing the two conventions puts every cutoff off by a factor of two", was "Mixing the two halves or doubles the
answer"); u2 2.5 sub-heading "Graded index: long paths through fast glass" (was "fast rays through slow glass",
backwards), 2.6 WE2 790.8 nm and 1550 − 790.8 = 759.2 (was 790.9, 759.1); u3 Fig 3.1.1 and its model-answer copy:
rate labels B₁₂ρN₁, A₂₁N₂, B₂₁ρN₂ (and the E₂ − E₁, A₂₁, N₂/N₁ notes) subscripted, viewBox widened to 744 so the
stimulated-emission panel no longer runs 12 px past the edge; Fig 3.2.1 "A flat chip in air lets out only
1/[n(n + 1)²] = 1.3 %" (was "keeps all but", backwards); 3.1 WE2 and model answer hf/kT = 56.52 (exp(−56.5) is
2.90 × 10⁻²⁵, not the printed 2.84); the seven "Only a few universities teach …" sentences in u1 (1.3, 1.7, 1.8) and
u3 (3.1, 3.3, 3.5, 3.6) now read "Some syllabi cover …". Fixed lessons rebuilt with --revoice (three lines re-voiced:
u1-L2 scene 13, u2-L4 scene 12, u3-L1 scene 6); each --check OK, cuecheck 0 late cues, sheet 0 page errors, 0 cue failures, 0 text outside the safe area, play-through OK.

lesson | scene | what's wrong | severity
--- | --- | --- | ---
ec-optical-u3-L1 | calc (6, 7) | "hf/kT = … = 56.5" then exp(−56.5) = 2.84 × 10⁻²⁵; exp(−56.5) is 2.90 × 10⁻²⁵, the 2.84 needs 56.52; now 56.52 on screen and in the narration (book too) | must fix: fixed 55a8a49
ec-optical-u1-L2 | bookfig (10), calc (12, 13) | TE₁ n_eff shown as 1.4882 with γ 0.756 and 1/γ 1.32; 1.4882 gives γ 0.754, 1/γ 1.33; now n_eff 1.48823, γ 0.755 (screen and narration) (book too) | should fix: fixed 15e10a3
ec-optical-u3-L1 | bookfig (4) | rate labels "B12ρN1", "A21N2", "B21ρN2" with plain digits, and the stimulated-emission panel ran 12 px past the figure's edge (book Fig 3.1.1 too) | should fix: fixed 55a8a49
ec-optical-u3-L1 | bookfig (10) | "A flat chip in air keeps all but 1/[n(n+1)²] = 1.3 %": backwards, only 1.3 % escapes (book Fig 3.2.1 too) | should fix: fixed 55a8a49
ec-optical-u2-L4 | notebook (12) | "so the glass literally hums": the 11 GHz acoustic wave is far above hearing; now "a sound wave in the glass, far above hearing" | should fix: fixed 31f67f0
ec-optical-u2-L4 | calc (13, 14) | givens left out the book's "narrow-line source", which the 21 A_eff/(g_B L_eff) threshold assumes; added | should fix: fixed 31f67f0
ec-optical-u1-L4, u2-L1, u2-L3, u2-L4, u3-L4 | figs | sources line kept chapter notes in place of titles ("Gerd Keiser (dispersion and nonlinear effects in optical fibers.)", "Gerd Keiser (power launching and connectors.)"), u1-L4 without Saleh and Teich, who cover photonic crystals; now authors and titles from the book's sources list | cosmetic: fixed 322d54d, bd0f422, d3a46df, 31f67f0, e023d1d
ec-optical-u2-L1 | recap, trap2 | recap says n = 1.53 at 850 nm, the trap 1.55; both are book values from different chapters | cosmetic: left
ec-optical-u3-L2, u3-L3 | figs | sources line carries titles plus chapter notes ("Optical Fiber Communications: lasers, power launching and connectors"); readable, left | cosmetic: left

Count: 1 must fix and 5 should-fix fixed in 3 lessons, 5 cosmetic fixed, 2 cosmetic left; book items beyond the
lesson ones fixed: the u1 1.4 trap wording, the u2 2.5 heading and 2.6 WE2 rounding, and seven university
sentences. Clean: u1-L1, u1-L3, u2-L2, u3-L2, u3-L3. Patterns: every number error was inherited from the book (an
intermediate rounded before the next step: 56.5, 1.4882, 790.9); the figs-note generator again kept chapter notes in
place of source titles in five of twelve lessons.

## Optical Fiber Communication fact review B (Nov 2026)

Audited 21 Nov 2026: all 9 lessons on the branches lesson/ec-optical-u4-L1 … u6-L4 (u4 L1–L3, u5 L1–L2, u6 L1–L4),
every scene's narration and on-screen text against the library books books/ece/ec-optical/ec-optical-u4..u6.html on
main, each lesson's sheet once and every bookfig scene against its book figure. Recomputed in python every worked
example, model answer, trap, picture number and recap number: quantum efficiency, responsivity and cutoff wavelengths,
PIN transit and RC bandwidths, APD gain, excess noise and optimum gain, shot, dark and thermal noise currents and SNR,
receiver sensitivity, Q and BER = ½ erfc(Q/√2), analog CNR, power and rise-time budgets, cut-back attenuation, NA,
WDM channel spacing and comb width, coupler excess, insertion and directivity losses, Bragg grating period, EDFA gain,
OSNR and power conversion efficiency, soliton dispersion length, peak power and soliton period (the N = 1 pulse checked
with a split-step NLS run), SONET/SDH frame rates and payloads, and AAL5 padding and cell counts. Every number in the 9
lessons is right; every "Don't write" is wrong and every "Write" right; every exam question shows the givens its answer
uses; u6-L3 and u6-L4 figure titles and captions are whole on screen. No lesson narrates or draws a college,
university or unit/lesson number; the "Only a few universities teach …" lines are in the u4 book only.
Book fixes 8aa75f1 on main (check_book.py --render OK on u4, u5 and u6): u4 4.1, 4.4 and 4.6 "Only a few universities
teach this as a topic of its own" → "Some syllabi cover this as a topic of its own"; u5 5.1(b) noise total 2.77 × 10⁻¹⁶
A² is 95 % thermal (was 96 %); u5 5.4 WE2 bandwidth-length product prints 178.3 MHz (B_opt before rounding) × 2.0 km =
357 MHz·km (was 178 × 2.0 = 357). No lesson uses those three. Fixed lessons rebuilt with --revoice (no line re-voiced:
every fix is on screen); each --check OK, cuecheck 0 late cues, sheet 0 page errors, 0 cue failures, 0 text outside
the safe area, play-through OK; the build's .bumper.mp3 copy, committed by mistake in five branches, removed in the
follow-up commit.

lesson | scene | what's wrong | severity
--- | --- | --- | ---
ec-optical-u4-L2, u4-L3 | figs | sources line "Gerd Keiser (Optical Fiber Communications), the chapters on photodetectors and on optical receiver operation", a chapter note and one book of the four; now the book's four textbooks by author and title | cosmetic: fixed 2d30d29, ea9eae8
ec-optical-u4-L1 | figs | sources line lists three of the book's four textbooks (Saleh and Teich, Fundamentals of Photonics, left off) | cosmetic: fixed 70b022b
ec-optical-u6-L1 … u6-L4 | figs | sources line lists Keiser and Senior only; Agrawal (amplifiers, solitons) and Ramaswami, Sivarajan and Sasaki (networks) left off | cosmetic: fixed e174dea, 5d306b5, 8383bc9, 2ffeae7
ec-optical-u5-L1 | every scene header | kicker "OPTICAL FIBER COMMUNICATION · POINT-TO-POINT LINKS AND THE POWER…", the title cut at the engine's 70 characters; now "… · POINT-TO-POINT LINKS AND POWER BUDGET" (67) | cosmetic: fixed 920df08

Count: 0 must fix, 0 should fix; 8 cosmetic fixed in 8 lessons, 0 left; 4 book items fixed (the three known ones,
none in a lesson). Clean: u5-L2 entirely, and every lesson on facts, pictures and bookfigs. Patterns: the figs-note
generator again kept a chapter note or a subset of the book's sources in place of the full list; the engine cuts a
long kicker at 70 characters, so a long title needs a short kicker written into META.

## Analog and Digital Communication fact review B (Nov 2026)

Audited 21 Nov 2026: the 9 lessons on the branches lesson/ec-comm-u5-L1 … u7-L3 (u5 L1–L3, u6 L1–L3, u7 L1–L3), every
scene's narration and on-screen text against the library books books/ece/ec-comm/ec-comm-u5..u7.html on main, each
lesson's sheet once. Recomputed in python every worked example, model answer, trap, picture number and recap number:
ISI sample −0.5 and D = 0.5, the α = 0.5 eye (worst +1 sample 0.785 at 0.1T, 0.535 at 0.2T; α = 0.25: 0.652, 0.289),
raised cosine tails at 2.5T (0.127, 0.087, 0.017, 0), the NRZ pulse after a 0.4/T band (0.21 at T); the 3-tap ZF taps
(−0.2273, 1.1364, −0.3409), new ISI −0.0455 / −0.1023, D 0.148, noise gain 1.459 (1.64 dB), LMS errors 0.25 → 0.0099,
Gram-Schmidt points and distances; matched filter 2E/N₀ = 1000 (30 dB), 0.8T loss 1.94 dB, Q(√20) = 3.87e-6, 9.59 dB for
1e-5, on-off 7.83e-4, decision distances 0.500 / 0.806 / 1.360, precoded duobinary and the unprecoded error run
(1, 0, 1, 0, 1, −1, 2, −1), 4-PAM 3.51e-3 and 13.75 dB; BFSK h = 1, Carson 30 kHz, tone correlation at 7.5 kHz spacing
−0.246 (−0.212 difference term, −0.034 sum term), BPSK 25° error 2.53e-5, BPSK at 7 dB 7.73e-4, the four receivers at
10 dB, DPSK 1101 encode/decode; QPSK/8-PSK/16-PSK distances 1.414 / 0.765 / 0.390, 16-PSK penalty 13.1× (11.2 dB),
16-QAM 7.02e-3 / 1.75e-3, MFSK union bounds at 8 dB (6.0e-3, 5.7e-4, 4.8e-5, 3.8e-6), MSK tones and main lobe;
BPSK/MSK PSD at 2.5Rb (−17.9 / −37.8 dB), Gp 128 (21.07 dB), Mj 14.07 dB (25.5×), OFDM 312.5 kHz / 4.0 µs / 20 % /
96 and 54 Mb/s; H = 1.75 (0.527 hartley), Huffman L̄ 2.2, H 2.1219, η 96.45 %, σ² 1.36 / 0.16, BSC I 0.531 / 0.456;
Shannon-Hartley 30.9 / 20.6 kbit/s (dB-as-ratio slip 15.4), C(0.01) 0.919, repetition Pb 2.98e-4, (7,4) encode
1011010 and syndrome 111, cyclic remainders 001 / 110 / 011, x⁷ + 1 factors, Viterbi trellis metric 1, BCH (15,7)
121 ≤ 256. Every "Don't write" is false under each common convention and every stated wrong result is what the mistake
gives; every exam question shows the givens its answer uses. No lesson names a college or a unit/lesson number.
Book fixes bd252f4 (check_book.py --render OK on u5, u6, u7): u5 Fig 5.2.1 "opening 2 (noise margin)" on two lines
inside the eye frame (it ran past the frame and past the viewBox); u6 Fig 6.3.1 caption: the under-1-dB gap of DPSK
and non-coherent BFSK holds below about 10⁻⁴ (1.1 dB at 10⁻³, 1.6 dB at 10⁻²); u7 7.3 Check yourself: I ≥ 0 because
conditioning cannot raise average uncertainty (the pointwise terms can be negative), I ≤ H(X) because H(X|Y) ≥ 0;
u7 7.4 Check yourself 10<sup>1.7</sup> (was 10<sup>1</sup>.7). u5 5.6 WE "10^(10/10)": the book has the sup tag and
renders it; only the text extraction lost it, no fix. Fixed lessons rebuilt with --revoice (u6-L1: scenes 17 and 20
voiced again; the rest reused every line); each --check OK, cuecheck 0 late cues, sheet 0 page errors, 0 cue failures, 0 text outside the safe area, play-through OK (the remaining notes are book figures under half the stage).

lesson | scene | what's wrong | severity
--- | --- | --- | ---
ec-comm-u6-L1 | bookfig (17), recap | "Each no-phase receiver sits under one decibel to the right of its coherent partner" and "envelopes or DPSK cost under one decibel": true below about 10⁻⁴ only; the figure runs to 10⁻¹, where the gap is 2.9 dB (1.1 dB at 10⁻³). Now "At low error rates, …" in both lines (book caption too) | should fix: fixed 64222f4
ec-comm-u5-L2, u5-L3 | figs | sources line "John G. Proakis and Masoud Salehi (signal space and error probability); B. P. Lathi and Zhi Ding (eye patterns and digital carrier modulation)": chapter notes as titles; now the three textbooks by author and title | cosmetic: fixed 29cc986, 87cafc5
ec-comm-u7-L2, u7-L3 | figs | sources line "Lathi and Ding (channel capacity and error-control coding); Simon Haykin (4th edition: information and coding theory, …)": chapter notes as titles; now by title, with Cover and Thomas (u7-L2) and Lin and Costello (u7-L3) from the book's list | cosmetic: fixed 9ae9310, 4c553ed
ec-comm-u5-L1 | bookfig (9) | "opening 2 (noise margin)" ran across the eye frame and past the right edge of the figure (book too) | cosmetic: fixed 963a55f
ec-comm-u5-L2 | notebook (6) | "ZF: v₀ = 1 and vₘ = 0 for \|m\| ≤ N" includes m = 0; now "0 < \|m\| ≤ N" | cosmetic: fixed 29cc986
ec-comm-u5-L2 | pq/pa (Q2) | "h0 = 1, h1 = 0.4 … (c0, c1) … v0, v1, v2" with plain digits for subscripts; now h₀, c₀, v₂ … | cosmetic: fixed 29cc986

Count: 1 should-fix fixed in 1 lesson, 6 cosmetic fixed in 5 lessons; 4 book items fixed (u5 figure label, u6 caption,
u7 two answers). Writer-known items checked: u7 7.3 I ≥ 0 reason (book fixed; u7-L1 Q1 already gave the right reason),
u5 5.6 superscript (renders), u5 Fig 5.2.1 label (fixed), generator sources line (fixed in u5-L2, u5-L3, u7-L2, u7-L3;
right in u5-L1, u6-L1, u6-L2, u6-L3, u7-L1). Clean on facts: u5-L1, u5-L2, u5-L3, u6-L2, u6-L3, u7-L1, u7-L2, u7-L3.
Patterns: a figure caption's "less than 1 dB" said without its error-rate range (book and lesson); the figs-note
generator again kept chapter notes in place of source titles.

## Antennas, RF and Microwave Engineering fact review B (Nov 2026)

Audited 21 Nov 2026: the 13 lessons on the branches lesson/ec-antenna-u2-L1 … L4, u3-L1 … L3, u5-L1 … L3 and
u6-L1 … L3, every scene's narration and on-screen text against the library books books/ece/ec-antenna/ec-antenna-u2, u3,
u5 and u6.html on main, each lesson's sheet once. Recomputed in python every worked example, model answer, trap, picture
number and recap number: u2 Hertzian dipole Rr 0.877 Ω, Prad 0.439 W, |E| 62.8 mV/m, D 1.5 / 6.00 (7.78 dBi),
41253/90² = 5.09, G 1.30 dBi, Q 0.316 Ω / 0.151 V/m; ηrad 0.497, G −1.28 dBi, Ae 0.0593 m², PLF 20 / 15 / 10 µW,
near field 1.82 m, far field 28.8 m (57.6 m at 24 GHz), 0.48 / 4.8 m, G 12.55 dBi, Ae 0.0143 m²; λ/2 dipole 1.41 m,
60 mV/m, 4.77 µW/m², monopole 0.75 m, 1.414 A, 84.9 mV/m, loop Rr 3.8 mΩ (61 mΩ trap), η 7 %, ferrite leff 7.9 mm,
Voc 7.9 µV, 5.5e-7 Ω, folded 292 Ω, Γ −0.0135, VSWR 1.03, RL 37.4 dB, plain 4.11 / 4.3 dB; Voc 0.955 mV, 1.56 nW,
Aem 1.07 m², 10.7 µW, −19.7 dBm, FSPL 80.05 dB, Pr −62.05 dBm, M 28 dB, hop 62.95 − 140.04 + 34.95 − 2 = −44.14 dBm,
leff 0.318 m, Voc 0.637 mV. u3 pair nulls 0°, 60°, 120°, 180°, FNBW 47.2°, HPBW 26.3° / 20.3° / 69.3°, D 5 / 10,
Chebyshev x0 1.2933, 1.3988, 2.25, 2.7024, currents 1 : 1.609 : 1.932, steer −155.9°, AF 3.346; Yagi 300 / 282 / 270 mm,
LPDA 14.17 → 16 dipoles, βd 54°, horn Ae 0.0040 m², G 55.9 (17.5 dBi, trap 111.7 / 20.5 dBi), 21.0° / 20.1°, 10.7 / 11.1
cm, dish 15 791 × 0.6 = 9475 (39.8 dBi), 1.75° / 3.5°; patch W 38.04 mm, εeff 4.086, ΔL 0.739, L 29.44 mm, λg 61.84,
trap 62.5 mm, R ≥ 6 m, G(test) 20 / 20.4 dBi, fc 10.02 MHz, MUF 19.48 MHz, skip 668 km, OWF 16.6 MHz, Q2 W 23.7 mm.
u5 spiral Z 8.50 + j36.1, 2.87 nH, fSR 3.56 GHz, Q 6.28 → 4.25, varactor 1.283 / 0.567 / 2.26 / 1.50, Q 31.2, MIM Q 15.9;
Friis 1.585 + 0.470 + 0.0285 = 2.083 (3.19 dB), 314 K, −90.8 dBm; IIP3 10 dBm, OIP3 30 dBm, P1dB 0 dBm in / 19 out,
SFDR 56.2 dB; LO 945 MHz, image 990, α 9.60 (19.6 dB), 5 stages 98.2 dB, EIRP 26 dBm (398 mW), leak −22 dBm,
Ls 0.25 nH, Lg 14.41 nH, Qin 2.21, trap 1.57 nH / 314 Ω, LO 2.5 / image 2.6 GHz; mixer 2.55 / 2.65 GHz, 16.1 dB,
−33 dBm, spurs, PDC 0.99 W, ηD 25.3 %, PAE 20.2 %, class B 39.4 % / A 12.6 % (trap 19.7 %), Leeson floor −168 dB,
−125.6 / −75.6 dBc/Hz, 20 log 200 = 46 dB, half-IF 922.5 MHz. u6 R 18.6 km, cτ 300 m, ΔR 150 m, trap 37.2 km,
Rmax 38.8 km, 8 MW for ×2, 2.1× trap, plate 13 963 m² (41.4 dBsm), sphere ka 118, 9 km / 75 m, 6.7×; Tr 1.333 ms,
Runamb 150 / 120 km, folded 50 / 80 km, Pav 1 kW, fd 1949 Hz (trap 975), beat 100 kHz, 60 m, 20 m/s, blind 15 / 18.75 /
75 m/s, |H| 1.18 / 1.732, Q2 75 km, Q3 45 / 20 km; monopulse 0.12 → 0.0667° → 1.164e-3 rad → 23.3 m, Q2 0.025°,
N 4.00e-14 W, S/N 2.5, N0 4e-20, E 1e-19 J, E/N0 2.5, 2E/N0 5.0 (7.0 dB), CFAR α = 16(10^(4/16) − 1) = 12.45,
chirp 50 µs × 5 MHz → 30 m, duplexer 70 dB (+80 → +10 dBm), dish 1.75°, G 8685 (39.4 dB), Pav 1 kW. Every "Don't
write" is false under each common convention and every stated wrong result is what the mistake gives; every exam
question shows its givens; every claim is in the book; ribbon2 equals the calc scenes in all 13 lessons; no college
names, no unit or lesson numbers (u6-L3's next card reads "Revise from the start"). Fixed lessons rebuilt with --reuse
(narration unchanged, so --revoice would only re-encode the voice); each --check OK, cuecheck 0 late cues, sheet 0 page
errors, 0 cue failures, 0 text outside the safe area, play-through OK. Book fix (check_book --render OK): u5 Fig 5.3.1
"wanted tone, slope 1" moved above the wanted line, clear of "40 dB = −40 dBc", and "IM3, slope 3" moved off the IM3 line.

lesson | scene | what's wrong | severity
--- | --- | --- | ---
ec-antenna-u2-L1 | figs (sources) | credits Balanis for "the Friis equation", which this lesson does not teach; now Balanis (radiation integrals and the infinitesimal dipole, fundamental antenna parameters) | should fix: fixed 6b808f0
ec-antenna-u2-L4 | figs (sources) | credits Kraus and Marhefka for "beam solid angle and directivity", not taught here; now Pozar (effective area and the Friis formula), as the book's list gives | should fix: fixed 94713f0
ec-antenna-u3-L3 | figs (sources) | Balanis and Kraus by title only; Kraus covers arrays, Yagi and horns, not this lesson, and the propagation source is missing; now Balanis (microstrip antennas, measurements) and Saunders and Aragón-Zavala (propagation mechanisms) | should fix: fixed c49ec89
ec-antenna-u6-L2 | figs (sources) | "Mark A. Richards (detection and antennas)" drops Scheer and Holm and names topics not taught; Mahafza's "detection" not taught; now Richards, Scheer and Holm (Doppler and clutter) and Mahafza (waveforms and PRF worked numerically) | should fix: fixed 63ee299
ec-antenna-u5-L2 | figs (sources) | book titles lowercased ("RF microelectronics", "microwave engineering", "CMOS radio-frequency integrated circuits") | cosmetic: fixed b4cfaf5
ec-antenna-u2-L3 | pa (Q2 board) | "λ = 3 × 10⁸ / 3 × 10⁸" reads as (3 × 10⁸ / 3) × 10⁸; now "3 × 10⁸ / (3 × 10⁸)" | cosmetic: fixed 874a621
ec-antenna-u5-L1 | bookfig (two tones, IM3) | the lesson's re-cut of Fig 5.3.1 already keeps "wanted tone, slope 1" clear of "40 dB = −40 dBc"; "IM3, slope 3" just touches the IM3 line | cosmetic: no change
ec-antenna-u5-L1 | bookfig (4, 5, 10) | sheet notes the figures fill 23 to 49 % of the stage | cosmetic: later
ec-antenna-u6-L2 | hookArt (1) | "Hills echo thousands of times louder": the book's clutter is 40 to 60 dB above the aircraft echo, so thousands is the low end; kept | cosmetic: no change

Count: 0 must fix; 4 should-fix fixed in 4 lessons (all the sources note), 2 cosmetic fixed, 3 cosmetic left; 1 book
figure fixed. Writer-known items checked: u5 Fig 5.3.1 overlap (book fixed; the lesson's own cut was already clear);
u2 Friis credit (fixed in u2-L1 and u2-L4; u2-L2 and u2-L3 right); ribbon2 equals the calc scenes everywhere;
generator sources note (fixed in u2-L1, u2-L4, u3-L3, u5-L2, u6-L2; right in the other 8); every bookfig matches its book
figure and every picture's numbers check. Clean on facts: all 13. Patterns: the figs-note generator again credits a
book for a topic of another lesson of the same unit (Friis in u2-L1, detection in u6-L2) or drops co-authors and titles.

## Mass Transfer Operations fact review (Nov 2026)

Audited 21 Nov 2026: all 22 lessons on the branches lesson/ch-mass-u1-L1 … u7-L3, every scene's narration and on-screen
text against the library books books/chem/ch-mass/ch-mass-u1..u7.html on main, and each lesson's lesson_sheet.py sheet
(all 22: 0 page errors, 0 cue failures, 0 text outside the safe area). Recomputed in python every worked example, model
answer, trap, picture number and recap number: Fick fluxes and Fo = 0.379, Stefan tube and naphthalene (vapour pressure
11 Pa, D 6.1e-6 m²/s), ethanol–water D 1.24e-9, film / penetration / renewal k_L, Hatta 14.1, CO₂ H 1650 atm, Y–X
operating lines, L_min, Kremser, N_OG 4.74 by log mean and by 1/A, HTU 0.30 m, adiabatic temperature rise, flash
V/F 0.50, Rayleigh 15.6 mol and 0.556, McCabe-Thiele and Ponchon-Savarit (Δ_D 89.1, Δ_B −26.6), lever rule 147.3 kg,
cross- and counter-current extraction, Shanks E^N, Langmuir 40.0 / 1.50 and Freundlich fits, ΔG*/kT, psychrometric Y,
v_H, c_s, H, mixing, Merkel KaV/L 1.23 by Simpson, drying times 6.67 + 5.49 h, through-circulation 3.3 h, rotary dryer
9388 kg/h, D 1.3 m: correct except the lines below. Every "Don't write" is wrong and every "Write" right; ribbon2 equals
the calc scenes everywhere (u3-L4, u5-L1, u5-L2, u6-L1 number examples per part); every next card names the next
lesson's first chapter and u7-L3 reads "Revise from the start"; no college or city names in books or lessons; mole
ratios and mole fractions kept apart; log means right. Book fixes ea2038b on main (check_book.py --render OK on u1 … u7,
Python playwright 1.63.0): u1 ln 0.3927 = −0.9347; u2 D/(πt) in m²/s², Fig 2.9.1 caption (A falls to a quarter in a
tenth of the film, near zero by a third); u3 ex 3.7 acetone (the figure's axes), "richer in acetone", arithmetic mean
0.01133; u4 Fig 4.2.1 and 4.6.1 panel lines spaced, Fig 4.3.1 dashed line at x₂ = 0.20; u5 E/M = 0.6697; u6 Freundlich
q at 10 mg/L from the fitted log line (46.3; the rounded 22.7 × 10^0.311 gives 46.5), ΔG*/kT 79.8; u7 dew point 12.8 °C,
Fig 7.3.1 slope −c_s/λ, ex 7.5 and Fig 7.5.1 gaps 33.5 and 48.2 and E 0.0109 kg/s, Fig 7.6.1 X* on the drying curve,
7.7 third example numbered 3; four "only a few universities" lines reworded (u1, u3, u5 ×2). Known items kept: Fig 7.8.1
ln 8.3 (the temperature ratio 32.4/3.9 from the figure's own numbers; 8.5 is the humidity ratio; both give 2.1),
7.9 Q₃ 2878 kJ/h (15.3 × 4.18 × 45; 2879 only with the unrounded 15.306). Fixed lessons rebuilt with --revoice (only
changed lines voiced; "kilopascals" added to u1-L2, u4-L1 and u7-L1 .pron.json), each --check OK, cuecheck 0 late cues,
sheet 0 page errors, 0 cue failures, 0 text outside the safe area, play-through OK.

lesson | scene | what's wrong | severity
--- | --- | --- | ---
ch-mass-u7-L1 | bookfig, notebook, calc, trap2, figs (4–8, 16, 28) | dew point at p_A = 1.48 kPa said and shown as 12.7 °C; it is 12.8 (12.82); voice and screen (same in the book) | must fix: fixed 58454cd
ch-mass-u4-L1 | pq (Q2) | "Pure vapor pressures, one hundred and fifty kilopascals" is heard as 150 kPa; now "of one hundred kilopascals and fifty kilopascals" | should fix: fixed ef6d975
ch-mass-u3-L3 | bookfig, calc (11, 13, 14) | worked example labelled SO₂ on screen while the notes' figure says acetone; now acetone (the book's example text was SO₂: fixed to acetone) | should fix: fixed 8660813
ch-mass-u5-L1 | bookfig (5) | Fig 5.1.1 copy "E/M = RM/RE = 0.669" with 147.3 kg; 0.669 × 220 = 147.2, the ratio is 0.6697 (same in the book) | should fix: fixed 5544543
ch-mass-u6-L2 | bookfig, figs (17, 29) | ΔG*/kT at S = 1.5 shown as 79.9; with the example's kT at 298.15 K it is 79.8 (same in the book) | should fix: fixed 07b42bc
ch-mass-u1-L1, L2, L3, u3-L1 … L4 | figs (sources) | sources list the edition and chapter note instead of the title ("Robert E. Treybal (3rd: Diffusion and …chapters.)"); now the titles with the edition | should fix: fixed b644425, 78c123c, 6af13fe, 1e072ae, e8eff4c, 8660813, 8799b5b
ch-mass-u4-L1 | bookfig (15) | Fig 4.3.1 copy: dashed x₂ line at 0.22, not 0.20 (same in the book) | cosmetic: fixed ef6d975
ch-mass-u4-L2 | bookfig (17, 18) | Fig 4.6.1 copy: panel subscripts H_ΔD and h_D touch the next line; lines spaced (same in the book) | cosmetic: fixed 4aa1fb4
ch-mass-u6-L1 | bookfig (9) | Fig 6.2.1 copy labels Freundlich 22.7C^0.311 beside 46.3 (the rounded constants give 46.5); book now derives 46.3 from the fitted log line | cosmetic: no change
ch-mass-u3-L3 | bookfig (11) | Fig 3.7.1 copy: panel N_OG and H_OG lines crowd each other | cosmetic: later
ch-mass-u1-L3 | trap2 | "about 10 % low" is the local error at y_A = 0.1; the book's film example gives 6 % | cosmetic: no change
ch-mass-u2-L1 | bookfig (10) | sheet notes the figure fills 41 % of the stage | cosmetic: later

Count: 1 must fix and 5 should-fix (one of them in 7 lessons) fixed in 13 lessons, 2 cosmetic fixed, 4 cosmetic left;
about 30 book lines fixed in 7 books. Clean on facts: u1-L1 … L3, u2-L1 … L3, u3-L1, u3-L2, u3-L4, u4-L3, u5-L2, u5-L3,
u6-L1, u6-L3, u7-L2, u7-L3 (16). Patterns: as in earlier reviews, bookfig copies carry the book's figure errors
verbatim (every figure item here was a book error first), and the generator's sources note took the text after the
title when a book's source line carried an edition note.

## Design of Reinforced Concrete Structures fact review (Nov 2026)

Audited 21 Nov 2026: the 20 lessons on the branches lesson/ce-rcc-u1-L1 … L3, u2-L1 … L3, u3-L1 … L3, u4-L1 … L3,
u5-L1 … L4 and u6-L1 … L4, every scene's narration and on-screen text against the library books
books/civil/ce-rcc/ce-rcc-u1 … u6.html on main, each lesson's final .js and its sheet once. Recomputed in python every
worked example, model answer, trap, picture number and recap number: u1 Ec 25 000, fcr 3.5, Mcr 27.2 kN m, 0.87fy/Es +
0.002 = 0.0038 (Fe500 0.00418), creep 0.000924 / Ece 9615, WSM m 13.33, k 0.289, j 0.904, Ast 494 / 515, σcbc 6.80,
σst 221, MR 37.8 kN m; fck 25.4 → M25, target 31.6 / 29.95, Qk 3.39, seven combinations (114 largest, −9 reversal),
0.446fck, 0.87fy, C 217.8 kN, xu 105.2 / 160.3, Mu 88.4, ULM 226 kN m (safety 2.5), Mu,lim 160.6 / 0.138. u2 xu,max
0.53 / 0.48 / 0.46, Ast 941, Mu 111.0, Mu,lim 300.6 / 271.1, over-reinforced fs 392.4 → 365.8; doubly 215.57 + 34.43,
fsc 352.1, Asc 217.3, Ast 1707.6, Mu 332.5; T-beam bf 2186, xu 38.07 → Ast 2074.6, web case 462.1; SP 16 pt 0.618 →
926, doubly 0.174 / 1.366 %; Icr, Mcr, fs 0.58fy × 1048/1257 = 200.7 (885 → 169.5), kt 1.07 / 1.25, crack widths.
u3 σ1, τv 1.09, τc 0.61, Vus 79.35, sv 300 / 200 zones to 0.91 m, Mt 52.94, Me1 202.94, Ve, Ld 645 / 806, anchorage,
cut-off 52.0 + 54.4 = 106.4 kN, laps, bar schedule 64.6 / 11.6 kg. u4 one-way 13.65 kN m, two-way αx/αy (Tables 26 and
27), balcony 11.25 kN/m → 9.90 kN m, continuous ±12.96 / 11.18, stair 32.47 kN m, slope factor 1.1345, flat slab
M0 351.3, 57.1 / 19.0 / 24.6 / 16.4, punching 0.946 / 0.333 (1.32 without the drop), yield lines 25.23 / 17.84 kN/m².
u5 le, slenderness, emin, May 25.92, Puz 1579.5, k 0.309, tied 2075.3 kN, helix 1.05, interaction (Pu emin 28.4), biaxial
αn 1.646 / 1.506, sums 1.31 / 0.87, footings (pad 2.7 × 2.5, moment 400.3, combined 380.25 / 270), wall Ka 1/3, Pa 60.75,
stem 107.2 kN m / 1394 mm², tanks. u6 stresses −2.5 / 12.5, losses 49.3 + 78.9 + 58.5 = 186.8 (m 6.166), 8 strands,
963.8 kN, 214.6 mm, friction 1098.9 kN, draw-in 13.89 m, load balancing 7.2 / 2.55 kN/m, transfer and service stresses
(e 137 to 235 mm), fpb 1618.2, Mu 212.8 kN m, end block 25 ≤ 32, Fbst 170 / 200 kN, concordant cable (primary +50 kN m),
λ and PPR. Every "Don't write" is wrong and every "Write" right; ribbon2 equals the calc scenes in all 20 lessons; every
sources line is whole; every bookfig shows a whole figure; no college or city names, no unit or lesson numbers in any
lesson, and no lesson narrates or draws "few universities". Fixed lessons rebuilt with --revoice (changed lines voiced
again, the rest kept); each --check OK, cuecheck 0 late cues, sheet 0 page errors, 0 cue failures, 0 text outside the
safe area, play-through OK. Book fixes on main in e7565f2 (check_book --render OK for u1 to u6), listed in the table
as "book".

lesson | scene | what's wrong | severity
--- | --- | --- | ---
ce-rcc-u2-L3 | outro (next card) | names the next unit's title "Shear, torsion and bond", not the next lesson's first chapter; now "Behaviour of RC beams in shear", voice "the behavior of beams in shear" | must fix: fixed 734a791
ce-rcc-u5-L4 | outro (next card) | names the unit title "Introduction to Prestressed Concrete"; now the first chapter "Basic principles and advantages of prestressing", line re-voiced | must fix: fixed 6be0194
ce-rcc-u6-L4 | outro (next card) | last lesson's card reads "Course complete"; now "Revise from the start", voice "now revise it from the start" | must fix: fixed ba151b3
ce-rcc-u2-L3 | bookfig, calc 6, calc 7, trap, pa 1 | fs = 0.58 × 415 × 1048/1257 = 200.7 (shown 200.8) and × 885/1257 = 169.5 (shown 169.6); calc 7 now shows Ast req 885 that answer 3 uses; book 2.6 too | should fix: fixed 734a791, book
ce-rcc-u1-L2 | calc 7 and 8 (ULM example) | steel "0.0074 > 0.0021: under-reinforced" takes Fe415's yield at fy/Es; HYSD reaches fy at fy/Es + 0.002 = 0.0041 (the lesson before teaches this); book 1.3 too | should fix: fixed 5ea7f06, book
ce-rcc-u3-L1 | trap (stirrups) | Write card "ceiling on τv = 1.19" for the τv = 1.09 of the example | should fix: fixed 731e142
ce-rcc-u3-L1 | bookfig (stirrup zones) | sixth 200 mm stirrup drawn at 1.05 m, past the 1.0 m change; the 300 mm zone now starts at 1.15 m; book Fig 3.2.1 the same | should fix: fixed 731e142, book
ce-rcc-u3-L3 | pq/calc 7 and 8 (cut-off) | shear check uses 2-legged 8 mm stirrups @ 300 (54.4 kN) the question never gave; question now gives them, stage "concrete 52.0 + stirrups 54.4 = 106.4 kN" | should fix: fixed 2ac8773
ce-rcc-u5-L2 | calc 8 and 9 (biaxial) | capacities 136.7 / 183.5 kN·m depend on d′ but the question gave no cover or ties; now "40 mm cover, 8 mm ties" (strain compatibility 136.1 / 182.9, within chart reading) | should fix: fixed 4b45661
ce-rcc-u5-L4 | calc 7 and 8 (wall) | stem steel 16 @ 140 needs grade, cover and the vertical back face, none given; question now gives M20, Fe415, vertical back face, cover 50 mm, hint d = 300 − 50 − 8; book 5.7 question gets M20, Fe415, cover 50 mm | should fix: fixed 6be0194, book
ce-rcc-u6-L4 | calc 8 (concordant check) | "P e = −50 kN·m … sagging" mixes signs; now "tendon 50 above: primary P e = +50 kN·m (sagging)"; book 6.8 step 7 too | should fix: fixed ba151b3, book
ce-rcc-u2-L2 | calc 13 (flanged) | "Ast = 749,600 / 361.05 = 2074.6": the force is 749,050 N (xu 38.07 unrounded); book 2.4 too | should fix: fixed 4e0fce7, book
ce-rcc-u2-L2 | pq 2 | "Use Table F" while fsc = 353 N/mm² appeared only in the answer; the question now gives fsc = 353 at d′/d = 0.10 | should fix: fixed 4e0fce7
ce-rcc-u3-L2 | outro (next card) | "Lap splices and curtailment" cut short; now the whole title "Lap splices and curtailment of bars" | cosmetic: fixed 2b71cbc
ce-rcc-u2-L2 | calc (SP 16) | 0.618 × 300 × 500/100 shown 926 (927 by hand; 926 from the unrounded pt 0.6175) | cosmetic: no change
ce-rcc-u2-L2 | calc (doubly) | fsc Asc taken without deducting the displaced concrete (the book's convention) | cosmetic: no change
ce-rcc-u5-L1 | calc (reduction factor) | Pb 349.4 from the book's compression-bar force 188.1 kN; strain compatibility gives 348.1; k 0.309 either way | cosmetic: no change
ce-rcc-u5-L2 | pa 2 | 0.465 + 0.354 shown 0.819 (0.818 unrounded) | cosmetic: no change
ce-rcc-u4-L1, u6-L1, u6-L2 | figs (sources) | lines end ".)" | cosmetic: no change
book u1 | 1.3 ex2, Fig 1.7.1 caption, 1.7 lead | "0.542 × 20 × 300 = 3254" (3252; 0.5424 gives 3254); yield strain 0.0021 → fy/Es + 0.002 = 0.0041; caption "yield strain of 0.0038" → the strain at which Fe415 reaches 0.87fy; "Only a few universities derive…" reworded | should fix: fixed e7565f2
book u2 | 2.4, 2.5, 2.6, two leads | 749 600 → 749 050; check xu 126.0 (was 126.3), Mu 152.1 (was 152.6, also the answer); fs 200.7 / 169.5; two "only a few" sentences reworded. The 2.6 figure's source line renders whole in the book and the lesson (checked at full size): no change | should fix: fixed e7565f2
book u3 | Fig 3.2.1, two leads | sixth close stirrup at 1.05 m; two "few syllabi" sentences reworded | should fix: fixed e7565f2
book u4 | Fig 4.3.1, 4.2, 4.4 trap, 4.5 step 9, two leads | balcony w 12.0 → 11.25 kN/m (figure and caption; 9.90 kN·m needs 11.25); "My(+) 146, raised to the minimum 144" → "just above"; slope-factor trap 13 % → 11.8 %; τv without the drop 1.33 → 1.32; two "few syllabi" sentences reworded | should fix: fixed e7565f2
book u5 | 5.1, 5.2, 5.3, 5.7, 5.8, two leads | Puz 1579.6 → 1579.5 (k 379.5/1230.1); 2075.4 → 2075.3 kN; Pu emin "= 0.0" → 28.4 kN·m; wall question gets M20, Fe415, cover 50 mm; tank "1.5 m below the top" → "above the base"; two "few syllabi" sentences reworded. 5.3 WE2 exponents 1.646 / 1.506 are already superscripts in book and lesson: no change | should fix: fixed e7565f2
book u6 | 6.2, 6.6, 6.8, one lead | m 6.17 → 6.166 in the loss products (49.3, 78.9 come from it); service bottom 3.12 → 3.13; primary moment −50 "sagging" → −P e = +50 kN·m sagging; "Only a few universities teach the systems" reworded | should fix: fixed e7565f2

Count: 3 must fix (next cards) fixed in 3 lessons; 10 should-fix fixed in 8 lessons; 1 cosmetic fixed, 5 cosmetic left;
book fixes in all six books (e7565f2), with the 11 "only a few universities / syllabi" sentences reworded and no city
names found in any book or lesson. Writer-known items checked: all of the brief's u1 to u6 items confirmed and fixed,
except u2's 2.6 figure source line (whole in book and lesson) and u5's 5.3 WE2 exponents (already superscripts).
Clean on facts: u1-L1, u1-L3, u2-L1, u4-L1, u4-L2, u4-L3, u5-L1, u5-L3, u6-L1, u6-L2, u6-L3 (11 of 20). Patterns:
the next card took the unit title instead of the next lesson's first chapter at unit ends (u2-L3, u5-L4) and the last
lesson missed "Revise from the start"; worked examples leaned on givens that only the book's earlier chapter states
(stirrups, cover, grades).

## Surveying and Geomatics fact review (Nov 2026)

Fact review of the 22 Surveying and Geomatics lessons (u1-L1 … u7-L3, engine v4.6) against the library books on main.
Every worked example, model answer, trap, drawn number and recap was recomputed in python: chain and tape
corrections, scales and shrunk sheets, bearings and local attraction, latitudes and departures, Bowditch, coordinate
area, HI and rise-and-fall booking, two-peg test, curvature 0.0673d², reciprocal levelling, contour interpolation and
capacity, theodolite collimation tests, single- and double-plane trig levelling, stadia (K 100, C 0.400: D 122.85,
V 17.70), triangle solution, weighted means and least squares, simple and vertical curves, total station and EDM,
GNSS pseudorange, DOP, CEP and 2DRMS, LiDAR range and spacing, drone GSD, setting out, sounding and shaft transfer,
Wien's law, photon energy, Rayleigh 1/λ⁴, path-radiance correction, NDVI, pushbroom pixel and IFOV, quantisation,
mixed pixels, photo scale and area scale, linear stretch, error matrix and kappa 0.725, buffers and pipe lengths,
raster and vector storage, RMS of residuals, UTM zone and grid length 999.584 m, weighted overlay, slope 13.5° and
aspect 213.7°: correct except the lines below. Every "Don't write" is wrong under the usual conventions and every
stated wrong result is what the mistake gives. ribbon2 equals the calc scenes everywhere except u5-L3; every next card
names the next lesson's first chapter except u5-L3, and u7-L3 keeps "That's a wrap · Course complete". Bookfig scenes
show whole figures. No lesson narrates or draws a university; one showed a city (u7-L3, Chennai). Book fixes 6b6b4bb on
main (check_book.py --render OK on u1 … u7): u1 Kalianpur → central India; u2 2.5 766/0.2594; u3 3.5 Analyze question
standalone, Fig 3.5.1 B label above the staff, two "few syllabi / few universities" lines; u4 4.1 five lines, 4.3 and
4.7 "few syllabi" lines, 4.3 Analyze sensitivity, Fig 4.4.1 s label inside the panel; u5 pseudorange 24 265 111.6 m
(23 965 319.1 + 299 792.5), σ subscripts, Fig 5.6.1 β label off BP, Fig 5.7.1 labels inside the viewBox and S drawn
to scale (16 m = 4 × W1W2); u6 CO₂ near 4.3 µm marked in both windows tables and the 3–5 µm line, MTF line reworded,
1:20,000 grouping in 6.6; u7 Harvard removed, siting, zone formula −180°, 249.75, Chennai removed (twice), "few
universities" line. Fixed lessons rebuilt with --revoice (u4-L2, u5-L3) or --reuse (screen-only changes), each --check
OK, cuecheck 0 late cues, sheet 0 page errors, 0 cue failures, 0 text outside the safe area, play-through OK.

lesson | scene | what's wrong | severity
--- | --- | --- | ---
ce-survey-u5-L3 | agenda, figs (2, 25) | ribbon2 and voice say five worked examples; the lesson works four (the column-P example is only a bookfig); now four | must fix: fixed 7f254dc
ce-survey-u5-L3 | outro | next card and voice name "Spectral reflectance of vegetation, soil and water" (the second remote-sensing lesson); the next lesson opens with "Electromagnetic radiation and the spectrum" | must fix: fixed 7f254dc
ce-survey-u7-L3 | calc (worked example) | question names a city ("a point near Chennai"); now "a point in south India" (same in the book, twice: fixed) | must fix: fixed 20d5237
ce-survey-u4-L2 | pa (Q3) | "a few seconds of angle error change the distance a lot": 10″ changes DP by about 0.03 %; at 10° the sensitivity is |cot 170°| = 5.67/rad against 0.49 at 64°, about 12 times; voice and screen (same in the book) | should fix: fixed 0543131
ce-survey-u5-L1 | calc (worked example 4) | pseudorange 23,965,319 + 299,792 = 24,265,111 m: the unrounded sum is 24,265,111.6 (r 23,965,319.1, c δt 299,792.5); screen only (same in the book) | should fix: fixed 1351c9d
ce-survey-u5-L1, u5-L2, u6-L2, u6-L3, u7-L1, u7-L3 | figs (sources) | sources note cut to first author plus a topic phrase ("Thomas M. Lillesand (visual interpretation …)"); u5-L2 and u6-L2 credited topics not taught there; now full authors and titles | should fix: fixed 1351c9d, fe92c83, b64dd28, 8e9ff38, b7aa69e, 20d5237
ce-survey-u6-L1 | calc, pa (worked example 2, Q3) | fire peak 3.62 µm "in the 3–5 µm window" while the notes put CO₂ at 4.3 µm; the book's table now marks the CO₂ dent, so the lesson line stands | cosmetic: no change
ce-survey-u4-L2 | calc (single plane) | five-figure tangents give D 165.47 and RL 138.308; full precision 165.44 and 138.302 (the givens state the tangents) | cosmetic: no change
ce-survey-u4-L3 | calc (triangle) | coordinates about 1 cm off full precision (B 5484.05 / 3125.19) from five-figure sines | cosmetic: no change
ce-survey-u6-L1 | calc | photon energy 2.25 eV (exact hc/λ 2.256); Rayleigh ratio ≈ 5.8 (5.855) | cosmetic: no change
ce-survey-u6-L3 | bookfig (10) | sheet: the "65 → 127.5, stored 128" label runs past its background box (Fig 6.7.1 copy) | cosmetic: no change
ce-survey-u7-L2 | bookfig (3, 11) | figure copies group 4 800 m² and 1:50 000 with spaces while the calc pages use commas | cosmetic: no change

Count: 3 must fix and 3 should-fix (one of them in 6 lessons) fixed in 8 lessons, 6 cosmetic left; 33 book lines fixed in
7 books (8 known items, 7 "few syllabi / few universities" lines, 3 city or university names, 4 figure layouts).
Clean on facts: u1-L1 … L3, u2-L1 … L3, u3-L1 … L3, u4-L1, u4-L3, u4-L4, u6-L1, u7-L2 (14). Patterns: the generator's
sources note keeps only the first author and a topic phrase, and per-lesson topic phrases drift to the wrong lesson;
a writer who drops a worked example to fit the word budget leaves the ribbon count; a "few universities" line in a
book is a fact claim the lessons must never repeat.

## Aircraft Structures fact review (Nov 2026)

All 26 lessons (ae-struct-u1-L1 … u6-L5) read from their final .js against the library books, every calc stage, model
answer, exam trap, picture number and recap number recomputed in python. Checked values include: u1 V-n gust n = 2.8375
(2.84) and 2.8375/2.5 = 1.135, straight stall line 1.58 at VS1; CFRP E/ρ 130/1.6 = 81.25 → 81.3; u2 unit-load truss
0.479/0.25 mm, moment distribution 32.35/25.29 kN·m; u3 octahedral 135.28 MPa and max-principal 250/106.16 = 2.35;
u4 T-section ȳ = 28.684, I = 1,800,044 mm⁴, −47.8/+118.9 MPa; u5 Z-section peak +5.36 N/mm at s = 13.3, −16.07,
−48.21; two-cell 33q₁ = 37q₂ → q₂ = 0.8919q₁, 124,595q₁ = 20 × 10⁶ → 160.5/143.2 N/mm; boom areas 566.7/550 mm²;
u6 angle σel 70.6, Needham 155.3, Gerard 135.2 MPa; channel 166.1/101.7/179.4 MPa, 29.6 kN; FT channel Px 155.4,
Py 24.3, Pt 22.9, coupled 21.7 kN; Johnson 134.0 MPa/22.1 kN; ply Q11 140.91, Q̄ at 45° 44.25/34.25/36.23/32.71 GPa,
Ex 13.2; [0/90]s D11 1297.4, D22 275.2; two-ply B11 −1022.2 N, εx 1.22 × 10⁻³, κx 1.27 × 10⁻² mm⁻¹; vibration
ωn 20 rad/s, ζ 0.2, 12.5 mm, Rayleigh 32.2 vs 30.9 rad/s, VD 309 m/s; shear buckling ks 5.794, τcr 38.51, λ 1.263,
28.5 vs 34.4 MPa; square plate 59.2 kN/m. Long-plate k 4.0/0.425/5.42/6.97 and ks = 5.35 + 4(b/a)² agree with
Timoshenko & Gere. Lessons already showed the right value for the known book errors (u1-L4 1.135 and over-predicts,
u3-L4 2.35, u5-L3 0.8919 and 124,595, u6-L1 Q3 wording). Every ribbon count matches its calc scenes, every next card
names the next lesson's first chapter, no lesson names a college, city or unit number. Fixed lessons rebuilt with
--reuse (screen only) or --revoice (u6-L5, the outro line only), each --check OK, cuecheck 0 late cues, sheet 0 page
errors, 0 cue failures, 0 text outside the safe area, play-through OK.

lesson | scene | what's wrong | severity
--- | --- | --- | ---
ae-struct-u6-L5 | outro (25) | last lesson's next card "Next topic: Tension field webs" and voice "Next, the tension field"; now "Revise from the start: Structural components of aircraft and their functions" | must fix: fixed 6260bd5
ae-struct-u2-L1 | pa (Q3) | board line U = P²L³ ÷ (96EI) is a simply supported central-load result the question does not give; now U = ∫M² dx ÷ (2EI) ∝ 1 ÷ I | should fix: fixed b715e68
ae-struct-u4-L3 | pa (Q3) | board said both Ixy terms "change sign with x and y"; the corrections are the main term −Mx Ixy x ÷ D plus the change in D (same in the book) | should fix: fixed 095aa5f
ae-struct-u3-L3, u3-L4, u6-L1, u6-L3, u6-L5 | figs (sources) | sources credit books for topics they do not cover (Timoshenko & Gere for failure theories, Bruhn for plate bending), u6-L5 had "loading.)"; now matching the book's source list | should fix: fixed 479496c, 891a49a, b9e04ca, 8556534, 6260bd5
ae-struct-u1-L3 | bookfig, recap (4, 16) | CFRP E/ρ shown 81.2; 130/1.6 = 81.25 → 81.3 (same in the book) | should fix: fixed 16ba3d1
ae-struct-u2-L4 | bookfig (12) | Fig 2.8.1 copy: carry-over note "½ × (−4.71) to A" sits in the BC column; moved under BA (same in the book) | should fix: fixed 5240633
ae-struct-u5-L1 | bookfig | Fig 5.2.1 copy labels the flange peak +5.02 (the value at s = 10); the peak is +5.36 at s = 13.3 (same in the book) | should fix: fixed d4c69ae
ae-struct-u6-L3 | calc (14–17) | part 2's examples were titled "Worked example" and "Worked example 2" again under a "four worked examples" ribbon; now 3 and 4 | cosmetic: fixed 8556534
ae-struct-u5-L4 | figs | "web flow 60, 93.75 and 166.7 N/mm, below S/h": the tip value equals S/h; now "below S/h until the tip" | cosmetic: fixed 2d5c588
ae-struct-u6-L1 | outro | next card cut the chapter title at the colon; now "Buckling of thin plates: governing equation" | cosmetic: fixed b9e04ca
ae-struct-u4-L1 | bookfig | "-47.8 MPa" with a hyphen for minus (same in the book) | cosmetic: fixed b491a00
ae-struct-u4-L3 | pa (Q3) voice | "its extra terms change sign with x" is true of the main term only; left as spoken | cosmetic: no change

Book fixes (b400751): u1 J. J. Azar; stall-line trap over-predicts (1.58 at VS1); 2.8375 ÷ 2.5 = 1.135; CFRP 81.3;
two "few universities" leads reworded. u2 dimensionless unit load in 2.3; Fig 2.8.1 note under BA. u3 2.36 → 2.35
(figure and steps). u4 exact ȳ 28.684 in the I sum; 4.5 answer names the main Ixy term and the D change; two "few
universities" leads reworded; −47.8. u5 q₂ = 0.8919q₁, 124,595q₁; Fig 5.6.1 "half" of each skin panel (corner and
mid-stringer); Fig 5.2.1 peak +5.36 at s = 13.3. u6 6.1 Q3 answer (restraint holds κy at zero, removing the
anticlastic ν²Dκx); Gerard two-corner formula σcs/σcy = 3.2[(t²/A)(E/σcy)^(1/3)]^0.75 as quoted by Bruhn. The u2 "empty
Answer:" lines were not found: both 2.3 and 2.8 WE2 answers are filled in the book and the lessons. No city names in
any book. All six books pass check_book --render.

Count: 1 must fix and 7 should-fix fixed in 12 lessons, 4 cosmetic fixed, 1 cosmetic left; about 25 book lines fixed in
6 books. Clean on facts: u1-L1, u1-L2, u1-L4, u1-L5, u2-L2, u2-L3, u3-L1, u3-L2, u4-L2, u5-L2, u5-L3, u5-L5, u6-L2, u6-L4
(14). Patterns: bookfig copies again carried the book's figure errors; the generator's source notes reused one
subject-wide source line in lessons whose topics it does not cover.

## Biomedical Instrumentation fact review (Nov 2026)

Audited 21 Nov 2026: all 22 lessons on the branches lesson/bm-instr-u1-L1 … u6-L4, every scene's narration and on-screen
text against the library books books/bme/bm-instr/bm-instr-u1..u6.html on main, and each lesson's lesson_sheet.py sheet
(all 22: 0 page errors, 0 cue failures, 0 text outside the safe area; sources whole; every bookfig a whole figure).
Recomputed in python every worked example, model answer, trap, picture number and recap number: Nernst E_K −89.0 and
Goldman −67.3 mV, electrode divider 99.01 %, quarter bridge 2.5 mV, CMRR and ADC steps, ECG strip 83.3 bpm, NCV 50 m/s,
Holter 97.2 MB/day, √N averaging, gait and pedobarograph, Korotkoff MAP 97.3, Stewart-Hamilton 4.90 and 5.04 L/min
(K1 1.08), PCG and FHR timing, Doppler 390 Hz, BTPS 1.0805, pneumotachometer, SpO₂ = 110 − 25R, body box FRC 3.0 L,
Beer-Lambert ε 1500, flame dilution 125 mmol/L, Henderson-Hasselbalch 7.32, Coulter counts and zone volume 6 × 10⁻⁷ mL,
ALT 88 U/L, Rf, protein fractions, RCF 1788.8 / 7155.2 × g, GM dead time, Km/Vmax, LOD 3σ/S, ISFET 59.16 and 61.55 mV,
mg/dL ÷ 18, MARD 8.1 %, Wallace Tm, FRET 0.79 / 0.056, Debye 0.785 nm, defibrillator 400 J / 333 J, pacemaker 10.6 years,
Mosteller BSA 1.6833, PBW 70.6 kg, ventilator C 33.3 and R 21.3, humidity 26.4 and 19.5 g/h, λ 11.06 m, ultrasound
2250 J, TENS 0.16 µC/cm², lithotripter 16 J and ellipse 0.2 ms, cryo 468.7 J / 2.36 g, RF ablation 70.7 V, dB HL to
20 and 44.8 mPa, fibre bundle 7.07 mm², 4.2 mAs and 0.57 % X-ray efficiency, shock currents, leakage 8 and 62 µA,
device ranks 2.43, GSR 150 → 120 kΩ and 25 % conductance rise, Goldmann 20.4 mmHg, SE −2.38 D: correct except the
lines below. Every "Don't write" is wrong and every "Write" right. Known items checked against standard sources and kept:
impedance pneumography ~1 Ω/L, oscillometric 0.5/0.8 (book says "for example… each maker"), K1 1.08, I-125 GM ~1 % and
NaI 70–80 % (labelled illustrative), Coulter 2–20 and 36 fL thresholds, GOx Km 20–40 mmol/L, Si₃N₄ 45–56 mV/pH,
troponin numbers (labelled illustrative), 80 nF / 15–25 kV electrohydraulic lithotripter, mercury-zinc cells 1.35 V and
about 2–3 years, AARC 33–44 mg/L at 34–41 °C, TDH-39 RETSPL 7 dB SPL at 1 kHz, focus-to-skin ≥ 20 cm above 60 kVp and
≤ 6 cm beam, CDSCO class B pulse oximeter, the 2010 Supreme Court ruling (Selvi v. State of Karnataka) as the question
bank states it. No "few universities" sentence or city name in any book or lesson. Book fixes 5d05c4b on main
(check_book.py --render OK on u1 … u6, Python playwright 1.63.0): u1 1.1 four escaped links that printed
"<a href='#…'>" as text made real links, 1.9 "Chapter 6 / 4 / 2" now topic names, 1.6 "resting and action potentials
for resting and action potentials"; u2 2.3, 2.5 (×2), 2.8 chapter numbers now topic names; u3 3.5 "Read Chapter 3.1",
second "Worked example 2" renumbered 3 in 3.5, 3.6, 3.7; u4 4.4 three escaped links made real, 4.3 0.6761 so
10^0.6761 = 4.75, 4.4 ideal 59.16 vs real Si₃N₄ 45–56 mV/pH, 4.7 second example renumbered 3; u5 5.3 cross-reference
"inhalators", 5.4 inhaler tied to the syllabus word inhalator, 5.8 cross-reference no longer a lower-case sentence start;
u6 6.1 axis text −10 to 120 dB HL as drawn, 6.6 check-yourself tongue depressor transient orifice use (was
"non-invasive"), 6.7 constant-current V = IR needs no inversion (question, step, answer and trap rewritten), 6.7
"corroborative only" (×3) now the 2010 ruling: the result alone is not evidence. Fixed lessons rebuilt with --revoice
(only changed lines voiced; u4-L3 built beside the unit pronunciation.json for "kilohms"), each --check OK, cuecheck
0 late cues, sheet 0 page errors, 0 cue failures, 0 text outside the safe area, play-through OK.

lesson | scene | what's wrong | severity
--- | --- | --- | ---
bm-instr-u4-L3 | outro (23) | next card and voice name the unit title "Therapeutic equipment"; now the next lesson's first chapter, Cardiac pacemakers and defibrillators | must fix: fixed e33200e
bm-instr-u5-L3 | outro (29) | next card "UP NEXT / Next topic / Diagnostic Devices and Electrical Safety" (the unit title); now "Next lesson: Audiometers: basic and pure-tone" | must fix: fixed 1fee122
bm-instr-u6-L3 | agenda (2) | ribbon and voice say four worked examples; the lesson has three worked-example scenes (the book's two device examples are merged into one) | must fix: fixed ef2306f
bm-instr-u6-L4 | notebook, recap (6, 16) | "in Indian courts, a result is only corroborative" (book's wording, wrong against the 2010 ruling the book's own question bank cites); now "the result alone is not evidence" | must fix: fixed c17da79
bm-instr-u6-L4 | outro (24) | last card "Revise with your free notes"; now "Revise from the start" | should fix: fixed c17da79
bm-instr-u6-L1 | hookArt (1) | "a tube thinner than a pencil looks inside your stomach": not in the book, and a standard gastroscope (9–10 mm) is wider than a pencil; now "a thin flexible tube" | should fix: fixed c256070
bm-instr-u2-L4 | title, chips | title "apnea" beside chips "APNOEA"; fetal / foetal mixed across unit 2 | cosmetic: no change
bm-instr-u3-L2 | hookArt (1) | hook screen shows pO₂ 90, a value the book does not give | cosmetic: no change
bm-instr-u5-L3, u6-L3 | bookfig, recap (16; 4, 11, 16) | sheet notes figures filling 37–43 % of the stage and two recap pictures under 35 % | cosmetic: later

Count: 4 must fix and 2 should-fix fixed in 5 lessons, 3 cosmetic left; about 27 book lines fixed in 6 books, including
7 escaped links that printed raw HTML in u1 and u4. Clean on facts: u1-L1 … L4, u2-L1 … L4, u3-L1 … L4, u4-L1, u4-L2,
u5-L1, u5-L2, u6-L2 (17). Patterns: book2lesson's next card still takes the unit title at a unit boundary in two of
five places; the escaped links came from a link-rewrite pass over text already holding <wbr> breaks, and
check_book.py does not catch "&lt;a href" in body text.

## Sensors and Transducers fact review (Nov 2026)

Audited 21 Nov 2026: all 24 lessons on the branches lesson/ei-sensor-u1-L1 … u6-L5, every scene's narration and
on-screen text against the library books books/eie/ei-sensor/ei-sensor-u1..u6.html on main, and every bookfig scene
rendered at its last frame (text-over-text and cut-figure scan, then the flagged frames looked at full size). Recomputed
in python every worked example, model answer, trap, picture number and recap number: loading 24.99 / 23.81 mV, static
and dynamic characteristics, potentiometer loading, strain-gauge bridges 3.0 mV and 4.07 mV, shaft power 15.7 kW, RTD
and thermistor dividers, hot-wire E² = 4 + 2√u (15.9 m/s), thermocouple cold junction, reluctance 62.83 / 52.36 mH,
LVDT 0.250 V and −0.288 V, synchro 1.74 V, eddy-current line, proximity 0.9 S / 1.1 S, capacitive ±11.1 / −9.1 %,
microphone 11.0675 → 11.0786 pF, ventilator 7.70 / 11.81 pF, quartz 23 pC and −0.23 V, Hall 7.6 mV and 1.19 mV, fibre
NA 0.384, θa 22.6°, θc 75.2°, 6.99 dB, PMT G = 4¹⁰, photodiode and absorbance 0.301, gas and humidity sensors (65 %RH,
dew point 16.7 °C), MEMS bridge 30 / 120 mV, 4.427 → 4.660 pF, KOH 214.3 / 360.7 min and 1714 µm, ADC 0.806 Pa per
LSB, 1492 counts → 123 mmHg, fusion 30.69 °C σ 0.186, SAW 100 kHz, glucose 10.6 mC, ISFET 55.4 mV/pH, zirconia
65.6 mV, in-amp 54.0 dB and fc 15.9 Hz (hum 0.303), DAS 2.44 mV / 250 µs / 500 Hz and 1850 S/s, 4–20 mA 700 Ω,
Pt100 3.9 / 0.13 °C, 78.75 °C, cylinder 1060 / 890.6 N, DC motor 75 %, solenoid 48 / 3.0 W, stepper 25 mm/s and
syringe 15.9 pulses/s, electrostatic 39.8 µN and g₀/3, piezo stack 5.0 µm, Wheatstone 300 Ω, Maxwell 1 H, Hay Q 15.9,
0.996 H, 393 Ω, Schering 500 pF and tan δ 0.0101, filter −16.07 dB, CMRR 66.02 dB, DVM ±7 mV, DSO 1000 samples, CRT
0.2 mm/V and 1250 Hz: correct except the lines below. Every "Don't write" is wrong and every "Write" right; every pq
shows its givens; ribbon2 equals the calc scenes in all 24. Book fixes 161c30a on main (check_book.py --render OK on
u1, u3, u4, u5, u6, Python playwright 1.63.0): u1 city name dropped from the primary-standards line; u3 Fig 3.5.1 target
label moved clear of the brass label, axis title lifted off the legend; u4 Fig 4.6.1 wall label (the drawn ray is the
cone edge, so it meets the wall at θc, not "more than θc", and the label overlapped the cladding label); u4 4.9 "only a
few universities" line reworded; u4 4.10 "cooling and a stable supply reduce these problems" split (cooling cuts dark
pulses, the stable supply keeps the gain steady); u5 5.9 trap "p<sub>reference</sub>" (read and copied as "preference")
now "the reference pressure, p₁"; u6 6.4 29.4 kN → 29.5 kN (150 bar × 1963.5 mm² = 29 452 N) in figure, text, table,
example and answer; u6 Fig 6.6.1 phases A, B, A′, B′ as the text says (was A, B, C, D). Fixed lessons rebuilt with
--revoice (only changed lines voiced), each --check OK, cuecheck 0 late cues, sheet 0 page errors, 0 cue failures,
0 text outside the safe area, play-through OK.

lesson | scene | what's wrong | severity
--- | --- | --- | ---
ei-sensor-u4-L3 | bookfig (11) | Fig 4.6.1: the drawn ray is the 22.6° cone-edge ray (14.8° inside), so it meets the wall at exactly θc = 75.2°; label said "(more than θc)" and the voice "past the critical angle"; the book label also ran into "cladding n₂ = 1.45" (same in the book) | must fix: fixed 67fdbc3
ei-sensor-u6-L2 | bookfig (11) | Fig 6.4.1 "29.4 kN": 150 bar × 1963.5 mm² = 29 452 N = 29.5 kN (same in the book ×6) | must fix: fixed 54c21ab
ei-sensor-u6-L3 | bookfig (11) | Fig 6.6.1 poles and sequence A, B, C, D; the notes' text says A, B, A′, B′ (A′ = A-bar) (same in the book) | must fix: fixed af7439f
ei-sensor-u4-L5 | pa (Q3) | "A stable supply and cooling also cut dark pulses": a stable supply keeps the gain steady, it does not cut dark counts; the book's "cooling and a stable supply reduce these problems" read the same way | must fix: fixed 9b6d4c4
ei-sensor-u2-L3, u3-L3, u4-L5 | outro | next card and voice named the next unit's title ("Inductive and capacitive transducers", "Piezoelectric, Hall effect and optical sensors", "Chemical, Smart and Micro Sensors" with "UP NEXT / Next topic"); now the next lesson's first chapter | must fix: fixed 256498e, 3755262, 9b6d4c4
ei-sensor-u6-L5 | outro | last card "Revise" / "revise every chapter"; now "Revise from the start" on card and voice | must fix: fixed 8877909
ei-sensor-u3-L1 … u6-L5 (18) | figs | sources were cut topic phrases ("Doebelin (magnetic and optical sensors)", "Randy Frank (buses and calibration)"); now the books' titles: Doebelin (Measurement Systems: Application and Design), Pallás-Areny and Webster (Sensors and Signal Conditioning), Patranabis (Sensors and Transducers), Eggins (Chemical Sensors and Biosensors), Frank (Understanding Smart Sensors), Nakra and Chaudhry (Instrumentation, Measurement and Analysis) | should fix: fixed (each lesson's commit)
ei-sensor-u3-L2 | bookfig (16) | Fig 3.5.1 "target 7.3 mm: not sure" sat on the brass label, and the axis title on the legend (same in the book); label moved right of the stainless bar | should fix: fixed 9455828
ei-sensor-u6-L4 | notebook (11) | "Wheatstone … from one ohm up to megohms": the upper range is not in the notes; now "down to about one ohm" | minor: fixed 9fa13b5

24 lessons, 10 lesson findings (4 must-fix facts, 4 wrong next cards, 1 overlap, 1 overstatement) plus the sources line in 18
lessons; 8 book fixes. Patterns: (1) book2lesson's next card takes the next unit's title for a unit's last lesson; the
writer must replace it with the next lesson's first chapter (the same slip as earlier subjects). (2) A figure label that
states a comparison ("more than θc") must be checked against the drawn geometry, not the caption. (3) Mixed rounding
(1.963 × 10⁻³ m² gives 29 445 N, the exact area 29 452 N) flips the last digit; quote kN from the unrounded product.
(4) A model answer that adds one more reason than the notes give is where overstatements hide.

## Chemical Engineering Thermodynamics fact review (Nov 2026)

Audited 21 Nov 2026: all 26 lessons on the branches lesson/ch-thermo-u1-L1 … u7-L4, every scene's narration and on-screen
text against the library books books/chem/ch-thermo/ch-thermo-u1..u7.html on main, and each lesson's sheet. Recomputed in
python every worked example, model answer, trap, picture number and recap number, steam and refrigerant values against
IAPWS-IF97 / IAPWS-95 (iapws) and CoolProp: turbine 1139.2 kW, nozzle 752.1 m/s, adiabatic air 395.85 K,
vdW CO₂ 22.41 bar and 0.4996 L/mol, Pitzer and PR n-butane (0.8576), heat effects 3073.1 kJ, Kirchhoff −110.49 kJ,
Carnot and fridge COPs, steam at 3 MPa/400 °C, 50 kPa, 4 MPa/400 °C, 10 kPa and 10 bar, Rankine 35.3 % / 30.0 %, lost
work 103.4 kJ/kg, R-134a COP 3.97 (Carnot 5.08), Linde y 0.0741, Ω and S/k_B, ΔA and ΔG of boiling water (−3.05 kJ),
vdW CO₂ ΔU 327.6 J/mol and ΔS 19.47, water Cp − Cv 0.909 and pumped-water ΔT 0.182 K for 1 → 100 bar, CO₂ Cp − Cv 11.35 (accurate 14.6 at
300 K and 22.4 bar), Clapeyron 42.8 kPa and −135 bar/K, fugacity 0.794 and 0.925, Margules, van Laar 1.417 / 0.986,
G^E 678 J/mol, ΔG_mix −1001, benzene–toluene bubble/dew 105.97 / 90.09 kPa and 92.0 °C, Henry 1670 bar CO₂ and
4.4 × 10⁴ bar O₂, Rachford-Rice β 0.368, SLE 0.482 and eutectic 311.7 K, binodal 0.145 / spinodal 0.276, NH₃ ln K 13.272,
3.60, −2.30 (ΔCp), WGS 50.0 % / 66.7 %, ξ 0.229 / 0.603 / 0.0477; constants of CO₂, methane, propane, n-butane, Antoine
benzene/toluene, CO residual entropy (~4.6), Pauling ice R ln 1.5, CaCO₃ ΔH° 178 kJ/mol and 1 bar near 1170 K, ethanol–
water azeotrope 89 mol % at 78 °C, helium inversion ~40 K: correct except the lines below. Every "Don't write" is wrong
and every "Write" right; the ribbon's "N worked examples" equals the distinct worked examples everywhere; no college or
city names in books or lessons. Book fixes 757fe00 on main (check_book.py --render OK on u1 … u5, Python playwright
1.63.0): u1 1.3 question "An ideal gas is compressed"; u2 2.4 PR iterate 0.8618; u3 3.5 counterflow gap 30 and 50 K, 3.9
Qin 7.19 kW (three places); u4 4.1 trap condition (PV unchanged), Fig 4.1.1 ΔA label moved clear of its bar, 4.5 10-bar
data on IF97 throughout (table, figure, examples, traps, questions: hf 762.7, hfg 2014.4, hg 2777.1, h 2575.7, x = 0.80
h 2374.2); u5 5.4 Tr^1.6 1.2965, 0.3255 and Tr^4.2 1.9770, two "only a few universities" lines reworded. Known items kept:
u4 NH₃ ΔHf −45.9 / ΔGf −16.4 (NIST) beside u7's −46.11 / −16.45 (Smith, Van Ness and Abbott), both standard. Fixed lessons
rebuilt with --revoice (only changed lines voiced; --reuse after screen-only follow-ups), each --check OK, cuecheck
0 late cues on all 26, sheet 0 page errors, 0 cue failures, 0 text outside the safe area, play-through OK.

lesson | scene | what's wrong | severity
--- | --- | --- | ---
ch-thermo-u3-L5 | hookArt, calc, recap | Qin = 0.05 × 143.7 = 7.185 said and shown as 7.18 kW; it is 7.19 (COP still 3.97); voice and screen (same in the book 3.9) | must fix: fixed 7c5ab48
ch-thermo-u4-L3 | bookfig, notebook, calc, trap2, recap, pa, figs | 10-bar data mixed two table editions (hf 762.8, hfg 2015.3, hg 2778.1) with example 2's IF97 hg 2777.1; all now IF97: hf 762.7, hfg 2014.4, hg 2777.1, h 2575.7, trap 3262.1, Q3 error 201.4 (voice and screen; same in the book 4.5) | should fix: fixed 225e411
ch-thermo-u4-L1 | trap2 | "ΔA = ΔG only for an ideal gas at constant T" overstated: the condition is Δ(PV) = 0, of which the ideal gas at constant T is one case; voice, screen and picture label (same in the book 4.1) | should fix: fixed bddd619
ch-thermo-u3-L2 | bookfig (4, 5) | Carnot T–S figure split through the rectangle (top half, bottom half); both scenes now show the whole figure (scene 4 adds the cold side with the adiabatic drop, scene 5 builds the cold side on the whole) | should fix: fixed bc4d50a
ch-thermo-u1-L3, u1-L4 | bookfig (13; 5) | second half of a split figure showed a shaft hanging from nothing (u1-L3) and heat arrows without their vessels (u1-L4); the second scene now shows the whole figure, the first half drawn at its first step | should fix: fixed a375e87, 3533814
ch-thermo-u3-L5, u4-L4 | outro | next card named a unit ("Thermodynamic property relations", "Solution thermodynamics") instead of the next lesson's first chapter; now "Helmholtz and Gibbs free energies" and "Chemical potential and phase equilibrium" (u4-L4 voice too) | should fix: fixed 7c5ab48, 9ad4a5a
ch-thermo-u7-L4 | outro | last card "Revision: revise the whole subject"; now "Revise from the start: Systems, variables, intensive and extensive properties", voice "back to the start" | should fix: fixed 3c1d768
ch-thermo-u2-L2, u5-L1 … L4, u6-L1 … L3, u7-L1 … L4 | figs (sources) | sources gave topic notes in place of titles ("J. M. Smith (VLE)", "J. M. Smith (temperature and pressure effects …)"); now author and title lines from each book's Sources | should fix: fixed afa3685, 45ae876, 7ad0ba2, 6e255d1, 807eb8d, 029caeb, f923380, 2f2f1a4, 2d1065f, 7c03c84, f4d954b, 3c1d768
ch-thermo-u5-L2 | calc (WE4) | Tr^1.6 shown 1.2967 and Tr^4.2 1.9772; at Tr = 1.1762 they are 1.2965 and 1.9770 (B⁰, B¹ unchanged); screen only (same in the book 5.4) | cosmetic: fixed 7ad0ba2
ch-thermo-u4-L1 | bookfig (4) | Fig 4.1.1 copy: the negative ΔA bar covered its label; label moved left (same in the book) | cosmetic: fixed bddd619
ch-thermo-u4-L4 | trap2 | cue w on word 6 of its sentence (cuecheck); now on "C P minus" | cosmetic: fixed 9ad4a5a
ch-thermo-u2-L1 | calc | adiabatic W = 20.785 × (300 − 395.85) shown −1992.3; the shown factors give −1992.2 (−1992.3 from the unrounded T₂; same in the book) | cosmetic: no change
ch-thermo-u3-L2 | recap | sheet notes recap card 2's picture fills 30 % of its space | cosmetic: later

Count: 1 must fix and 7 should-fix (one of them in 12 lessons) fixed in 19 lessons, 3 cosmetic fixed, 2 cosmetic left;
about 40 book lines fixed in 5 books. Clean: u1-L1, u1-L2, u2-L1, u3-L1, u3-L3, u3-L4, u4-L2 (7). Patterns: (1) a book
that quotes one saturated state from two table editions (762.8 / 2015.3 / 2778.1 beside 2777.1) passes every arithmetic
check and only shows up against IF97; check each state against one table. (2) "Only for X" conditions are where
overstatements hide: state the real condition (Δ(PV) = 0) and give X as the example. (3) Splitting one figure across two
bookfig views leaves parts hanging (shafts, arrows) wherever a drawing crosses the cut; give the second scene the whole
figure. (4) Next cards drift to unit names; read them against the next lesson's first chapter.

## Avionics and Aircraft Systems fact review (Nov 2026)

All 26 lessons (ae-avionics-u1-L1 … u6-L2) read from their final .js against the library books, every calc stage, model
answer, exam trap, picture number and recap number recomputed in python. Checked values include: u1 roll law
3 × 4 − 0.8 × 2 = 10.4°, turn rate 9.81 × tan 25° ÷ 120 = 0.0381 rad/s = 2.18°/s, FADEC N1 92.7 / 97.0 / 101.1 % held at
100.0 %, three cable guides 3317 N; u2 accumulator pV = 4000 psi·L, 2.667 L stored, 1.333 L usable, 41.7 bar in 12.0 L,
exciter 8.0 J, vapour cycle COP 4.0 with 15 kW rejected, oxygen hold 2.55 m³ / 15.3 kg, iced stall 394 362 ÷ 93.406 =
4222.0 → 64.98 m/s = 126.3 kt; u3 TRU 5600 ÷ 0.92 = 6087 W and 17.57 A, heat path +18 / +36 / +10 K, regulator duty
30.4 % → 1.50 A, feeder 3.53 % and 39.6 W, breaker 6000 ÷ (I² − 400) 5.0 s at 40 A and 1.0 s at 80 A against wire
30.8 s and 5.2 s, load sharing 180 / 120 A at 27.78 V, fuel probe +17.7 pF per half, B787 1000 kVA against 180 kVA and
the 100 kW copper-loss ratio (235 ÷ 115)² = 4.18; u4 full bridge 20 mV at 100 kPa, EGT 600 + 40 = 640 °C, ADC code
1412, gain resistor 251.3 Ω, base resistor 510 Ω / 8.4 mA, Pt100 at 120 °C 146.2 Ω; u5 great circle 15.86°, 1764 km =
952.5 nm, 127 min, DME ground range 149.7 km, gyro precession 3.42 °/h, GNSS 5.000 km and 1.00 µs, blend 1040 m, radar
150 km / 150 m / 2.88 kHz, Doppler 2 × 102.89 ÷ 0.10714 = 1920.6 → 1921 Hz; u6 descent 10,058 ÷ 0.0524 = 191,947 m =
103.6 NM, glide-path height 306.1 m = 1,004 ft, satellite battery 1,080 Wh and radiator 1.32 m². Every exam trap's
"Don't write" is false and its stated wrong result is what the slip gives. Every ribbon count matches its calc and
worked-example scenes, every next card names the next lesson's first chapter (u6-L2: "Revise from the start"), no
lesson names a college, city (after the u5-L1 fix), publisher, airline or incident, or narrates a "few universities"
line. Fixed lessons rebuilt with --reuse (screen only) or --revoice (u3-L4, u3-L5, u5-L1, u5-L5: only the changed
lines), each --check OK, cuecheck 0 late cues, sheet 0 page errors, 0 cue failures, 0 text outside the safe area,
play-through OK.

lesson | scene | what's wrong | severity
--- | --- | --- | ---
ae-avionics-u3-L4 | notebook (6) | voice, list and picture called the current limiter a "heavy, fast fuse"; it is slow-blow (carries short overloads, melts on a sustained fault), as the book's glossary and exam bank say | must fix: fixed d237c0f
ae-avionics-u5-L1 | calc (WE2) | givens named two cities; 1764 km printed "952.5 ≈ 953 nm", time step 953 ÷ 450 and answer 953 nm, voice "nine hundred fifty-three"; now point A / point B and 952.5 nm throughout (same in the book) | must fix: fixed e33366f
ae-avionics-u3-L4 | calc (WE1) | the answer judges 3.53 % against a 2 % limit the givens never state; givens now end "drop limit 2 %" | should fix: fixed d237c0f
ae-avionics-u2-L1 | calc (WE2) | board uses p₁V₁ = p₂V₂ with absolute p on 1000 / 3000 / 1500 psi but the givens never say so; now "pressures absolute", as the book states | should fix: fixed b488aa5
ae-avionics-u3-L5 | hookArt | "That takes more than five times the main generating power" compares with nothing; now "Its main generators give more than five times an older jet's" (book: 1000 kVA against the A320's 180 kVA) | should fix: fixed f90ca01
ae-avionics-u4-L1 … u4-L5, u5-L1 … u5-L5, u6-L1 | figs (sources) | u4 credited Civil Avionics Systems to Ian Moir alone, u5 gave "E. H. J. Pallett (ILS and inertial navigation chapters.)" instead of the book title, u6-L1 left out Malcolm Jukes; now the book's source list | should fix: fixed 7885f71, 618ca88, 9eafd57, 5be3147, fc91dec, e33366f, 1427aec, 80c3608, 4e9fd98, 96d0b15, fba309a
ae-avionics-u1-L3 | bookfig (11) | Fig 1.6.1 copy: δₐ subscript dropped onto the "12 − 1.6" line; "inner loop: roll" sat on the servo-to-aircraft arrow; label now inside the inner box (same in the book, where it sat on the feedback line) | should fix: fixed b0aae8f
ae-avionics-u3-L2 | bookfig (14) | heat-path figure: "+10 K" label on the case-limit dashed line, R_th and R_jc subscripts a line low (same in the book) | should fix: fixed c66c3ce
ae-avionics-u1-L1, u1-L2, u1-L4, u3-L3, u3-L5, u5-L3, u5-L4, u5-L5 | bookfig / pictures | baseline-shift="sub" at 11 px drops a subscript about a full line in Chromium; now baseline-shift="-3" at 10 px (formula boards at 70 % were fine and are unchanged) | cosmetic: fixed d812855, bfb4c5d, 257614a, 52a15e4, f90ca01, 80c3608, 4e9fd98, 96d0b15
ae-avionics-u4-L1 … u4-L5, u5-L1 … u5-L5 | calc, notebook titles | worked examples restarted at "Worked example" in part 2 under a ribbon that counts them all; now numbered through the lesson (u5-L1 and u5-L5 notebook voice "Worked example four", revoiced) | cosmetic: fixed (the u4/u5 commits above)
ae-avionics-u1-L4, u4-L4, u6-L1 | outro | next card cut the chapter title at the colon; now the whole title | cosmetic: fixed 257614a, 5be3147, fba309a
ae-avionics-u3-L3 | figs (25) | "pitot" spoken outside P() was not in the dictionary, so --check failed; added to the lesson's .pron.json (voice unchanged) | cosmetic: fixed 52a15e4
ae-avionics-u5-L5 | pa (Q2) | reviewer suspected 1921 Hz should be 1920; exact 2 × 102.889 ÷ 0.107143 = 1920.6, so 1921 stands | no change

Book fixes (23ab664): u1 Figs 1.6.1 and 1.8.1 subscripts on the line (all sub tspans in u1, u3, u5); 1.6.1 "inner loop:
roll" inside the inner box. u2 "only a few universities" leads of 2.4 and 2.5 reworded; CFM56-5B dropped from 2.5 (A320
family kept); Chennai in 2.7 → "a hot-climate airport"; detector makers (Fenwal, Kidde, Lindberg, Systron-Donner) dropped
from 2.9 and the glossary; 35,000 → 35 000 ft (2.8, twice); √4221.8 → √(394 362 ÷ 93.406) = √4222.0 in 2.11. u3 6090 →
6087 W (twice); "some syllabi … only briefly" leads of 3.2 and 3.3 dropped; the B787 2013 grounding story replaced by
the containment facts (3.3 and twice in the exam bank); 3.10 current limiter slow-blow, not fast-acting; "a few percent"
now names the 2 % limit the worked example uses; 3.10 analyze answer cites the figure's 5.0 s at 40 A and 1.0 s at 80 A
instead of an unplotted 1.9 s at 60 A; 3.12 Check yourself: B787 TRUs give 28 V DC (ATRUs make ±270 V); thermal figure
+10 K label off the case-limit line. u5 5.1 WE2 point A / point B, 952.5 nm in the conversion, time and answer; gyro
question "at latitude 13° N"; 5.7 "only a few universities" sentence dropped. u6 191,926 → 191,947 m; 174,478 →
174,504 m; 291.2 + 15 = 306.2 m = 1,005 ft → 291.1 + 15 = 306.1 m = 1,004 ft; Chennai Central → "a railway station",
arrival into Chennai → "a busy airport", a farm near Coimbatore → "a farm"; two "only a few universities" leads reworded.
u4 needed nothing. All six books pass check_book --render.

Count: 2 must fix and 6 should-fix fixed in 20 lessons (3 rows cover 11 lessons' sources), 4 cosmetic fixed, 1 suspected
error confirmed correct; about 40 book lines fixed in 5 books. Clean on facts and pictures: u2-L2, u2-L3, u2-L4, u2-L5,
u3-L1, u6-L2 (6), and every number in u1, u4 and u6 was already right in the lessons. Patterns: (1) baseline-shift="sub"
on small SVG text renders a full line low in Chromium; use a numeric shift (−3) or the engine's sub() helper. (2) A
glossary and a chapter can disagree on a device's character (slow-blow against fast-acting); read definitions across the
book, not only within a chapter. (3) Book-only data (pressures absolute, a 2 % limit) slips out of lesson givens when
the board is shortened. (4) Writers reach for real city names in navigation examples; generic points carry the same
numbers.
