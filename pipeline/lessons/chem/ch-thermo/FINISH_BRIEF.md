# Chemical Engineering Thermodynamics: notes PDFs, upload sheet and t16 thumbnails

One thread, Opus high. Follow the ufe-subject-pipeline skill from "notes PDFs" on; the lessons and the fact review are
done. The model for steps 2-6 is Signals and Systems: branch `deliver/ec-signals` (folder `ec-signals/`). `work/` is never
committed. Thumbnails: t16 ONLY (owner's rule, 21 Nov 2026): never make t11, t14 or t15.

Inputs (repo SwathishThiyagu/ufe-books):
- the 26 lessons, each on its branch `lesson/ch-thermo-uN-Lk` (folder `ch-thermo-uN-Lk/`); take the html, words.json and
  sheet from the branch TIP (the fact review pushed new commits): ch-thermo-u1-L1 ch-thermo-u1-L2 ch-thermo-u1-L3 ch-thermo-u1-L4 ch-thermo-u2-L1 ch-thermo-u2-L2 ch-thermo-u3-L1 ch-thermo-u3-L2 ch-thermo-u3-L3 ch-thermo-u3-L4 ch-thermo-u3-L5 ch-thermo-u4-L1 ch-thermo-u4-L2 ch-thermo-u4-L3 ch-thermo-u4-L4 ch-thermo-u5-L1 ch-thermo-u5-L2 ch-thermo-u5-L3 ch-thermo-u5-L4 ch-thermo-u6-L1 ch-thermo-u6-L2 ch-thermo-u6-L3 ch-thermo-u7-L1 ch-thermo-u7-L2 ch-thermo-u7-L3 ch-thermo-u7-L4
- `pipeline/lessons/chem/ch-thermo/uN/videos.ch-thermo-uN.json` (from book2lesson) for the lesson list; set each title from the
  lesson's META title and each file name from the branch; add 2-3 hashtags per lesson (CamelCase, from the lesson's topics).
- the books `books/chem/ch-thermo/ch-thermo-u1..u7.html` on main (fixed by the fact review).
- the data pack artifact https://claude.ai/artifact/9j8tUxjFNfcEit4ZGerNpN, VERSION 52 OR LATER (site/make_site.py,
  subject/make_subject.py, thumbs/t16_split/, logos, universal.json, worklist.json). Read it with the Artifact tool, action
  read, path ....

Steps:
1. Fonts first (sparse clone of google/fonts ofl/rubik, nunitosans, notosansmath, ibmplexsans, ibmplexmono,
   bricolagegrotesque into ~/.fonts, fc-cache), and `pip install playwright==1.63.0`.
2. Notes PDFs, one per lesson, with chapter numbers taken out:
   `DENUMBER_DUMP=cut python3 pipeline/lessons/engine/notes_denumber.py <pack>/site/make_site.py <pack>/universal.json
   <pack>/worklist.json videos.json books site --pdf-only`. Open three PDFs and check: no chapter or unit numbers, figures
   numbered from 1, chapter titles in quotes where a number was, no college names.
3. Descriptions (site/descriptions/*.txt from the same run): check each has the notes link and no unit or lesson number.
4. Hooks: write `ch-thermo/thumbs.json` with subject, topic and one hook per lesson (at most 40 characters, a question the
   lesson answers). No t11/t14/t15 build.
5. t16 (load the ufe-t16-thumbnails skill first). Fetch thumbs/t16_split/ from the data pack (v52+); save the .py.txt files
   as .py; study t16_looks.py and examples_looks.py; open samples/chem.html. Write one specs.py whose specs() returns one
   dict per lesson: key, dept ('chem'), subject, title, question (the hook), takeaway (1-2 words in
   <span class="hl">), drawing, boxes, page_title. Draw the lesson's own book example in the department style with the
   helpers, computed in Python and worked to the answer: PV and TS diagrams with labelled states, Rankine and refrigeration cycles with state numbers, steam-table points on IF97, P-x-y and T-x-y diagrams, fugacity and residual curves, equilibrium-conversion vs temperature; every number from the book example. Labels say "Book example". No unit or lesson numbers, no
   college names, nothing the example does not have, no two lessons with the same picture. The right side stays inside
   x 650-1250, y 40-690, and out of the corner x>1150, y>645. Build with `python3 t16_split.py build specs.py <out>`; fix
   every FIX line until it prints OK, then look at t16_sheet.jpg and two thumbnails at full size.
6. Upload sheet: `make_subject.py ch-thermo --lessons --notes --thumbs --out --universal --videos` must print OK, with each
   lesson's thumbnail column set to its `<key>_t16.jpg`. Two make_subject.py bugs to fix in your local copy: its college
   check reads plain "bits" as BITS (match only "BITS" in capitals or "BITS Pilani"), and key moments carry raw SVG
   <tspan> markup from trap lines: strip the tags (superscript as ^(...), subscript as _x) and unescape &amp;amp;. Check the
   sheet for "tspan" and "&amp;amp;".
7. Deliver: commit `ch-thermo/` (pdf/, descriptions/, thumbs.json, t16/ with the <key>_t16.jpg files, t16_sheet.jpg and
   specs.py, upload_sheet.html, upload_sheet.json, videos.json) to a new branch `deliver/ch-thermo` and push.

Do not write to /mnt/project-files or the person's computer, and do not message the person. Hand back in under 12 lines
by messaging the thread that asked (thread id cmsg_01VwvcZRx1mMD7zJQeF8gbhCSEDpjn61f27m6aCSWHGR7t): the commit, the
checks, what each t16 drawing shows in a few words, anything that did not fit.
