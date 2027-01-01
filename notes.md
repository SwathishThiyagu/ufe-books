# Writers' notes on the syllabus data (CSE)

## c-coa-u2

- SRM: its unit 1 ("Introduction", 21CSC211J) lists only "SISC- RISC" (a typo for CISC) and memory models; nothing in it supports the SRM coverage marks on subtopics 2.1–2.4 and 2.6.
- NITT: its unit 2 list is mostly arithmetic (add/sub, multiplication, division, floating point, SSE/AVX), which belongs to Unit 3; only the first four items are ISA. Typo "Parallelissm".
- Whole-course lists: NITK unit 3, Manipal unit 2 and IITD unit 1 each list topics from Units 3–6 (ALU, datapath, control, memory, I/O).
- NITC: the course used, EC2003E, is an ECE 8086 course; its list includes pin diagram, clock and timing diagrams, which do not belong in this unit.
- Anna Univ: unit 5 ("Processing and Pipelining") also lists hardwired/microprogrammed control and pipelining, which are Units 4–5.
- Christ: marked for "Instruction formats and encoding", but its list has no such item; its list mixes Unit 1 and Unit 3 topics.
- Packet `out` (03_Books/…) differs from queue.json `out` (books/…); the book follows queue.json.
- Web lookups failed in the writer's session, so the Sources links were not opened (the page says so).


## c-coa-u1

- IITM is in `taught_at` and `main_course_at` but has no `where` row and is missing from `syllabi_compared`; Manipal is in `syllabi_compared` but has no `where` row.
- IITD (COL2016) and IITB (CS 230) `where` rows put each whole course under "unit 1" with an empty title. IITB's topics have week numbers fused into the text ("FSMs 4 FSM", "…7 Mid-sem Week 8 Superscalar…"); IITB's real unit 1 is logic gates and K-maps, and its von Neumann match comes from week 5.
- NITC `course_used` is "Computer Architecture and Processors (EC2003E)": an ECE 8086 course not in NITC's `course_names`; its "unit 1" list is the whole 40-item course.
- SRM `course_used` is 21CSC211J (Computer Architecture and Operating Systems), not SRM's own "Computer Organization and Architecture" course; "SISC- RISC" is probably a typo for CISC; SRM is marked for bus structures and operational concepts though its list names neither.
- `unis` vs college lists: NITT lists "Performance" but is missing from the performance subtopic's `unis`; NITK is marked for performance, von Neumann/Harvard and the power wall though its three-item list names none; NITT is marked for history and functional units on "Introduction" alone.
- Lists reaching into later units: NITT unit 1 includes Patterson–Hennessy ch. 2 topics (operations, operands, representing instructions, logical ops, decisions) = universal Units 2–3; Christ unit 4 includes memory addresses, signed add/subtract, fast adders, multiplication (Units 2–3).
- Fact to check: the book gives TIFRAC as commissioned in 1960; sources differ (1960 or 1962).


## c-coa-u6

- Christ: its `where` row is Unit 1 "Combinational Circuits" (K-maps, adders, PAL/PLA), matched only on "ROM", yet Christ is marked as teaching 6.1, 6.2, 6.5, 6.7 and 6.8.
- SRM: the course is an operating-systems one (21CSC211J, Unit 5 "Memory Management"); its last topic is a run-on string of lab experiments pasted from the lab list.
- NITC: the row is an ECE 8086 course (EC2003E, Unit 1); only memory read/write cycles and memory-mapped vs peripheral I/O relate to this unit.
- Whole course listed as one unit: IITD, IITB, NITK and Manipal. NITK's title "Example RISC ISA" does not match its list. IITB's items have week numbers merged in ("SMTs 10 Memory hierarchy including virtual memory 11 More on Caches").
- Likely missing coverage dots: IITB lists "Storage and I/O" but is not marked for 6.6 or 6.7; Manipal lists "Magnetic hard disk" but is not marked for 6.6.
- Standard values written from memory (no web): typical access times in Fig 6.1.1, EEPROM endurance 10⁵–10⁶ cycles, 64 ms DRAM refresh, ~600 MB/s SATA limit.


## c-oop-u3

- SRM: its unit-3 list is mostly Unit 2 and Unit 4 material (constructors, static members, overloading, operator overloading); only the last three items are inheritance, and its abstract-class item belongs to Unit 4.
- NITK: the row is its Unit 1 "Fundamentals of OOP", a whole-course list (exceptions, generics, STL, Factory patterns), with comma-split fragments like "and message passing".
- Manipal: the row is Unit 1 (Java basics, ending at "Inheritance basics"), yet Manipal is credited with virtual bases, interfaces and packages; the Manipal unit that covers packages and interfaces looks missing.
- Anna Univ: the row lists no overriding, interfaces, packages or aggregation, but chapters 3.5 and 3.7–3.9 credit Anna; its title "Inheritance and Compile Time Polymorphism" also covers Unit 4 overloading. Check which Anna course the credit comes from.
- NITC: the course used is EC2021E, which looks like an ECE course code; check it is the right course.
- Christ: `course_names` has a stray prefix, "1 Object Oriented Programming Using C++".
- From memory (web blocked): JEP 513 final in JDK 25; `typing.override` added in Python 3.12. All code examples were compiled and run (g++ 13.3, OpenJDK 21, Python 3.13).


## c-oop-u5

- NITC: course used is "Object Oriented Programming (EC2021E)"; the EC code suggests an electronics course — check it is the right one for CSE.
- Christ: course used is the Python course, yet it is credited for "STL containers" and "Generics in Java", which that unit does not list; `course_names` has a stray prefix "1 Object Oriented Programming Using C++"; its "Decorators and metaclasses" has no subtopic anywhere in the syllabus.
- Anna Univ: credited for "Generics in Java", but its C++ unit does not list generics.
- Anna Univ and NITC: both list "String" (no subtopic covers it), "IO streams" (belongs to Unit 6) and "hashes" (covered as `unordered_map` in 5.4).
- SRM: Unit 4 mixes in inline, friend and virtual functions (Units 2 and 4) and its unit title is empty. Manipal: unit includes multithreading and JavaFX (Unit 6). NITK: its "unit" is the whole course description cut into fragments, including Factory and Abstract Factory (Unit 6).
- From memory (web blocked): Java 5/7 feature dates, Python 3.11/3.12 features, C++23 items (`flat_map`, `std::generator`), Project Valhalla, textbook editions. All programs compiled and run (g++ 13.3, Java 21, Python 3.13).


## c-oop-u6

- NITC: its row is Unit 6 "Templates" (templates, STL, iterators, hashes), which belongs to Unit 5; only "iostreams and other types" maps to 6.1.
- Christ: its row is Python "Advanced OOP Concepts" (packages, exceptions, iterators, decorators, metaclasses), which belongs to Units 3 and 5; only "design patterns" maps to 6.7. Christ is credited with multithreading, events and JavaFX, which its Python course does not list — probably from its "Java Programming" course.
- Manipal: its row lists exceptions and generics (Unit 5) beside threads and JavaFX; Manipal is credited with 6.2 and 6.3 (file streams, binary files) though its row lists no file topics.
- SRM and NITK have no `where` rows but are credited with subtopics (SRM 6.2–6.5, NITK 6.4).
- The JavaFX listing in 6.6 was not compiled (JavaFX not installed); all other C++/Java programs were compiled and run (GCC 13, OpenJDK 21).


## c-oop-u4

- Manipal: mapped unit is ICT 2122 Unit 3 (exceptions, threads, generics, JavaFX), which matches Units 5 and 6, not polymorphism.
- SRM: Unit 3 row has an empty title and mostly covers constructors, static members and inheritance (Units 2 and 3); only overloading, operator overloading and abstract classes belong here.
- NITK: Unit 1 lists the whole course, down to design patterns, with oddly split items ("and message passing").
- Duck-typing subtopic: its `unis` include Anna, SRM, NITK and NITC, which teach in C++; only Christ lists duck typing — the match was probably made on "dynamic method".
- "Base class pointers to derived class objects" is tagged advanced because only Anna lists it on its own, but every course needs it before virtual functions.
- Christ: `course_names` has a stray "1 " prefix ("1 Object Oriented Programming Using C++").
- Anna and NITC put the this pointer and virtual base classes in this unit; the book sends readers to Units 2 and 3 for those.
- All programs compiled and run (g++ 13.3 C++17, Python 3.13, OpenJDK 21); CS2023 mention in 4.1 is from memory.


## c-coa-u5

- SRM: the `where` row (21CSC211J unit 3, "Process Management") is operating-systems content (scheduling, IPC, synchronisation), matched only through "Multi threading Models" (software threads); SRM's coverage of 5.1, 5.3, 5.7 and 5.9 needs checking.
- IITB and IITD: both rows are the whole course flattened into "unit 1"; IITB's items are mangled weekly-schedule strings ("computer organization 6 Instruction pipelining 7 Mid-sem Week 8 Superscalar processors…").
- NITC: `course_used` is "Computer Architecture and Processors (EC2003E)", an ECE code not in NITC's `course_names`; NITC has no `where` row.
- Anna: credited with all nine subtopics, but its row (CS25C06 unit 6) lists only stages, the timing diagram and hazards.
- Mixed units: Manipal unit 2 and Christ unit 5 mix Unit 3, 4 and 6 content (Booth's algorithm, control unit, cache) with pipelining; NITT unit 3 includes building the datapath (Unit 4).
- From memory (web blocked): Core i7 920 ~14 stages and 130 W, Cortex-A8 ~2 W, Hamacher stage names, MIPS Cause codes 10 and 12, handler address 0x80000180. Cortex-A8 13-stage dual-issue in-order pipeline confirmed by web search.


## c-coa-u4

- Subtopic 4.2 ("Register transfers and executing a complete instruction") is tagged advanced and limited to Manipal and Christ, but it is core basic-processing-unit material that hardwired and microprogrammed control depend on; it should probably carry 4.1's universities and lose the tag.
- NITT is listed for hardwired (4.5) and microprogrammed (4.6) control, but its own list (datapath plus pipelining) names neither.
- IITD (Unit 1, no title, 13 topics), NITK (Unit 3, 27 topics) and Manipal (Unit 2, 21 topics) are whole-course lists, not unit lists; NITK's title "Example RISC ISA" does not match its topics.
- Anna Univ Unit 5 also lists universal Unit 2 (ISA, RISC vs CISC, addressing modes) and Unit 5 (pipelining) material.
- Merged strings: Christ "Restoring and Non Restoring algorithms-Fundamental concepts"; NITT "…Matrix Multiply Hardware Design language". Christ's unit title "Arithmetic & Logic Unit" covers only half its topics.
- NITC `course_used` "Computer Architecture and Processors (EC2003E)" is an EC course not in NITC's course names; SRM, IITM, IITB and NITC have no unit mapping.
- Checked by web search only: Wilkes 1951 microprogramming / EDSAC 2 in 1958; 68000 microcode plus nanocode; Intel 2018 microcode updates for Spectre v2.


## c-coa-u3

- SRM: the row is Unit 1 "Introduction" of a combined architecture and OS course and lists only "Number System" from this unit, yet SRM is tagged on six subtopics (add/subtract, multiplication, division, IEEE 754, ALU, number representation).
- NITC is tagged on all 9 subtopics but has no row for this unit; its course used, EC2003E, is an ECE course.
- Christ Unit 5 mixes Booth and division with Unit 4 and 5 material (hardwired and microprogrammed control, multiple-bus organization, pipelining, data hazards); Christ is tagged on add/subtract, carry lookahead, multiplication and ALU, but its list shows none of them.
- Anna Univ Unit 3 includes digital-logic topics (combinational circuits, multiplexers, decoders) and a cut-off item, "Sequential".
- IITD and IITB rows are each course's whole topic list (unit 1, no title); IITB strings still contain week numbers ("FSMs 4 FSM").
- NITT, NITK and Manipal Unit 2 mix instruction-set topics (universal Unit 2) with arithmetic.
- Worked examples and quiz answers verified by script (Booth, restoring/non-restoring traces, IEEE 754 hex, CLA gate delays); FP16/bfloat16 layouts and IEEE 754-2019 confirmed by web search.


## c-data-u1

- NITK: marked on 1.1, 1.2 and 1.5 but has no Unit 1 `where` row; its course MA255N lists only statistics, EDA, hypothesis tests and dimensionality reduction, so nothing supports these marks.
- NITC: its row is unit 2 "Database for Data Science"; only the first 6 items fit this unit. Keys, normal forms (1NF–3NF) and SQL table operations belong to no unit of this subject; the NoSQL and big-data models belong to Unit 6. Nothing supports its 1.5 mark. Course code EC2023E looks like an ECE course.
- 1.4 "Types of analytics": only Manipal's list names it. Anna, SRM and NITT marks are not supported by their unit-1 lists (Anna matches only through its unit titles "Descriptive Analytics"/"Predictive Analytics"); NITT's mark on 1.2 is also unsupported.
- Whole-course lists: Manipal unit 1 (sampling, hypothesis tests, ANOVA, PCA), IITB's 40-item list and IITD's 25-item list are reused as `where` rows for Units 2–5. IITD's list starts with "Introduction to data science", yet IITD has no Unit 1 row or mark.
- Christ: unit 1 (big data, data lakes and warehouses, ecosystem) overlaps Unit 6.1 and 6.7; its 1.1 mark is weak. Unit 6.1 also overlaps chapters 1.2 and 1.5 (the book cross-references rather than re-teaches).
- SRM: unit 1 is mostly NumPy and Pandas (Unit 2 content).
- Parsing: merged items ("Data Science Process Introduction to Numpy: Numpy", "Index Hierarchy Data Acquisition: …") and fragments ("and transforming data", "and unstructured data"); NITT unit title empty.
- IITM's "Algorithms for Data Science" (not in `syllabi_compared`) looks like a different course; IITD `course_names` include "Modern Data Analytics in Materials Science".


## c-data-u6

- Coverage marks without support: only NITC and Christ have `where` rows; Anna Univ, SRM, NITT, NITK and Manipal are marked on all 6–8 subtopics with no unit list behind the marks.
- NITC: its unit 2 ("Database for Data Science", EC2023E) supports only 6.1 (big data characteristics) and 6.5 (NoSQL models and architecture), yet NITC is marked on all eight subtopics (Hadoop, MapReduce, YARN/Hive/Pig, Spark, warehouses, security). Most of its list (relational databases, keys, 1NF–3NF, SQL, parsing XML in Python) has no home in any unit of this subject.
- Christ: its list (AI742E0 unit 2) has no Hive, Pig, HBase, warehouse/lake or security/privacy items, yet Christ is marked on 6.4, 6.5, 6.7 and 6.8; its "Big Data Integration and ETL Processes" belongs to Unit 2 (data integration and ETL).
- IITM is in `taught_at` and `main_course_at` but missing from `syllabi_compared`.
- From memory (web blocked): NameNode ~150 bytes per file/block, dead-DataNode timeout ~10 min, Laney's three Vs (2001), Hadoop defaults (128 MB blocks, replication 3, 3 s heartbeat). DPDP Act ₹250 crore penalty confirmed by web search.


## c-data-u4

- IITB: the EE 353 unit 1 list covers the whole course (charts, regression, SVM, neural networks); only "Hypothesis testing; t-test; chi-squared test; non-parametric tests" belong here. It lists "chi-squared test" but is not marked on 4.6 because the match phrase "chi square" misses "chi-squared". Nothing supports its marks on 4.2 and 4.3.
- NITT: unit 5 list is time series, anomaly detection and feature selection (Units 5 and 2); its only link here is "chi-square based filtering", the source of its 4.6 mark.
- Manipal: unit 1 list spans Units 1–3 and 5; only sampling distributions, hypothesis tests, ANOVA and confidence intervals belong here. No subtopic owns confidence intervals (covered in 4.2).
- Anna Univ: the `where` row shows only unit 4 (t-tests, F-tests, ANOVA); its marks on 4.1–4.3 must come from another unit — from memory, AD3491 Unit 3 "Inferential Statistics".
- NITK unit 5 lists no estimation topic, yet it is marked on 4.3. SRM and NITC have no `where` row but are marked on several chapters.
- SciPy was not available to the writer; the orchestrator later ran the three SciPy blocks (ttest_1samp, chi2_contingency, f_oneway) with SciPy 1.18.1 and the printed outputs match exactly. From memory: Gosset's 1908 "Student" paper; the 2016 ASA statement on p-values.


## c-data-u3

- IITD, IITB and Manipal: each "unit 1" lists the whole course (SQL/ER, SVMs, neural nets, ANOVA, PCA…), not this unit's topics.
- NITC unit 4: includes its practical-session list with numbering fused into names ("Normalizing a database to normal form 3", "Parsing XML in Python 5"), plus Unit 2 topics (indexing, slicing, reshaping) and Unit 1's "scraping online/website data".
- Anna Univ unit 2 also lists regression, least squares, standard error of estimate, multiple regression and regression toward the mean, which belong to Unit 5.
- NITT is marked on 3.2 and 3.4 but has no `where` row; Christ is in `taught_at` but has no `where` row and no subtopic marks.
- 3.1 is tagged "advanced" with Anna only, but Manipal's "data tabulation" and "distributions" cover the same topic, so coverage looks under-counted.
- Topics with no match phrase: IITB's QQ plots, error bars and bubble charts; NITC's KDE plots (covered in 3.3, 3.7, 3.8).
- The Matplotlib, Seaborn and Plotly code was not run (libraries not installed); the page says so. pandas outputs come from real runs.


## c-data-u2

- Anna Univ: the packet maps AD3491 Unit 1 (data science process); nothing in it backs Anna's marks on 2.1, 2.2, 2.4, 2.7, 2.8. From memory (check): AD3491 Unit 4 "Python libraries for data wrangling" (NumPy, pandas, missing data, hierarchical indexing, combining datasets, pivot tables) is this unit's true home.
- SRM: its unit-2 list has no NumPy or pandas basics, so its marks on 2.1 and 2.2 must come from another unit.
- Subtopic 2.6 is tagged advanced but is core pandas (and Anna's Unit 4 lists it, from memory); consider removing the tag.
- Whole-course lists: IITB EE 353 "unit 1" is the entire course; Manipal unit 1 mixes Units 1, 3, 4 and 5 (hypothesis tests, ANOVA, PCA).
- NITT unit 5 is mostly time-series forecasting and PCA (Unit 5); only anomaly detection and feature selection fit, so nothing supports NITT's marks on 2.3 and 2.5.
- NITK unit 3's plotting items (heatmaps, pair plots, Seaborn, Plotly) belong in Unit 3; Christ unit 2 is Hadoop, NoSQL and Spark (Unit 6), only its ETL item fits 2.9.
- IITD (marked on 2.1, 2.2, 2.8) and IITM (in taught_at) have no `where` row.
- From memory: the 3.5 modified z-score cut-off; one-line summary of the DPDP Act 2023. All code run (NumPy 2.5.3, pandas 3.0.5).


## c-ai-u5

- IITB and NITC have no `where` row yet are marked on 5.1, 5.2, 5.5 (IITB) and 5.1–5.4 (NITC). IITB's course_used "AI and Data Science (CL 205)" carries what looks like a Chemical Engineering code.
- SRM: its row is Unit 4 "Knowledge Representation" (logic); only "Uncertain Knowledge and reasoning Methods" belongs here, but SRM is marked on 5.1, 5.2, 5.4, 5.7.
- NITT: its unit 4 is machine learning (decision trees, SVM, perceptron, MLP) = universal Unit 6; only "Bayesian belief networks" fits, yet NITT is marked on 5.1, 5.2, 5.7.
- NITK: unit 3 "First order logic" is mostly Unit 4 material; marked on 5.8 (non-monotonic and temporal reasoning) but lists neither.
- Manipal: the course is a mechatronics one (MET 3104) with the whole course listed as unit 1; it supports only fuzzy logic (5.7), yet Manipal is marked on 5.1–5.4.
- Anna Univ: marked on 5.7 (fuzzy), but the CS3491 unit 2 list has no fuzzy item.
- IITM: course name "Artificial Intelligence DAXXXX" has a dummy code (book prints "Artificial Intelligence").
- From memory: dates for Reiter, McCarthy, Doyle, Allen, Dempster, Shafer, Zadeh; Rich & Knight contents. Web search confirmed AIMA 4e ch. 12–13 titles and the Sendai fuzzy subway (1987).


## c-dbms-u2

- 2.2 Keys is tagged `advanced` but is core: lists only anna and nitt, yet NITK and Manipal both list "Keys" (the match phrases miss the plain word "Keys").
- 2.5 Set operations / product / joins is tagged `advanced` but is core: lists only nitt, yet NITK ("Complete set of operators", "Additional operators") and Manipal ("Set Operations", "Join Expressions") teach it, as does every algebra course. Both chapters were still written at advanced length (≤900 words) as the standard requires.
- Anna's `where` row (Anna Unit 3) is mostly ER material (participation, weak entities, ER-to-relations, ISA/EER) belonging to Unit 1; only its title's keys belong here.
- SRM's row (its Unit 4) mixes four units: Codd rules and referential integrity fit, but it also lists normalization (Unit 4), indexing and B-trees (Unit 6), PL/SQL (Unit 3) and ACID (Unit 5).
- NITK `course_used` "Systems and Databases (MA300N)" looks like a maths-department course rather than its "Database Systems".
- IITM and Christ have no `where` row; Christ's course shown is "Data Management for Machine Learning".
- Division has no subtopic (implied by NITK's "Additional operators"); covered in 2.6 with the "for all" query.
- From memory: Codd 1970 paper, Codd's theorem (1972), Codd's rules (1985, Computerworld), QBE (Zloof, IBM), Ingres/QUEL.


## c-ai-u4

- Anna Univ: marked on 6 of 8 subtopics but has no `where` row; its `course_used` CS3491 (as recalled) has no logic unit — check which Anna course these marks come from.
- Manipal: marked on 5 subtopics but has no `where` row; its `course_used` "Computational Intelligence for Mechatronics (MET 3104)" is not in its `course_names`.
- IITM: `course_names` entry "Artificial Intelligence DAXXXX" has a dummy code.
- NITK (MA301N unit 3): its list names neither propositional logic, frames/nets/rules, logic programming, natural deduction nor forward chaining, yet it is marked for 4.2, 4.3, 4.7, 4.8; the list also includes Unit 5 topics (conditional independence, variable elimination, fuzzy sets).
- NITT unit 2: marked for 4.3, 4.5, 4.6 with no matching item; the list mixes Unit 3 (game playing, alpha-beta), Unit 1 (goal-based agents) and lab exercises; its items follow Russell–Norvig 1st ed.'s FOL chapter ("representation change" = situation calculus, covered in 4.4).
- SRM unit 4 ends with "Uncertain Knowledge and reasoning Methods" (Unit 5); SRM is marked for forward and backward chaining but lists neither.
- NITC: the whole 40-item course is listed as "unit 1".
- Christ: "Rules based deduction system" suggests Christ should also be marked for 4.6 (forward/backward chaining), but it is not.
- Prolog programs not run (no Prolog installed); SWI-Prolog output punctuation in 4.8 from memory. From memory: 3-SAT ratio ≈4.3, Cook 1971, Coq→Rocq rename. Web search confirmed AIMA 4e (US) ch. 7–10; Wumpus model count (3 of 128) checked by script.


## c-data-u5

- IITD (COL2010) and IITB (EE 353) rows are whole-course topic lists filed as "Unit 1" (crosswalk shows only the relevant part).
- Manipal's row (CES 2103 Unit 1, Introduction to Analytics) is mostly Unit 1–4 material (analytics types, cleaning, hypothesis tests, ANOVA); only "Dimensionality reduction; PCA" belongs here.
- Christ's row (AI742E0 Unit 3: Hive, Pig, Impala, big-data visualization tools) belongs to Unit 6; only "Introduction to Machine Learning on Big Data" fits Unit 5.
- College topics with no universal subtopic: NITT's anomaly detection (distance/density-based outliers, LOF) — covered briefly in 5.1 and 5.6; NITT's feature-selection items — belong to Unit 2; NITK's autoencoder — covered in 5.5 and 5.7; Anna's survival analysis — only in 5.9's Beyond box.
- From memory: Rosenblatt 1958, Minsky–Papert 1969, backpropagation 1986, ID3 1986, CART 1984, Pearson 1901, Hotelling 1933, Fisher 1936, ImageNet 2012, transformers 2017; claim that Anna's AD3491 unit follows Downey's Think Stats. All numbers computed in Python; NumPy/pandas snippets run.


## c-ai-u3

- IITB is marked for 3.1 but has no `where` row; its course_used "AI and Data Science (CL 205)" looks like a chemical-engineering code. Manipal is in `syllabi_compared` with no `where` row; its course_used MET 3104 is a mechatronics course.
- IITM's course name has the dummy code "DAXXXX".
- Marks not supported by lists: Anna marked for 3.3 and 3.6 but lists only "adversarial search; constraint satisfaction problems (CSP)"; NITT marked for 3.5 and 3.6 but its unit-2 list has no CSP item; NITC marked for 3.1 with no game-playing phrase.
- Likely missing marks: 3.2 Minimax — Anna, NITT, Christ (they list games and alpha-beta); 3.4 — Christ ("Bounded Look-ahead Strategy and use of Evaluation Functions") and NITC ("Stochastic Games"); 3.6 — NITC and Christ.
- Lists reaching other units: NITT's and NITK's unit-2 lists are half logic (Unit 4); SRM unit 3 adds agents and rationality (Unit 1); NITC's and Christ's rows are whole-course or multi-unit lists; NITK fuses "Expectimax search Knowledge and Reasoning".
- Game trees, alpha-beta prunes, FC/AC-3 traces, 4-queens counts and cryptarithm answers computed by script. From memory: R&N 4e names and chapters, Knuth–Moore 1975, Mackworth 1977, Appel–Haken 1976, checkers solved 2007, Libratus 2017.


## c-ai-u1

- IITB: CL 205 is a Chemical Engineering probability/statistics course, listed whole as "unit 1"; nothing in it supports IITB's marks on 1.1–1.3.
- Marks with no support in that college's own list: SRM 1.1–1.5; Anna 1.4, 1.5; NITT 1.2, 1.4, 1.7 (1.4 matched "Measure of performance … of search algorithms"); NITK 1.2, 1.7; NITC 1.5. Christ looks unmarked on 1.6 ("General Problem Solving; Characteristics of Problem").
- Lists running into other units: NITC lists its whole 40-item course; Anna, NITT, NITK and Christ include Unit 2–3 search, games and CSP; NITT has lab items pasted in ("Lab Component…", "etc"); SRM's items are run-on strings.
- IITM's course name "Artificial Intelligence DAXXXX" has a dummy code.
- IITM and IITD have no `where` rows; Manipal has none either yet is marked on 1.1, 1.2, 1.3, 1.5, 1.7; its `course_used` (MET 3104, mechatronics) is not in its `course_names`.
- "Toy problems" is tagged advanced only because its match phrases are narrow; these are standard textbook examples (Russell and Norvig class TSP as a real-world problem).
- From memory: R1/XCON 1980, Lisp-machine collapse 1987, Bhashini, AskDISHA, DigiYatra, IndiaAI Mission 2024, NIST AI RMF and ISO/IEC 42001 (2023), Rich & Knight's production-system table.


## c-dbms-u1

- Christ: course used is AI433 "Data Management for Machine Learning" (unit-2 list = ETL and data cleaning); nothing supports Christ's marks on 1.1–1.5 and 1.7. Mapping should use Christ's own "Database Management System" course.
- Anna Univ: the row is unit 3 of CS25C13 with a "title" that is a fragment of the topic list; the same row is reused for Unit 2. Anna is credited for 1.1–1.4 but no Anna row lists database concepts (earlier units missing). SRM same gap: row is unit 2 (ER only, empty title), yet credited for 1.1–1.4.
- IITM is in `taught_at` and `main_course_at` but has no `where` row, is not in `syllabi_compared` and has no marks. IITD is in `syllabi_compared` but has no Unit 1 row, though its whole-course list starts with "Data modeling; database design".
- Whole course listed as "unit 1": IITB (fragments like "and transaction processing"), NITC (25 items), Manipal (37 items). NITK's list also has relational algebra and aggregate functions (Units 2–3); NITK `course_used` "Systems and Databases (MA300N)" is not among its `course_names`.
- Missing marks: 1.6 missing NITT ("relationships; relationship types"), IITB and Manipal; 1.7, 1.8 ("Extended E-R Features") and 1.9 ("Reduction to Relational Schemas") missing Manipal.
- Overlap: 1.5's keys overlap Unit 2's "Keys: super, candidate, primary and foreign keys" (book covers entity-set keys, points to Unit 2).
- Checked by web search only: NPTEL 106105175, CODASYL DBTG report (1971), ISO GQL (2024). From memory: IMS for Apollo (late 1960s); Silberschatz 7e notation details.


## c-ai-u6

- IITM's course name "Artificial Intelligence DAXXXX" has an unfilled code. IITM, IITD and NITK have no `where` rows (NITK has a `course_used`, MA301N).
- Anna Univ's row is CS3491 Unit 5 (neural networks), with lab exercises and outcome text mixed in ("45 PERIODS PRACTICAL EXERCISES", "OUTCOMES"…); nothing in it supports Anna's marks on 6.4, 6.5, 6.7, 6.8.
- IITB's CL 205 row is a probability/statistics unit from a chemical-engineering course; only "Introduction to supervised learning" fits, so its marks on 6.1 and 6.5–6.7 are unsupported.
- NITC and Manipal rows each list the whole course as "Unit 1"; Manipal's course is mechatronics (MET 3104) and its marks on 6.1, 6.8, 6.9 (MYCIN, DART) are not in its list (nearest: "rule-based decision-making").
- Christ's row (Unit 4, Planning and Learning) has no expert-system, MYCIN or DART item, so its 6.8 and 6.9 marks are unsupported; it also lists genetic algorithms (a Unit 2 subtopic).
- SRM topic strings are run together ("Mean Ends analysis Learning", "…models Introduction to expert system").
- NITT's unit lists SVMs (no AI subtopic covers them) and Bayesian belief networks (Unit 5).
- Web search: DART (Stanford with IBM, ~1981). From memory: MYCIN ~450 rules and 0.2 CF threshold, EMYCIN → PUFF and SACON, CLIPS (NASA, 1985).


## c-ai-u2

- 2.7 Genetic algorithms: SRM, NITT and Christ are marked but their listed units have no GA item; NITC lists "Evolutionary Computation" but is not marked.
- 2.6 Local search: SRM is marked, but its unit lists no local search or hill climbing.
- IITB (marked 2.1, 2.6) and Manipal (marked 2.1, 2.5) have no `where` row; IITB's course used is CL 205 (a Chemical Engineering code); Manipal's "Computational Intelligence for Mechatronics (MET 3104)" is not in its course names.
- IITM's course name carries a stub code, "Artificial Intelligence DAXXXX".
- College lists: NITC's row is its whole 40-item course; NITT includes lab fragments ("Lab Component (Exercises similar to the following)", "etc"); NITK's "(RBFS SMA*" has an unbalanced parenthesis; Christ lists "Introduction" twice; Anna's unit also covers adversarial search and CSP (Unit 3).
- No subtopic of their own: memory-bounded search (IDA*, RBFS, SMA*; NITT, NITK, Christ) — covered in 2.5; local beam search (NITK) — in 2.6; NITC's "searching with nondeterministic actions" — short paragraph in 2.1.
- From memory: Dijkstra 1959, A* 1968, simulated annealing 1983, Korf 1985, NASA ST5 evolved antenna, NSGA-II from Kalyanmoy Deb's group (IIT Kanpur). 8-queens hill-climbing rates (~14%, ~94% with sideways moves) computed by script.


## c-dbms-u3

- Joins (3.5): only SRM is marked and the chapter is tagged advanced, but Anna Univ ("join and its types"), NITK ("JOIN operations") and Manipal ("Join Expressions") list joins too — a core topic. The book follows the tag but names all four.
- PL/SQL (3.9): Anna and SRM are marked, but neither list has PL/SQL, cursors, procedures or triggers; SRM is also marked for views but lists none. These marks probably come from units not in the packet. (3.9 runs 1,015 words, mostly code, above the 900-word advanced target.)
- SRM: its unit-3 list includes relational algebra (Unit 2) and functional dependencies (Unit 4).
- NITT: marked for set operations and nested subqueries, but its list only says "Querying in SQL". NITT and NITK both list embedded SQL, which no subtopic covers (short note in the 3.9 lead).
- Christ: marked for 3.1, 3.2, 3.6, 3.8 but has no `where` row; its course (AI433, "Data Management for Machine Learning") is not a DBMS course.
- IITM, IITD, IITB and NITC: no `where` rows and no coverage on any chapter, though IITB's CS 317 lists SQL.
- NITK's row is its Unit 2 "Normalization" from MA300N (mixes Unit 4 with SQL; MA300N is not among NITK's course names). Manipal's row is its whole course.
- Web search: MySQL ignored CHECK before 8.0.16. From memory: SQL*Plus exit commits, ADD_MONTHS end-of-month rule, MOD sign with negatives, quoted Oracle error messages, SQL Server allowing one NULL in a UNIQUE column.


## c-dbms-u4

- IITM: in `taught_at` and `main_course_at` but has no `where` row and is missing from `syllabi_compared`.
- SRM: its Unit 4 mixes in Codd rules and referential integrity (Unit 2), indexing, ISAM and B-trees (Unit 6), PL/SQL (Unit 3) and ACID (Unit 5); unit title empty. Credited for 4.2 and 4.6 but its list names no FDs or decomposition.
- Probably missing coverage dots: IITB lists "Relational database design and normalization" but is credited only for 4.1; NITC lists "Normal Forms" but is not credited for 4.4 or 4.5.
- Manipal: credited for 4.2, 4.6, 4.7, but its list has only "Features of Good Relational Design" and "Atomic Domains and Normalization" (credit probably from another course or unit).
- Christ: course used is an AI course (AI433) whose only matching item is "Schema design and data normalization", yet Christ is credited for 4.2, 4.4, 4.5.
- Anna Univ: the CS25C13 row names no minimal cover, MVD/4NF or JD/5NF, yet Anna is credited for 4.3, 4.7, 4.8.
- NITK: course used "Systems and Databases (MA300N)" has a maths code and is not in NITK's `course_names`; its Unit 2 also lists SQL topics (Unit 3).
- Whole course listed as "unit 1": IITD, IITB, NITC, Manipal.
- Web search: Armstrong 1974, BCNF 1974, Fagin's 4NF paper (1977). From memory: Fagin's 5NF paper (1979), Kent 1983.


## c-algo-u3

- Fractional knapsack: NITT ("Knapsack problem" in its greedy unit 2) and NITK ("Knapsack Problem" right after "Elements of Greedy Strategy") are probably missing from this subtopic's `unis`.
- Anna Univ: credited for MST, Dijkstra and optimal merge patterns, but its CS25C12 unit 3 list names none of them; "Knapsack 0" is a cut-off "0/1"; `course_names` has the fused "Algorithmsforvlsiphysicaldesignautomation".
- IITM: in `taught_at` and `main_course_at` but has no `where` row and is not in `syllabi_compared`.
- Whole-course lists: IITD and IITB as unit 1 with empty titles; NITK's unit 2 title "Recurrences, Analyzing recurrences" does not match a list running to FFT and NP-completeness; NITC's unit 1 is its whole course; Manipal's unit 3 title "Conquer, Decrease and Conquer" is cut off and its list spans Units 2 and 4–7.
- SRM: unit 3 includes "Tree traversals" (not greedy) and dynamic-programming topics (Unit 4), with items run together ("Prims algorithm Introduction to dynamic programming").
- Topics no subtopic owns: NITK's Bellman–Ford (covered briefly in 3.6); NITC's Horn formulas (in 3.1).
- Web search: Duan et al. O(m log^(2/3) n) shortest paths, STOC 2025 best paper. From memory: Huffman 1952, Dijkstra 1959, Borůvka 1926. C and Python programs compiled and run (gcc 13.3, Python 3.13).


## c-dbms-u5

- No `where` row, but credited: Manipal for 5.1 and 5.3–5.6; Christ for 5.1, 5.3, 5.4, 5.8, 5.9 (including ARIES) — Christ's course used, "Data Management for Machine Learning (AI433)", is an unlikely source for ARIES. IITM has no row either.
- Likely missing coverage dots: NITK lists "database recovery management" and NITC lists "Database recovery concepts and techniques", but neither is credited for 5.8 or 5.9; NITC lists "Optimistic Concurrency Control" (covered in 5.5) but is not credited there.
- Dots the lists do not support: NITT credited for 5.6 deadlocks but lists none; SRM credited for 5.1, 5.2, 5.5 but its list has no states, no ACID (in its Unit 4) and no timestamps; Anna credited for 5.7 granularity and 5.9 but its list has only "Isolation Levels" and a cut-off "Log-Based".
- SRM's row mixes in PL/SQL items (Unit 3) and database security, mandatory access control and multilevel security, which no subtopic in the universal syllabus covers; its item "Two-Phase Control Commit" confuses two-phase locking with two-phase commit (the book flags this in a trap).
- Whole-course lists: IITD, IITB and NITC rows are each a whole course filed under "unit 1".
- From memory: default isolation levels (PostgreSQL and Oracle READ COMMITTED, InnoDB REPEATABLE READ), PostgreSQL deadlock_timeout 1 s and error 40P01, MySQL error 1213 and InnoDB victim choice, paper years (Härder–Reuter 1983, Eswaran et al. 1976, Kung–Robinson 1981, ARIES 1992, Berenson 1995).


## c-algo-u1

- IITM is in `taught_at` and `main_course_at` but has no `where` row, no `course_used`, and is missing from `syllabi_compared`.
- `course_names` mixes in other courses: a garbled Anna name ("Algorithmsforvlsiphysicaldesignautomation"), IITB Game Theory, NITT/NITK Randomized Algorithms, NITK Approximation Algorithms, NITC Algorithmic Graph Theory; Christ appears twice (singular "Algorithm").
- Whole course as one unit: IITD, IITB and NITC rows are whole courses as "unit 1" with empty titles (NITC's follows Dasgupta–Papadimitriou–Vazirani's chapters); NITK's row is its unit 2, running from divide and conquer to NP; Manipal's list is cut off at "Divide and".
- Coverage dots the rows do not support: Anna on 1.1, 1.2, 1.4, 1.6, 1.8; SRM on 1.8 (no master theorem listed); NITK on 1.1 and 1.3–1.6 (its unit 1 row looks missing); NITC on 1.1 and 1.4–1.6; Manipal on 1.1 and 1.2 (probably its unit 1); Christ on 1.1.
- Topics belonging elsewhere: Anna "probabilistic analysis" and IITB/NITC "lower bounds" belong in Unit 7; NITT "Tournament method" belongs with Unit 2's "Finding maximum and minimum"; NITT "pre-processing of coefficients" has no subtopic (covered briefly with Horner's rule in 1.6).
- Typos: SRM "O, O, Ө, ω, Ω" (second O should be little o); SRM "Solution of recurrence relations" appears three times; SRM lists little-omega, which the 1.5 title omits (chapter covers it); Christ items split mid-phrase ("Polynomial Vs" / "Exponential Algorithms", "Average" / "Best and Worst case complexity").
- Course codes to check: Christ's `course_used` is a BCA course (BCA433) in a B.Tech-scope subject; NITK's MA251N looks like a maths-department code.
- Web search: CLRS 4e (2022) has Akra–Bazzi in Section 4.7; KeY Timsort bug 2015. From memory: Knuth's five properties, notation history, Bentley–Haken–Saxe 1980, 2008 Gödel Prize (smoothed analysis), 2011 hash-flooding, quicksort ≈1.39 n log₂ n. C programs compiled and run (gcc 13.3).


## c-algo-u2

- NITC is missing from two `unis` lists: its "Multiplication of two numbers" belongs in 2.6 (now Anna only) and "Maximum Sum Contiguous Subsequence" in 2.7 (now SRM only, listed under both D&C and DP).
- Topics no universal subtopic covers: SRM's "closest pair problem"; NITC's "Medians", "Order statistics" and "Selection in expected/worst-case linear time".
- Anna CS25C12 unit 2 lists only merge sort, long integer multiplication, Strassen, master method and job sequencing; its marks on 2.2, 2.4, 2.8, 2.9 and quick sort are unsupported. Job sequencing belongs in Unit 3 and the master method in Unit 1 (SRM also lists a master theorem proof).
- Other unbacked marks: NITT on 2.2 and 2.3 (list has only "Divide and Conquer method" and Strassen); NITK on 2.4 (no max-min item).
- IITD, IITB and NITC rows are whole-course lists under "unit 1" with empty titles; NITK unit 2 is also whole-course; Manipal unit 3 ("Conquer, Decrease and Conquer", title looks truncated) lists the rest of its course.
- Anna `course_names` has a run-together entry, "Algorithmsforvlsiphysicaldesignautomation".
- The three advanced chapters run 917–947 words (slightly above the 900 target). All programs run and traces checked by script. From memory: matrix-multiplication exponent just below 2.372, AlphaTensor 47 multiplications (4×4 mod 2), Karatsuba 1960, Harvey–van der Hoeven 2019.


## c-algo-u4

- Anna Univ: "Knapsack 0" is "Knapsack 0/1" cut at the slash; its unit lists no Floyd–Warshall or TSP, yet Anna is credited for 4.6 and 4.8; `course_names` includes the run-together "Algorithmsforvlsiphysicaldesignautomation".
- SRM: its unit lists no Floyd–Warshall or TSP but SRM is credited for both; first item is three topics run together; "Prims algorithm Introduction to dynamic programming" is two items fused.
- NITK: the row is the whole course (25 items); credited for 0/1 knapsack and Floyd–Warshall, but its "Knapsack Problem" sits under Greedy (likely fractional) and its graph items are Bellman–Ford and Dijkstra, not Floyd.
- Manipal: TSP and the second "Knapsack Problem" sit under Branch and Bound (Unit 5), yet Manipal is credited for 4.8; unit title "Conquer, Decrease and Conquer" is a fragment and the list spans most of the course.
- Christ: "optimal parameterization" should be "optimal parenthesization"; Christ is credited for 0/1 knapsack, which its list does not name.
- NITC: credited for TSP, but no TSP item appears in its list.
- Whole course as "unit 1": NITC (40 items), IITD, IITB.
- NITT: "longest common subsequence Multistage graphs" is two items fused.
- IITM has no `where` row.
- From memory: Roy 1959, Warshall 1962, Floyd 1962, Held–Karp/Bellman 1962, CLRS 3e ch. 15 and 25. All numbers computed by script; C programs compiled and run (gcc 13.3).


## c-algo-u5

- Anna Univ's Unit 5 ("Solvability and Tractability") mixes P, NP and NP-complete topics (this subject's Unit 7) with backtracking and branch and bound; it is effectively Units 5 and 7 combined.
- SRM's Unit 4 list includes graph searches (DFS/BFS, Unit 6) and Floyd–Warshall (Unit 4), and repeats "Travelling salesman problem using branch and bound example" three times.
- NITT's row (Unit 5, "NP Problems") is the NP-completeness unit and belongs to Unit 7; NITT is credited on the Hamiltonian-cycles chapter only because "Hamiltonian cycle" appears there as an NP-complete problem, not as backtracking.
- Manipal's Unit 3 list ("Conquer, Decrease and Conquer") covers the whole course, insertion sort to TSP; the title looks wrong.
- Christ's Unit 5 also lists random number generators and primality testing (Units 6 and 7).
- Web search: 27-queens count computed at TU Dresden (2016); Concorde's optimal pla85900 tour (2005–06). From memory: Knuth 1975, Kuhn 1955, Land and Doig 1960. N-Queens C program compiled and run; all bounds and counts checked by script against brute force.


## c-algo-u6

- Anna Univ: the row is Unit 4 (string matching and convex hull) and supports only 6.7–6.9; its convex hull (Unit 2) and multithreaded-algorithms items belong elsewhere. Nothing supports Anna's marks on 6.2–6.6 (possibly an Anna unit missing from the packet).
- SRM: the row is Unit 5 (randomized, approximation, NP-completeness = Unit 7 material); only Rabin–Karp fits. The BFS/DFS mark seems to come from the lab list pasted in as the last topic.
- NITK: course code MA251N looks like a maths course — check it is the right one. The row (Unit 2, "Recurrences") lists the whole course; only FFT and Rabin–Karp fit; nothing supports its marks on 6.1, 6.2, 6.3, 6.5, 6.6.
- NITC: whole course as Unit 1, in Dasgupta–Papadimitriou–Vazirani chapter order; supports 6.8 and 6.9; flows (6.5, 6.6) appear only indirectly via "Linear Programming and Reductions".
- Manipal: title "Conquer, Decrease and Conquer" is truncated; its string-matching item is Horspool's input enhancement, not naive or Rabin–Karp (short Horspool section added to 6.7); the list also carries Unit 3–5 topics.
- Christ: "Lower Bound Theory" belongs to Unit 7; "Essential" is a stray fragment; Christ is marked for 6.9 with no matching item.
- 6.6 (push-relabel and min-cost flow): no college list names either topic.
- 6.1 (advanced) runs 939 words, slightly above the 900 target. From memory: AKS (IIT Kanpur, 2002), Cooley–Tukey 1965 and Gauss ~1805, Lamé's bound, push-relabel bounds, the 2022 almost-linear max-flow result, ML-KEM using the NTT. All numbers and code outputs computed/run in Python.


## c-dbms-u6

- NITK is in `taught_at` and credited on 6 of these subtopics but has no `where` row; IITM has none either. NITK's `course_used` "Systems and Databases (MA300N)" looks like a maths-department course rather than its DBMS course.
- SRM's Unit 4 list mixes in Units 2–5 material (Codd's rules, normalization, PL/SQL, ACID); only "Indexing: Primary, Secondary, Multilevel; ISAM, B-Trees" belongs here.
- IITD, IITB, NITC and Manipal rows are whole-course topic lists labelled "unit 1".
- IITB's list covers key-value stores, distributed storage, replication and MapReduce, but IITB is missing from 6.8 and 6.9; IITD lists NoSQL but is missing from 6.9.
- Christ's row is AI433 Data Management for ML (nothing on indexing, hashing or distributed databases), yet Christ is credited for 6.3, 6.5, 6.8 — probably matched from another Christ course.
- Manipal's 6.1 (RAID) credit seems to come from "Data Storage and Querying" and "Storage" (recovery), not RAID; its "Measure of Query Cost" fits 6.7, but Manipal is not credited there.
- From memory (no lookups): RAID 1988, Bayer–McCreight 1972, Fagin 1979, Litwin 1980, Selinger 1979, CAP/Gilbert–Lynch 2002, MongoDB 4.0 transactions (2018), GQL (2024).


## c-ml-u6 (Codex, 5 Nov 2026)
- Packet `out` path is stale (old 03_Books/ path); queue.json holds the right one.
- Neighbouring syllabus lists mix clustering and instance-based learning, which belong to other ML units.


## ec-signals-u6 (Claude correction pass, 20 Nov 2026)
- Packet: no new subtopics for this unit; the exam course lists DFS, DTFT, z-transform and properties, and LTI analysis with z, all covered by chapters 6.1, 6.2, 6.4, 6.5 and 6.7.
- Packet `out` path is stale (old 03_Books/ path); queue.json holds the right one.
- The exam course also lists "Discrete-time signals and systems" and the sampling topics in the same unit; those live in the Sampling unit of this subject.


## ec-signals-u3 (Claude correction pass, 20 Nov 2026)
- Packet: no new subtopics for this unit. The exam course's unit 3 is "Fourier Transform & Laplace Transform": its Fourier topics (aperiodic transform, standard and periodic signals, properties, Hilbert transform and properties) are covered here, its Laplace topics in the Laplace transform unit.
- Frequency response, distortionless transmission and correlation are not in the exam course's list for this unit; they stay as chapters for the other syllabi.
- Packet `out` path is stale (old 03_Books/ path); queue.json holds the right one.

## ec-signals-u4 (Claude correction pass, 20 Nov 2026)
- Packet: no new subtopics for this unit; the exam course lists Laplace transforms, ROC, properties and the inverse transform (chapters 4.1 to 4.3). Its later unit "Continuous-Time LTI Systems" lists "Analysis of LTI System using Laplace and Fourier transforms", which chapter 4.4 covers (transfer function, poles and zeros, causality and stability, complete response, frequency response).
- The unit map (render.unit_map) cuts chapter titles at four words, so two boxes read "Properties of the Laplace" and "Inverse Laplace transform by"; a pipeline matter, not a packet one.

## ec-signals-u5 (Claude correction pass, 20 Nov 2026)
- Packet: no new subtopics for this unit. The exam course's practical sampling and aperture effect are covered in "Low-pass, band-pass and practical sampling" (natural vs flat-top sampling, the sinc droop with a worked example, inverse-sinc compensation). Its "Discrete Fourier series, DTFT, Z-transform and analysis of LTI systems using Z" belong to the subject's Z-transform and discrete Fourier analysis unit, so this book only points to them.
- "Quantization of sampled signals" is tagged advanced (one syllabus), but it is on the exam course's list; the chapter is kept full length.
- Packet `out` path is stale (old 03_Books/ path); queue.json holds the right one.

## ec-signals-u2 (Claude correction pass, 20 Nov 2026)
- Packet: no new subtopics for this unit. The exam course's unit "Continuous-Time LTI Systems" lists CT systems and their properties (covered in the classification unit), LTI systems, impulse response and convolution (chapters 2.1 to 2.3) and "Analysis of LTI System using Laplace and Fourier transforms" (Laplace transform analysis and Fourier units; chapter 2.6 now previews H(jω) and H(s) of the RC circuit and points there by topic).
- Packet `where` parsing: the Manipal entry's unit title is "Total Number of contact hours" and its topic list is the whole course; the IIT Delhi and NIT Surathkal entries also list whole courses under unit 1. These lists set no extra depth for this unit.
- Packet `out` path is stale (old 03_Books/ path); queue.json holds the right one.
- render.block puts a formula longer than 46 characters in a <pre> with its tags escaped, so a long formula with <sub>/<sup> prints raw tags; this book uses Unicode sub/superscripts in long formulas.


## ec-signals-u1 (Claude correction pass, 20 Nov 2026)
- The exam course's unit 1 topics list no system classification or system properties; chapters 1.5 and 1.6 stay for the other syllabi (that course likely teaches them with LTI systems).
- Its "Analogy between vectors and signals" was missing from the draft; chapter 1.7 now carries it (component c12 and the best approximation).
- Packet `out` path is stale (old 03_Books/ path); queue.json holds the right one.


## ec-circuits-u3 (Claude correction pass, 20 Nov 2026)
- Packet: no new subtopics for this unit. The exam course (EE25302) spreads this unit over its units "Phasors and AC steady state analysis" (chapters 3.1 to 3.4) and "Three phase circuits" (chapters 3.6 and 3.7); the three-phase chapter now has a 3-wire/4-wire unbalanced star example with a broken neutral, R-Y-B naming throughout, a phasor diagram, and an unbalanced delta long question with wattmeter readings.
- Packet `out` path is stale (old 03_Books/ path); queue.json holds the right one (books/ece/ec-circuits/). The coordinator's note said books/eee/; the book follows queue.json like the other library books.
- Packet `usual_sem` is 2 (the "Usually Sem 2" chip); the EE25302 exam course sits in semester 3.
- Packet `where` parsing: the Manipal, IIT Delhi and NIT Trichy entries list whole courses under one unit; they set no extra depth here. The Manipal unit title is "Total Number of contact hours".
- The draft's resonance long question belonged to the resonance unit; it was replaced by an unbalanced delta question.

## me-thermo-u1 (Claude correction pass, 20 Nov 2026; first of subject)
- Packet: no new subtopics for this unit. The exam course (ME25301) unit 1 also lists the continuum, the state postulate, state diagrams, the ideal gas equation of state and the thermodynamic temperature scale: covered in chapters 1.1, 1.3 and 1.5, with the full treatment left to "Ideal and real gases; equations of state" and "Thermodynamic temperature scale" by topic name.
- The packet's `where` also carries ME25301 unit 2 (energy, heat and work modes, moving boundary work, first law, steady and unsteady flow). Chapters 1.6 and 1.7 cover heat, work, the work modes and moving boundary work; the rest belongs to the First Law unit.
- Packet data: the SRM entry (UPY23203J Heat and Thermodynamics, unit 4) is a physics course and includes a lab item ("Carey Foster Bridge"), so it belongs to another subject; the IIT Delhi and NIT Surathkal entries list the whole course under unit 1. They set no extra depth here.
- Packet `out` path is stale (old 03_Books/ path); queue.json holds the right one.
- Web links could not be re-opened from this workspace (proxy refused); the three kept are the ones the draft run had opened, and the unverified Khan Academy link was dropped.

## me-thermo-u3 (Claude correction pass, 20 Nov 2026)
- Packet: new subtopic "Entropy generation and second-law analysis of control volumes" written as chapter 3.9 (closed-system and steady-flow entropy balance, lost work T₀S_gen, and the microscopic view S = k ln W the exam course lists); the third law moved to 3.10.
- The exam course (ME25301) unit 3 also lists the limitations of the first law and perpetual motion machines (now in 3.2, PMM1 against PMM2) and exergy analysis of closed and open systems, which belongs to "Available and unavailable energy" and "Exergy analysis and second law efficiency" and is named there by topic.
- Packet data: the SRM entry (UPY23203J Heat and Thermodynamics) is a physics course and lists thermodynamic potentials and the Joule-Kelvin coefficient under this unit; the IIT Delhi and NIT Surathkal entries list whole courses under one unit. They set no extra depth here.
- Several of the draft reviewer's "high" flags (ch 3.7 missing inequality, ch 3.9 missing exponents) were artefacts of its plain-text view stripping "<" and tags; the book itself was right there. The real errors were the long formulas printing raw <sub> tags, the 3.1 example's reversed device, the 3.5 gas-thermometer and 3.9 steam-table claims, and a C program in the 3.8 example.
- Web: MIT OCW (university-hosted) and an unopened Khan Academy link dropped.

## me-thermo-u2 (Claude correction pass, 20 Nov 2026)

- Packet: new subtopic "Unsteady flow processes: filling and emptying of vessels" written as chapter 2.7 (USUF mass and energy balances, filling an empty tank to γTᵢ, adiabatic discharge following the reversible adiabatic law); the draft's limitations chapter moved to 2.8.
- Exam course (ME25301) unit 2 topics covered: forms of energy and Q − W = ΔE (2.1), moving boundary work and free expansion (2.1), first law for closed systems and control volumes (2.1, 2.6), steady and unsteady flow (2.6, 2.7). Heat, work modes and reversible processes belong to other units and are named there by topic.
- Packet data: "Specific heats of gases" and "Perpetual motion machine of the first kind" are tagged advanced, though PMM-1 is in most first-law textbooks as a one-line corollary. The SRM entry (UPY23203J Heat and Thermodynamics) is a physics course, and the IIT Delhi and NIT Surathkal entries list whole courses under one unit.
- Draft errors fixed: the bank's isothermal-vs-adiabatic compression outline (a closed-system adiabatic needs less boundary work to the same pressure), the free-expansion question ("same whatever the gas" holds for U₂ = U₁, not T₂ = T₁), an unnamed refrigerant (now R-134a), q = Δh for every no-work device, PMM-1 lead, Unit/Chapter cross-references. MIT OCW link dropped.

## me-thermo-u6 (Claude correction pass, 20 Nov 2026)

- Exam course: ME25301 Engineering Thermodynamics has no cycles unit (pipeline/EXAM_ND2026.md), so this book serves the other syllabi; the packet's exam entry is ME25C11 Applied Thermodynamics unit 3 (Carnot, Otto, Diesel, Dual and Brayton cycles, air standard efficiency, MEP, comparison), all covered in chapters 6.1 to 6.4.
- Packet data: the NIT Trichy list for this unit also has psychrometric properties and the chart, which the universal syllabus puts in "Pure Substances and Gas Mixtures" (Psychrometry); the IIT Delhi and NIT Surathkal entries list whole courses under one unit.
- The DeepSeek draft had no chapter 1 and no unit sections; its chapter states were used only as material. Its flagged errors (Dual cut-off ratio, the comparison's "gas cools" reason and drafting leftover, pump-work factor, wet-exhaust check, open-heater pump, compressor-with-liquid sentence, absorption component count, two-temperature absorption COP) are all gone.
- Property values: steam from IAPWS (they match the common SI steam tables to the printed digits; interpolated superheat values may differ by about 1 kJ/kg), R-134a with the IIR reference (h = 200 kJ/kg for saturated liquid at 0 °C; tables with another reference shift every h by a constant).
## me-thermo-u4 (Claude correction pass, 20 Nov 2026)

- Packet: two new subtopics written as full chapters: 4.3 "Exact differentials, reciprocity and cyclic relations" (exactness test, δq inexact and ds exact with two traced paths, reciprocity and cyclic relations checked for air) and 4.7 "Expansivity, compressibility, Mayer relation and Joule-Thomson coefficient" (β, κT, κs, cp − cv = Tvβ²/κT with water at 25 °C, γ = κT/κs, μJT with a van der Waals nitrogen example and inversion temperature). The draft's 4.3 to 4.5 moved to 4.4 to 4.6; the draft's Maxwell chapter now carries the TdS equations and energy relations, and its throttling section moved to 4.7.
- Exam course (ME25301) coverage: exergy analysis of closed and open systems (4.2, closed-tank and turbine examples); reciprocity and cyclic relations, Helmholtz and Gibbs functions, Maxwell relations, Clapeyron and Clausius-Clapeyron, volume expansivity, isothermal and adiabatic compressibility, Mayer relation and Joule-Thomson coefficient all have chapters.
- Draft errors fixed: 4.1 example step (1000 × 0.6 written for 1000 × 0.4), dead state now includes rest, height and chemical equilibrium, the Gibbs chapter's claim that −ΔG bounds turbine shaft work, the "kJ/kg K" units trap for A and G, the garbled throttling sentence, van der Waals μJT units, dT/dp vs dp/dT for ice, and the 4.6 figure caption that showed a model value as data.
- Packet data: the SRM entry (UPY23203J Heat and Thermodynamics) is a physics course; it lists the Joule-Kelvin coefficient for van der Waals gases, which set the depth of 4.7. The `where` list also carries ME25C11 unit 2, which belongs mostly to the first- and second-law units.
- Web: MIT OCW (university-hosted) dropped; the three kept links are the ones the draft run had opened (the proxy refused new fetches here). Not independently verified: water β = 2.57 × 10⁻⁴ K⁻¹ and κT = 4.52 × 10⁻¹⁰ Pa⁻¹ at 25 °C (given as data in the example) and nitrogen's measured maximum inversion temperature "near 620 K".
## ec-circuits-u1 (Claude correction pass, 20 Nov 2026)

- Exam course (EE25302) topics for this unit covered: types of sources (ideal and practical, independent and dependent, V-I lines) in 1.2; series-parallel review including L and C in 1.5; star and delta transformation with an unbalanced bridge in 1.6. Mesh and nodal analysis with dependent sources and supermesh/supernode belong to the network-theorems unit; locus diagrams to the resonance unit.
- Packet data: the subject is listed under ECE (`books/ece/`, crumb "Electronics & Communication") although EE25302 is an EEE course; queue.json's out path was kept. "Network topology: graphs, tie-sets and cut-sets" is not in the EE25302 unit topics but is in the other syllabi, so it stays a full chapter. The NIT Calicut unit entry lists transient analysis, which belongs to the transient-analysis unit.
- Draft errors fixed: 1.4 worked example (series pairs denied, "each chord closes a mesh"), 1.5 first trap (its "wrong" formula was the right one), 1.6 power warning and balanced trap, 1.7 arrow sentence and simulator claim, 1.8 "smallest set" lead, missing connectedness condition and "bad data" claim; formula lines that would print raw sub/sup tags. MIT OCW, Khan Academy and ibiblio links dropped.



## ec-circuits-u4 (Claude correction pass, 20 Nov 2026)
- Packet: new exam subtopic "Locus diagrams of RL, RC and RLC circuits" (EE25302) written as a new chapter 4.5 (current circles for R or X varied, series RLC with frequency varied, parallel branches and the two resonant settings, two worked examples); the draft's mutual inductance, dot convention, transformer and magnetic circuit chapters moved to 4.6 to 4.9.
- Packet `out` path is stale (old 03_Books/ path); the book follows queue.json (books/ece/ec-circuits/) like ec-circuits-u3. The coordinator's note said books/eee/.
- Draft data error: the bank question with coils of 0.4 H and 0.9 H gave 1.5 H aiding and 0.9 H opposing, which no single M satisfies (aiding − opposing = 4M and the sum = 2(L₁ + L₂) = 2.6 H). Now 1.6 H and 1.0 H, so M = 0.15 H and k = 0.25.
- Draft errors fixed: the series-parallel resonance formula, R_D = r(1 + Q²) for the practical tank, the energy form of Q, f₁f₂ = f₀² and exact half-power points against f₀ ± BW/2, the effect-of-Q table, "magnetic pressure" for MMF, the k ≤ 1 proof. MIT OCW link dropped.

## ec-circuits-u5 (Claude correction pass, 20 Nov 2026)
- Packet: no new subtopics for this unit (still 9 chapters). The exam course (EE25302) unit "Solution of First and Second Order Networks" is covered in full: series and parallel RL, RC and RLC equations, initial and final conditions, forced and free response, time constants, steady and transient state, and Laplace transforms for circuits.
- Packet `out` path is stale (old 03_Books/ path); queue.json holds the right one (books/ece/ec-circuits/). The coordinator's note said books/eee/; the book follows queue.json like the other library books.
- The draft's MIT web sources were dropped (university-hosted); OpenStax and Khan Academy remain. No link could be opened from the sandbox, so no new links were added.

## ec-circuits-u6 (Claude correction pass, 20 Nov 2026)
- Packet: no new subtopics for this unit (still 8 chapters). The exam course (EE25302) two-port unit also lists resonance; this subject teaches resonance in its resonance and coupled-circuits book, so it was not repeated here. Network synthesis (Foster and Cauer) is in the packet but not in the EE25302 list; it was kept and corrected.
- The draft's MIT and NPTEL web sources were dropped (university-hosted); All About Circuits and Khan Academy remain. The sandbox proxy blocked every page, so no link was reopened and none was added.

## ec-circuits-u2 (Claude correction pass, 20 Nov 2026)
- The packet on main adds "Compensation theorem" as subtopic 7 (from the exam course); the draft had no chapter for it, so chapter 2.7 is new and AC applications moved to 2.8. Only a few syllabi list compensation; the chapter says so without naming any.
- The draft's state had review7.json for the AC chapter; it is now review8.json.
- Packet `out` path is stale (old 03_Books/ path); queue.json holds the right one (books/ece/ec-circuits/).
## me-thermo-u5 (Claude correction pass, 20 Nov 2026)
- The packet was built from ME25C11 Applied Thermodynamics; the exam course ME25301 unit 4 covers pure substances, property diagrams, the Gibbs phase rule, tables and charts, real gases, van der Waals, Z and the generalized chart, but not gas mixtures or psychrometry. Chapters 5.9 and 5.10 stay for the other syllabi.
- The Gibbs phase rule (new in the packet) is chapter 5.3; the draft's chapters 5.3–5.9 moved to 5.4–5.10.
- Draft errors fixed: v_g at 1 atm 1.673 m³/kg (not 1.694), the 0 °C / 0.5 kPa triple-point example, the steam calorimeter limits, and the psychrometry bank answer (30 °C DBT, 20 °C WBT gives w 0.0105, φ 40 %, dew point 14.8 °C).
- Packet `out` path is stale (old 03_Books/ path); queue.json holds the right one.

## me-ic-u4 (Claude correction pass, 21 Nov 2026)
- The exam course AU25301 holds this material in its unit 5 (cooling system types, coolant properties, crankcase ventilation, lubrication, supercharging and turbocharging) together with stratified charge, LHR, HCCI and RCCI engines, which the universal syllabus keeps in the emissions and advanced combustion unit.
- Crankcase ventilation (new in the packet) is chapter 4.5; the draft's chapters 4.5–4.8 moved to 4.6–4.9.
- "Thermosyphon, forced circulation and pressure cooling; coolants" is still tagged advanced (one university), but the exam course lists cooling system types and coolant properties, so the tag no longer fits; consider removing it.
- Draft errors fixed: thermosyphon densities (992.2 and 971.8 kg/m³, Δp 80 Pa), physically impossible blower outlet temperatures (340 K at ratio 1.6, 320 K at 1.5), turbo mechanical efficiency 0.65 (now 0.95), pressure-cap "3 °C per 10 kPa", roots blower description, SAE grade definition.
## me-ic-u5 (Claude correction pass, 21 Nov 2026)
- The exam course AU25301 has no engine-testing unit (its unit 5 is cooling, lubrication, crankcase ventilation, boosting and advanced engines, which sit in me-ic-u4 and u6), so no exam subtopic was added here; the book follows the packet and the older AU3303 testing unit.
- Draft errors fixed: heat-balance exhaust flows that implied air-fuel ratios of 44 to 66, a bank Morse test with negative friction power, a bank heat balance with a negative remainder, a 30 mm orifice giving 44 % volumetric efficiency, bmep key term with "n = 4", BP key term with N in rev/s, a timing figure where the retarded curve beat MBT, and the rope-brake dead-weight mix-up.
- Packet `out` path is stale (old 03_Books/ path); queue.json holds the right one.
## me-ic-u1 (Claude correction pass, 21 Nov 2026)
- The AU25301 unit 1 topics (classification, terminology, components and materials, SI and CI working and comparison, two- and four-stroke SI and CI engines, valve and port timing, fuel-air and actual cycles) all map onto the packet's eight subtopics; no subtopic was added. Two-stroke CI engines (blower and uniflow scavenging) and the SI/CI comparison table were added to the chapters that own them.
- The packet's `where` lists for some courses hold topics of other units: the SRM unit 1 list adds intake and exhaust system components (manifolds, air filter, mufflers, after-treatment), the NITT entry lists advanced combustion (LTC, HCCI, RCCI, GCI), and AU3303 unit 1 lists engine emissions. These belong to the fuel-supply and emissions units and were not taught here.
- Draft errors fixed: Lenoir's engine "lit by a flame" (it used an electric spark), history order (Clerk before Diesel), "fires twice per revolution", CI overlap "often larger", the 1-2-4-3 pairing claim, the Q7 diesel-in-petrol-engine reasoning (722 K is above diesel's self-ignition temperature; the real reason is ignition delay), Diesel-cycle plot below r = ρ, cp/cv label in the fuel-air figure, raw exponents and subscript tags printed as text, and a percentage-points example replaced by traced variable-cv and indicator-diagram examples.
- Packet `out` path is stale (old 03_Books/ path); queue.json holds the right one.

## me-ic-u6 (Claude correction pass, 21 Nov 2026)
- The packet on main adds "Stratified charge and low heat rejection (LHR) engines" as subtopic 8 (from AU25301, whose unit 5 lists stratified charge, LHR, HCCI and RCCI); the draft had no chapter for it, so chapter 6.8 is new and HCCI/RCCI and optical engines moved to 6.9 and 6.10. The draft's review8/review9 files are now review9/review10.
- Of the emissions chapters (6.1–6.5) and alternative fuels (6.6–6.7), AU25301 lists none; they stay for the other syllabi. AU25301's other unit-5 topics (cooling, coolants, crankcase ventilation, lubrication, supercharging) belong to me-ic-u4.
- Draft errors fixed: water-gas shift needs steam, Zeldovich vs extended Zeldovich, NO peak at φ 0.9 = AFR 16.3 (not 15), quench layer 0.1 mm (not 1 mm), spark retard lowers HC, the PM example that treated the filter sample as the engine's exhaust flow, the EGR formula (share of charge 14.7 %, not 17.3 %), the TWC window and its ±0.3 λ trap, g/km called "mass per unit work", the CO limit of 0.06 g/km, the missing BS-IV step, producer gas LHV and composition, DME shown as a liquid, methane-slip trap, the φ–T text and figure that contradicted each other, RCCI called production-ready, Bowditch, Nd:YAG 532 nm and LDA wording, a raw "dry run" object printed inside an example.
- Facts used without a web check (the sandbox could reach no web page): BS-VI car limits taken as the Euro 6 values; MIDC built on the NEDC trace (the drawn trace sums to 11.0 km); RDE with BS-VI stage 2 from April 2023; heavy-engine 0.46 g/kWh NOx and 0.01 g/kWh PM on the transient cycle; methane GWP100 about 28. The MIT OCW link was dropped; the four remaining links are the draft's.
- Packet `out` path is stale (old 03_Books/ path); queue.json holds the right one.

## me-ic-u3 (correction pass, 21 Nov 2026)

- The packet on main adds "Gasoline fuel properties and cycle-to-cycle variations" as subtopic 3 (from AU25301 unit 3, which lists basic fuel properties of gasoline and cycle-to-cycle variations); the draft had no chapter for it, so chapter 3.3 is new and the draft's chapters 3–8 moved to 3.4–3.9 (review files renumbered with them).
- AU25301 splits this unit into SI combustion (its unit 3) and CI combustion (its unit 4); both are covered here. "Influence of engine operating and design parameters on combustion" is covered by the flame-speed factors in 3.2 and the knock factors in 3.5; "fuel-air mixing" and "swirl ratio" in 3.6 and 3.8.
- "Diesel knock and its control" is tagged advanced in the packet, but AU25301 lists "knock in CI engines and methods of controlling diesel knock", so the chapter runs to about 1100 words rather than 650–900. The tag may be worth dropping.
- Draft errors fixed: motoring curve defined with "fuel but no ignition"; flame propagation ending at 42° aTDC while peak pressure was put at 10–15°; ρu of 10–15 kg/m³ "at the spark" (about 6 at the spark, 12–13 mid-burn); a turbulent flame speed table (10–30 m/s) that contradicted S_T ≈ S_L + u′ (now laminar, turbulent burning and flame-travel velocities are separate); φ = 0.85 called rich; knock said to occur only in petrol engines; injection retard said always to shorten the delay; glow plug grouped with intake heating; squish called a rotation; hemispherical chamber said to have the largest surface (it has the lowest S/V, now worked out: 2.06 against 2.33 cm⁻¹); formulas that printed raw <sub> tags.
- Facts used without a web check: BS-VI petrol density 720–775 kg/m³ and 10 ppm sulphur; regular petrol about 91 RON; COV_imep driveability limit about 10 %; IDI fuel economy 10–15 % worse than DI; first-mode knock frequency f ≈ 1.84 c/(πB). The MIT OCW link was dropped; the other links are the draft's.
- Packet `out` path is stale (old 03_Books/ path); queue.json holds the right one.

## me-ic-u2 (Claude correction pass, 21 Nov 2026)
- The packet on main adds "Gasoline direct injection (GDI)" (subtopic 6) and "Electronic ignition and laser ignition" (subtopic 10) from AU25301; both chapters are new, and the draft's chapters 6–9 moved to 2.7–2.9 and 2.11 (reviews moved with them). The draft's GDI section in the EFI chapter now lives in 2.6.
- AU25301 also lists air filters, the throttle and the simple carburettor; they are in 2.1 with a carburettor-sizing example. "Fuel injector" (the nozzle holder) is covered in the nozzle chapter.
- "Ignition timing and spark advance" is tagged advanced (one syllabus); AU25301 does not list it but the chapter was kept and corrected.
- The draft's MIT, NPTEL (university-hosted) and AFDC (off-topic) links were dropped; only SAE remains. The sandbox proxy blocks Wikipedia, so no link could be opened or added.
- The Hiroyasu–Arai penetration correlation and the GDI pressure range (50–200 bar, up to about 350 bar) are from memory of standard sources and could not be re-checked online.
- Packet `out` path is stale (old 03_Books/ path); queue.json holds the right one.

## au-elec-u4 (Claude correction pass, 21 Nov 2026)

- The exam course AU3502 does not teach this unit (its unit 4 is automotive electronics, sensors and actuators, which this subject's sensors-and-actuators unit covers); the packet's `where` lists it for the record only. No subtopics were added; the chapters follow the other syllabi (electronic engine control).
- BS IV and BS VI car limits (Euro 4 and Euro 6 values), the April 2017 and April 2020 dates, the 50 to 10 ppm sulphur step and the April 2023 second BS VI phase are from memory of standard sources and could not be re-checked online.
- The draft's NPTEL and MIT links were dropped; SAE, AFDC and DieselNet remain.
- Packet `out` path is stale (old 03_Books/ path); queue.json holds the right one.
## ec-vlsi-u1 (Claude correction pass, 21 Nov 2026)

- EC3552 unit 1 also lists "MOS logic families (NMOS and CMOS)" and "power consumption", which the universal syllabus places in the CMOS inverters unit (NMOS inverters; static and dynamic power). They are covered here briefly (switches, NMOS logic against CMOS in 1.1; dynamic, short-circuit and static power with the power-delay product in 1.6) and named by topic for the full treatment.
- "Static and dynamic conditions" is read as DC I-V behaviour (1.3) and device capacitances (1.5); SRM's temperature and geometry dependence are in 1.2, 1.4 and 1.7.
- The subject chip says "Usually Sem 4"; EC3552 is a semester 5 course (Regulation 2021). The packet's `usual_sem` may want a look.
- Packet `out` path is stale (old 03_Books/ path); queue.json holds the right one.
- The velocity-saturation chapter uses v = µE/(1 + E/Ec) with Ec = vsat/µ and the exact VDSsat that follows; textbooks differ (some define Ec = 2vsat/µ), and the chapter says so.
- The draft's NPTEL and MIT links were dropped; All About Circuits and three Wikipedia pages remain (opened by the draft run's link check; the sandbox could not reopen them).
## ee-pe-u6 (Claude correction pass, 21 Nov 2026)
- The exam course EE3591 has no applications unit, so no exam subtopic was added; the book follows the packet.
- SRM's unit lists liquid level control, light dimmers and electronic timers; the draft had no liquid level control, now a section of the process control chapter (on-off probes, level transmitter, VFD and pump affinity laws).
- Draft errors fixed: CC-CV charge time double-counted the taper charge (now 4.44 h CC + 1.85 h CV = 6.30 h), skin depths of steel at 50 Hz and 10 kHz (cold 3.2 / 0.23 mm, hot 78 / 5.5 mm), STATCOM current direction, UPFC shunt-converter role, anti-islanding time (about 2 s, not a few cycles), thyristor loss in the heater controller, crane quadrant, CC-CV and backup-time key terms, a bank outline that called the pump power law quadratic.
- Packet `out` path is stale (old 03_Books/ path); queue.json holds the right one.
## au-elec-u5 (Claude correction pass, 21 Nov 2026)
- The exam course AU3502 has no vehicle-motion-control unit (pipeline/EXAM_ND2026.md: u4 and u5 go beyond AU3502), so no exam subtopic was added; the book follows the packet.
- Manipal's `where` entry for this unit (Autotronics, unit 2 "Ignition systems") lists ignition, fuel injection, sensors and CAN topics that belong to au-elec-u2, u3, u4 and u6; only its last items (traction control, cruise control, automatic transmission, ABS) belong here. Its unit mapping looks wrong.
- Draft errors fixed: ACC "average deceleration" 0.42 m/s² that did not settle the gap (now 1.25 m/s² for 4 s), EPS assist of 8 N·m at parking (about a fifth of a real pinion load), ABS "hold" at λ = 0.10 on the band edge, ESP chapter number pointing to the ABS chapter, semi-active damper limit not given in the question, PI quiz answer that could not be computed (b missing).
- Packet `out` path is stale (old 03_Books/ path); queue.json holds the right one.
## me-design-u3 (Claude correction pass, 21 Nov 2026)
- The exam course ME3591 puts shafts, keys and couplings in one unit and connecting rods and crankshafts in its energy-storing and engine-components unit; the packet's new subtopic "Connecting rods and crankshafts" is written as chapter 6 here. Clutches and brakes are not in ME3591 (they belong to the transmission-design course); the chapter is kept for the universal syllabus.
- Draft errors fixed: ASME allowable 0.30S_yt / 0.18S_ut stated as applying "for a shaft with a keyway" (the keyway takes a further 25 % cut); whirl response and mm-trap direction (reviewer flags); clutch heat 11.8 kJ (5.9 kJ with the mean slip speed); outer-edge wear wording; the Rayleigh bank question gave deflections (0.25 mm and 0.10 mm) that no single shaft could have, now computed for a real shaft; hollow-shaft weight outline muddled equal-diameter and equal-torque cases; output and dry-run code boxes on mechanical examples.
- Packet `out` path is stale (old 03_Books/ path); queue.json holds the right one.

## me-design-u5 (Claude correction pass, 21 Nov 2026)
- New ch 5.8 Seals and gaskets from the exam course ME3591 ("Design of Seals and Gaskets"); packet order kept.
- Draft errors fixed: Raimondi and Boyd readings that contradict the L/D = 1 table (ε = 0.62 and (r/c)f = 1.9 at S = 0.031; ε = 0.45 at S = 0.15), a bank chart question with no load or length given, two friction ranges for the same full film, "cylindrical roller takes axial load if flanges are added", the static-load formula given for roller bearings, a projected-area trap that described the wrong view, inconsistent e and Y in the selection example, and old ISO 281 reliability factors.
- Packet: SRM's `where` topics include a lab line ("Experiments: screw jack Modeling Simulation and Analysis ...") that is not syllabus content; NITK's and Manipal's entries list their whole course (unit 1) rather than this unit. The packet `out` path is stale (03_Books/...); queue.json holds the right one.

## au-elec-u3 (Claude correction pass, 21 Nov 2026)
- The exam course AU3502 lists "Automotive Electronics: overview and demands ... Glossary for automotive microelectronics", "Fluid-mechanical actuators" and "Electrical machines ... Duty-type ratings" in this unit; the packet's three new subtopics carry them (new chapters 3.1, 3.10, 3.11). Its "Single-phase alternating-current machines" sits inside 3.11.
- NITT's list keeps LIDAR and the flex-fuel sensor in this unit although they are motion-control and fuel topics; they stay short in 3.8.
- Manipal's `where` entry is its ignition and engine-control unit (most topics belong to au-elec u2 and u4), not a sensors unit.
- The packet `out` path is stale (03_Books/...); queue.json holds the right one.

## me-design-u6 (Claude correction pass, 21 Nov 2026)
- Belts, chains and wire ropes are not in the exam course ME3591 (pipeline/EXAM_ND2026.md), so this book follows the other syllabi; no exam topics were added.
- SRM's `where` topics include lab lines ("Experiments: Mode thermal analysis of Composite material Frequency analysis", "Harmonic Analysis") that are not syllabus content; NITK's entry lists its whole course (unit 1) rather than this unit.
## au-elec-u2 (Claude correction pass, 21 Nov 2026)
- No new subtopics for this unit; the exam course AU3502 lists "Wiper and Washer systems" and "electric horns", now covered in 2.9 (washer system, horn construction and horn relay), and "Special purpose lamps", covered in 2.6.
- The packet tags 2.5 to 2.7 (lighting) "advanced" because only one syllabus lists them, but they are core exam topics of AU3502; the chapters run 1300 to 1450 words rather than the 650 to 900 advanced target.
- Manipal's `where` entry for this unit is its whole ignition and engine-control unit (fuel control, sensors, CAN, ABS), most of which belongs to au-elec u3 to u6; NITT's is its automobile-fundamentals unit (engine block, drivetrain), only partly ignition.
- The packet `out` path is stale (03_Books/...); queue.json holds the right one.

## me-design-u2 (Claude correction pass, 21 Nov 2026)
- No new subtopics for this unit. ME3591 lists "Design for finite and infinite life under variable loading": finite life (Sf from the S–N line), Miner's rule and a Soderberg sizing example are now in 2.3 and 2.4.
- Impact and shock loading (2.5) is tagged "advanced" and appears only in the R2025 course ME25C06, not in ME3591; it stays short.
- Many Indian syllabi and textbooks teach five or six theories of failure including maximum strain energy (Haigh); the packet's universal list did not name it, so it was added to 2.1.
## ec-vlsi-u5 (Claude correction pass, 21 Nov 2026)
- New subtopic 5.2 "Introduction to ASICs: full-custom, standard-cell and gate-array" written (the draft predates it); the draft's chapters moved to 5.3 to 5.8.
- EC3552's unit 5 also lists fault models, ATPG, DFT, scan and boundary scan, which the packet places in ec-vlsi-u6; 5.1 gives them at exam-introduction depth and points to that unit by topic. "Test coding" in the EC3552 list is read as turning patterns into a tester program (STIL); the syllabus does not define it.
- Programmable devices (ROM, PLA, FPGA) sit in EC3552 unit 4 but in this packet's 5.6; 5.6 now covers ROM, PAL and PLA logic implementation for that reason.
- The packet `out` path is stale (03_Books/...); queue.json holds the right one.

## me-design-u1 (Claude correction pass, 21 Nov 2026)
- The DeepSeek run stopped on chapter 2 (selection of materials) and left no book; the whole book was written by hand from the packet, using the draft chapters as material.
- ME3591 unit 1 also lists theories of failure, stress concentration, fluctuating stresses, endurance limit and finite/infinite life; the packet keeps them in "Failure Theories and Fatigue Design", so this book only points there by topic name (bank note says so).
- Crane hook and C-frame (ME3591) are worked in 1.9 Curved beams, with the trapezium and circle formulas for R_n; modes of failure and exposure to standards (IS 1570, IS 919, IS 2062, ISO 3, ISO 286) are in 1.4.
- Packet data: `where` for one university lists the whole course (all units) as unit 1; one university's `course_used` is Electrical Machine Design, and `course_names` mixes in Electrical Machine Design and Robot and Machine Elements Design (other subjects); the packet `out` path is stale (03_Books/...).

## ee-pe-u3 (Claude correction pass, 21 Nov 2026)
- EE3591 lists this material as its unit 1 "Switching Power Supplies", which also names MOSFET dynamic behaviour, driver and snubber circuits, and switching loss calculations with thermal design; the packet keeps those in "Power Semiconductor Devices", so this book points there by topic name and adds a junction-temperature check (3.2) and the switching-loss example (3.7). "Isolated topologies" is covered by flyback, forward and a new push-pull/half-bridge/full-bridge paragraph in 3.6.
- Packet data: one university's `where` lists its whole course (devices to UPS) as unit 1 with the title "Total Number of contact hours"; another's unit title is "Heat Sinks for Power Switching Devices" over a DC-DC topic list; one university's unit 4 mixes inverters and choppers; the packet `out` path is stale (03_Books/...).

## au-elec-u6 (Claude correction pass, 21 Nov 2026)
- AU3502 lists this material as its unit 5 "Vehicle Networking" (network topology, organization, OSI model, control mechanisms, embedded protocols, cross-system functions, requirements and classification of bus systems, coupling of networks, CAN, LIN, FlexRay, MOST); the new chapters 6.2 (topology, OSI, classification) and 6.5 (MOST, gateways) cover them, and 6.1 now covers cross-system functions, bus requirements and the board-level protocols (UART, SPI, I²C).
- Packet data: one university's `where` entry (unit title "Ignition systems") lists its whole course, from ignition and fuel injection through sensors, ABS and climate control, with only "In vehicle networks", "CAN standard" and "diagnostics" belonging to this unit; the packet `out` path is stale (03_Books/...).
- SAE defines bus classes A, B and C only; the book gives C+/D as a textbook extension for buses above 1 Mbit/s.

## ec-vlsi-u6 (Claude correction pass, 21 Nov 2026)
- The packet's nine subtopics already cover CEC362 and the testing half of EC3552 unit 5; no chapter was added. EC3552 topics not named in the packet (wafer-to-chip flow, test and verification issues of SoCs and embedded cores, test coding) are worked into 1 (flow, test versus verification) and 8 (SoC and core issues, test coding). Test benches and the ASIC flow stay in "ASIC Design and Testing".
- "Test coding" is not defined by the syllabus; it is read as turning patterns into a tester program (STIL, IEEE 1450), with don't-care fill and compression (8).
- The draft's March C− had the wrong element order (it missed 24 of 80 simulated cell faults); corrected to ⇕(w0); ⇑(r0,w1); ⇑(r1,w0); ⇓(r0,w1); ⇓(r1,w0); ⇕(r0).
- Packet data: the packet `out` path is stale (03_Books/...); queue.json holds the right one.

## ec-vlsi-u2 (Claude correction pass, 21 Nov 2026)
- No new subtopics for this unit. EC3552's unit 2 is "Combinational Logic Circuits": only "stick diagram" and "Layout diagrams" belong here (7; a NAND stick-to-layout example with a λ width estimate was added); its delay, Elmore, logic-style and power topics are in the packet's unit 3.
- EC3552's unit 5 lists "Introduction to wafer to chip fabrication process flow"; it is now a section of 2.3 (crystal growth to final test, with dies per wafer and good dies).
- One university's `where` list is the whole course placed under unit 1; another lists FinFET technologies here, which the packet keeps in unit 1; one list ends with electron-beam characterisation topics ("Analytical Beams", "Beam Specimen interactions") that are not CMOS fabrication and are not covered.
- The packet `out` path is stale (03_Books/...); queue.json holds the right one.

## au-elec-u1 (Claude correction pass, 21 Nov 2026)
- The packet now has 11 subtopics; the two new ones (power supply, wire sizing and circuit diagrams; electromagnetic compatibility and interference suppression) are chapters 1.2 and 1.3, and the draft's chapters 1.2–1.9 moved to 1.4–1.11.
- The subtopic "High-voltage circuits and power distribution" comes from one university's ignition list, where "High voltage circuit and distribution" means the ignition secondary and the distributor, not EV traction voltage. The chapter now covers ignition HV distribution (distributor, distributorless, coil-on-plug, suppression) alongside low-voltage power distribution; the EV traction part is kept short and marked advanced.
- AU3502's unit 1 also lists battery versions and substitutes, alternator circuitry and versions, regulator versions and starter development and design variations; each is now a section or paragraph in 1.5, 1.6, 1.7, 1.8 and 1.10.
- The packet `out` path is stale (03_Books/...); queue.json holds the right one.

## ec-vlsi-u3 (Claude correction pass, 21 Nov 2026)
- The packet now has 11 subtopics; the two new ones (interconnect parameters and electrical wire models; the Elmore delay model) are chapters 3.5 and 3.6, and the draft's chapters 3.5–3.9 moved to 3.7–3.11.
- EC3552's unit 2 "Combinational Logic Circuits" maps here except "stick diagram" and "Layout diagrams", which the packet keeps with fabrication and layout (unit 2 book). "Examples of combinational logic design" is covered by the compound-gate and multiplexer examples in 3.9 and 3.10; "Elmore's constant" by 3.6.
- EC3552's unit 4 lists "Interconnect Parameters: Capacitance, Resistance, and Inductance" and "Electrical Wire Models"; both are now 3.5. The rest of that unit (arithmetic, programmable devices, memory) belongs to other units.
- The packet's `where` list also carries the CEC362 VLSI testing course units, which do not belong to this unit and are not covered here.
- The packet `out` path is stale (03_Books/...); queue.json holds the right one.

## ee-pe-u4 (Claude correction pass, 21 Nov 2026)
- No new subtopics for this unit. EE3591 lists this material as its unit 2 "Inverters", which opens with "IGBT, static and dynamic behavior"; the packet keeps IGBTs in "Power BJT, MOSFET and IGBT", so this book points there by topic name. "Various harmonic elimination techniques" is an exam topic, though the packet tags "Harmonic elimination techniques" advanced; chapter 6 covers pulse-width, notching (selective elimination), transformer phase-shifting and stepped-wave methods.
- Packet data: one university's `where` entry (unit title "Total Number of contact hours") lists its whole course; another mixes inverters and choppers in one unit; the packet `out` path is stale (03_Books/...).
- Harmonic amplitudes in the SPWM chapter (bipolar m_f and m_f ± 2, unipolar 2m_f ± 1 at m_a = 0.8) and the selective-elimination and cascaded H-bridge switching angles were computed by script (FFT and Newton iteration), not copied from a table.

## ee-pe-u1 (Claude correction pass, 21 Nov 2026)
- No new subtopics for this unit (the packet on main differs from the draft only in other_units). EE3591 lists this material inside its unit 1 "Switching Power Supplies", which also names buck, boost, buck-boost, isolated and resonant converters; the book teaches those under DC-DC converters, not here. MOSFET dynamic behaviour (gate charge, Miller plateau), drivers and snubbers, and switching loss with heat-sink design are covered in the MOSFET, protection and thermal chapters.
- Packet data: another university's unit 1 list ends with DC-DC converter topics that belong with choppers; the textbook entries give no chapter or page numbers to check; the packet `out` path is stale (03_Books/...), queue.json holds the right one.
- Device values (critical fields, t_q ranges, gate limits, R_DS(on)) are typical figures marked "about"; bank questions on datasheet reading use illustrative values stated as such.
## ec-vlsi-u4 (Claude correction pass, 21 Nov 2026)
- The packet now has 10 subtopics; the three new ones (pipelining and sequential circuits; timing issues and clocking strategies; memory architecture and building blocks) are chapters 4.7, 4.8 and 4.10. The draft's memory chapter moved to 4.9, and 4.6 (latches and registers) was rewritten.
- EC3552 spreads this material over its unit 3 "Sequential Logic Circuits and Clocking Strategies" (static and dynamic latches and registers, timing issues, pipelines, clock strategies, memory architecture and building blocks) and unit 4 "Interconnect, Memory Architecture and Arithmetic Circuits" (adders, multipliers, memory cells). The exam topics from both are covered here: C²MOS and TSPC registers, Schmitt trigger, monostable and astable circuits, skew and jitter, self-timed and asynchronous design, and memory core and periphery.
- PLA, PAL and FPGA belong to the programmable-devices unit (u5) and are only named here.
- EC3552's unit 4 also lists interconnect parameters and wire models (covered in the u3 book) and "Logic implementation using programmable devices (ROM, PLA, FPGA)": ROM as logic is in 4.9, PLA and FPGA are in u5.
- Packet data: one `where` entry (ECPC23, unit 3) has an empty unit title; the packet `out` path is stale (03_Books/...); queue.json holds the right one.
- The MIT OCW source was dropped from the sources list (university-hosted).

## me-design-u7 (Claude correction pass, 21 Nov 2026)
- ME3591 (the exam course) has no gears unit, and the packet has no `where` entry for it, so this book follows the universal subtopics only; the bank note does not point to an exam unit.
- The whole book uses one convention (Lewis S_b = σ_b b m Y with Y = 0.484 − 2.87/z, C_v = 3/(3 + v) for spur and 5.6/(5.6 + √v) for helical, Buckingham F_d with C = 11 400 N/mm², wear S_w = b Q d_1 K with K = 0.16(BHN/100)², bevel (1 − b/R) and 0.75/cos γ_1 forms, worm η with α_n); the draft mixed conventions between chapters.
- Packet data: three `where` entries give the whole course (failure theories to gears) as unit 1 with an empty unit title, and one more has an empty title; the packet `out` path is stale (03_Books/...).

## ee-pe-u5 (Claude correction pass, 21 Nov 2026)
- The packet has the same six subtopics as the draft, so no chapter was added.
- Matrix converters are tagged for two courses whose `where` entries do not list them: EE3591 unit 5 ("Ac Phase Controllers") covers only TRIAC triggering, TRIAC phase controllers and SCR controller configurations, and the 21EIC402J entry is its converters unit, which is mostly rectifier topics from the controlled-rectifier unit plus the cycloconverter.
- Packet data: the EEPC19 `where` entry has an empty unit title; the ECE 4464 entry is the whole course listed as unit 1 with the title "Total Number of contact hours"; the packet `out` path is stale (03_Books/...); queue.json holds the right one.
- The two MIT OCW sources were dropped from the further-reading list (university-hosted).
## ee-pe-u2 (Claude correction pass, 21 Nov 2026)
- The packet now has 10 subtopics; the two new ones (voltage doubler and three-phase diode bridge rectifiers; inversion mode and the inverter angle limit) are chapters 2.3 and 2.8. The draft's chapters moved: 2.3 to 2.4, 2.4 to 2.5, 2.5 to 2.6, 2.6 to 2.7, 2.7 to 2.9, 2.8 to 2.10.
- EE3591 puts this material in its unit 4 "Controlled Rectifiers" (1, 2, 3 and 6-pulse converters, displacement factor, ripple and harmonic factor, power factor mitigation, performance parameters, source inductance, inverter angle limit, dual converter). That unit's list also starts with "SCR two transistor analogy based turn-ON, turn ON losses, thermal protection", which are device topics taught in the u1 book, not here. Power factor mitigation is covered with extinction angle, symmetrical angle, PWM and sequence control.
- Another university's list here includes cyclo-converters (AC-AC converters book) and one entry gives the whole course as unit 1 with "Total Number of contact hours" as its title.
- Packet data: the packet `out` path is stale (03_Books/...); queue.json holds the right one.
- The allaboutcircuits link and a duplicate power-factor-correction link were dropped from the sources list.

## me-design-u4 (Claude correction pass, 21 Nov 2026)
- The packet has 10 subtopics; the two new ones (riveted joints for structures and bonded joints; rubber springs) are chapters 4.4 and 4.9. The draft's chapters moved: 4.4 (power screws) to 4.5, 4.5 to 4.6, 4.6 to 4.7, 4.7 to 4.8, 4.8 (flywheels) to 4.10.
- ME3591 spreads this material over two units: threaded fasteners, welded joints, knuckle and cotter joints, riveted joints and bonded joints in one, and springs (helical, concentric, fatigue, leaf, rubber) and flywheels in the next. ME3591 does not list power screws; the chapter is kept for the other syllabi that do.
- ME3591's unit with flywheels also lists connecting rods and crankshafts; they are not in this packet and belong with the shafts book (u3) or a later engine-parts unit.
- The packet appears to be built from a newer regulation of the same course (ME25C06); one `where` entry's course_used names an unrelated course (an electrical machine design subject).
- One convention is used throughout: bolt groups by direct plus moment shear, tilting brackets by W = Pel/Σl² with the principal-stress combination, welds checked on the 0.707h throat with τ = √(σ<sub>b</sub>² + τ₁²), Wahl K on the alternating stress and K<sub>s</sub> on the mean stress (Shigley's K-on-both noted), nipped leaf springs with effective length 2L₁ − l, rimmed flywheels with 0.75σ<sub>t</sub> + 0.25σ<sub>b</sub>.
- Left out as unverifiable: a 94 MPa weld stress figure, a 15 to 18 MPa bearing-pressure table and fixed S<sub>se</sub> fractions of S<sub>ut</sub>. Kept but not checked against a source this session: the P<sub>i</sub> = 2840d preload rule, the 30 to 40 m/s cast-iron rim speed, the rubber G range and k ≈ 1 in E<sub>c</sub> = E(1 + 2kS²).
- MIT OCW, NPTEL and OpenStax links were dropped from the sources (university-hosted or not checked); Wikipedia could not be reached.

## ec-optical-u5 (Claude correction pass, 21 Nov 2026)

- Packet left unchanged (owner's rule for the communication subjects). Chapters 5.4 and 5.5 are tagged advanced but carry a whole exam unit on fiber measurements for one course (attenuation, time- and frequency-domain dispersion, cutoff, NA, diameter, reflectance and ORL, field tests), so they are written at about 1250 and 1450 words rather than the 650 to 900 the tag asks for.
- One course's unit lists "WDM and passive devices" with link design; that belongs with the WDM unit of this subject and is not covered here.
- Conventions used throughout: t<sub>chrom</sub> = |D|Lσ<sub>λ</sub> with the half-power spectral width, t<sub>mod</sub> = 440L<sup>q</sup>/B<sub>0</sub> ns, t<sub>rx</sub> = 350/B<sub>rx</sub> ns, 0.7T<sub>b</sub> (NRZ) and 0.35T<sub>b</sub> (RZ); dispersion limit from the rise-time budget (L ≈ 0.7/(B|D|σ<sub>λ</sub>) as the fiber-only bound).
- Kept but not checked against a source this session: the bend-reference cutoff details (2 m sample, 0.1 dB criterion), cable cutoff ≤ 1260 nm, the 5 % far-field level for NA, connector reflectance "−50 dB or lower" for a good connector.
- NPTEL dropped from the sources (university-hosted); the RP Photonics and FOA links were dropped because the draft's link check only reached a bot page.

## ec-optical-u1 (Claude correction pass, 21 Nov 2026)

- Packet left unchanged (owner's rule for the communication subjects); it has no `where` list for this unit, so every packet subtopic is covered in full and no chapter was added.
- Tags look off for exam use: "Numerical aperture and skew rays" is tagged advanced, but NA, Δ and the acceptance angle are core exam material in every course (only the skew-ray half is niche); "Photonic crystals and photonic band gap" is untagged although it is the most specialised chapter. The chapters follow the tags as given but carry the full NA and skew-ray calculations.
- Conventions used throughout: Δ exact = (n₁² − n₂²)/(2n₁²) with the approximation (n₁ − n₂)/n₁ shown beside it; slab V = (2πd/λ)NA with the full thickness d (cutoffs mπ, single-mode V < π), with a note that half-thickness books use mπ/2; fiber V uses the radius a; mode counts V²/2 (step) and V²/4 (parabolic); skew-ray acceptance n₀ sin θas cos γ = NA; λB = 2n̄a with the thickness-weighted mean index.
- Kept but not checked against a source this session: cabled cutoff ≤ 1260 nm for standard single-mode fiber, MFD about 9 µm at 1310 nm and 10 µm at 1550 nm, typical NA ranges per fiber type, the 220 nm × 500 nm silicon guide. The 98.4 % peak reflectance and the 1407–1726 nm stop band are computed (transfer matrix and the quarter-wave gap formula), not quoted.
- OpenStax dropped from the sources (consistent with the other correction passes); HyperPhysics was never in the rendered list. Question-bank Q11 (modal and material dispersion) belongs to the signal-degradation unit and was replaced by a cross-chapter single-mode design question.

## ec-optical-u2 (Claude correction pass, 21 Nov 2026)

- Packet left unchanged (owner's rule for the communication subjects); it has no `where` list for this unit, so every packet subtopic is covered in full and no chapter was added.
- The srm entry under `where` lists "Microwave Measurements" topics (VSWR, network analyzer), which belong to the microwave subject, not to fiber signal degradation; only its "Attenuation" item matches this unit.
- Conventions used throughout: bit-rate limit B ≤ 1/(2δT) for a full spread and B ≈ 0.2/σ for an RMS width; graded-index delay Ln₁Δ²/(8c) for the near-parabolic profile (with a note that some books give Ln₁Δ²/(2c)); RMS forms Ln₁Δ/(2√3c) and Ln₁Δ²/(20√3c); D > 0 when longer wavelengths arrive later; Rayleigh C = 0.8 dB·km⁻¹·µm⁴.
- Formula constants kept from standard texts but not opened this session: the germania UV-tail formula, the single-mode critical-radius formula (20λ/(n₁ − n₂)^3/2)(2.748 − 0.996λ/λc)^−3, and the empirical SBS/SRS thresholds 4.4 × 10⁻³ d²λ²αν and 5.9 × 10⁻² d²λα. The IR-tail formula 7.81 × 10¹¹ e^(−48.48/λ) was checked against lecture notes. Model curves (material zero 1270 nm, slope 0.0986; D(λ) = (S₀/4)(λ − λ₀⁴/λ³)) are illustrative.
- NPTEL and OpenStax dropped from the sources.
## ec-optical-u3 (Claude correction pass, 21 Nov 2026)

- Packet left unchanged (owner's rule for the communication subjects). Chapters 3.1, 3.3, 3.5 and 3.6 are tagged advanced but carry the queue's calculations (photon energy from bandgap, threshold gain and mode spacing, QW levels and bandgap formulas, radiance-based launching and Fresnel loss), so they run to about 1,050–1,450 words rather than the 650 to 900 the tag asks for.
- Conventions used throughout: Γg<sub>th</sub> = α<sub>i</sub> + (1/2L)ln[1/(R1R2)] with L in cm; Δν = c/(2n<sub>g</sub>L); P = η<sub>s</sub>(I − I<sub>th</sub>), η<sub>s</sub> = η<sub>d</sub>(hν/q); Lambertian launching P = π²r<sub>s</sub>²B<sub>0</sub>NA² (r<sub>s</sub> ≤ a) or π²a²B<sub>0</sub>NA² (r<sub>s</sub> > a); step-index joint losses with uniform launch (lateral (2/π)[arccos x − x√(1 − x²)], x = d/2a; gap [a/(a + s tan θ<sub>c</sub>)]²; tilt 1 − nθ/(πNA)); push-pull Vπ = λd/(2n³r<sub>33</sub>ΓL); LED electrical 3 dB bandwidth 1/(2πτ), optical √3 times larger.
- Kept but not checked against a source this session: Al<sub>x</sub>Ga<sub>1−x</sub>As E<sub>g</sub> = 1.424 + 1.266x + 0.266x² and InGaAsP E<sub>g</sub> = 1.35 − 0.72y + 0.12y² (standard textbook fits), the edge-emitter beam of about 120° × 30°, T<sub>c</sub> of 50–70 K for InGaAsP, LiNbO<sub>3</sub> n = 2.14 and r<sub>33</sub> = 30.8 pm/V, and the 90 ps/(nm·km) dispersion given in one model answer.
- The draft's web sources (RP Photonics, Wikipedia) were kept as they were; none is university-hosted.

## ec-comm-u2 (Claude correction pass, 21 Nov 2026)

- Packet left unchanged (owner's rule for the communication subjects); all eight subtopics covered in packet order. No packet problems found: the eight subtopics are the standard amplitude-modulation unit, and FM, noise and FM stereo correctly sit in the angle-modulation unit.
- Conventions used throughout: s(t) = A<sub>c</sub>[1 + m cos 2πf<sub>m</sub>t] cos 2πf<sub>c</sub>t; DSB-SC s(t) = A<sub>c</sub>m(t) cos 2πf<sub>c</sub>t with A<sub>c</sub> a multiplier gain (so the units close); coherent detector y = (A<sub>c</sub>/2)m(t) cos φ; Hilbert transform delays positive frequencies by 90° (cos → sin), USB = m cos − m̂ sin; image rejection α = √(1 + Q²ρ²), ρ = f<sub>si</sub>/f<sub>s</sub> − f<sub>s</sub>/f<sub>si</sub>; envelope-detector limit RC ≤ √(1 − m²)/(2πf<sub>m</sub>m) and m ≤ R<sub>ac</sub>/R<sub>dc</sub>; FDM B<sub>T</sub> = N·B<sub>ch</sub> + (N − 1)·B<sub>g</sub>, with the slot convention N(B<sub>ch</sub> + B<sub>g</sub>) also shown.
- Kept but not checked against a source this session: PAL-B video 5 MHz with a 0.75 MHz vestige in a 7 MHz channel; the CCITT basic group (carriers 64 to 108 kHz, LSB, 60 to 108 kHz) and supergroup (312 to 552 kHz); typical class C efficiency 70 % to 80 % and linear-stage 40 % to 60 %.
- Web sources kept from the draft (Wikipedia only); "Vestigial sideband" dropped because it redirects to the SSB page, "Envelope detector" added from the draft's checked list. None is university-hosted.
## ec-comm-u4 (Claude correction pass, 21 Nov 2026)

- The packet was not changed (owner's rule for these subjects). Two `where` lists cover more than this unit: one lists narrowband and wideband FM and spectral analysis (angle-modulation topics, the FM unit), and another lists matched-filter reception, error probability, ISI and the eye pattern (the baseband detection unit) and digital modulation (the passband unit). Only those lists' sampling, quantization, PCM, DPCM, ADPCM, DM and ADM topics are covered here.
- Line coding is listed by only two of the syllabi; it is kept as a full chapter because PCM and TDM need it.
- One convention throughout: f<sub>s</sub> ≥ 2f<sub>m</sub> with a guard band; flat-top hold τ sinc(fτ); SQNR = 4.77 + 6.02n − 20 log(V/σ) (6.02n + 1.76 for a full-scale sine); DM bit b[n] = 1 if x[n] ≥ x̃[n − 1]; Manchester 1 = low-to-high (IEEE 802.3); differential Manchester 0 = transition at the start.
- μ-law SQNR against level is from the fine-step formula (a quantizer simulation agrees within about 0.6 dB). Kept but not checked against a source this session: speech neighbour correlation 0.85 to 0.9 at 8 kHz.
- MIT OCW links dropped from the sources (university-hosted); Wikipedia could not be reached from this session, so only the two Wikibooks pages the writer run had opened are listed.
## ec-optical-u6 (Claude correction pass, 21 Nov 2026)

- Packet left unchanged (owner's rule for the communication subjects). Chapters 6.3, 6.4 and 6.8 are tagged advanced but carry the queue's calculations (EDFA gain, power conversion efficiency and OSNR; γ, L<sub>eff</sub>, SPM phase and soliton lengths; AAL5 cell counts), so they run to about 1,340–1,770 words rather than the 650 to 900 the tag asks for.
- The exam-course topic "Optical network transmission modes" has no subtopic of its own; it is covered as circuit against packet switching in 6.5.
- Conventions used throughout: Δλ = λ²Δf/c with c = 3 × 10⁸ m/s; coupler ports 1, 2 input side and 3, 4 output side, directivity 10 log₁₀(P<sub>in</sub>/P₂); PCE = (P<sub>s,out</sub> − P<sub>s,in</sub>)/P<sub>p</sub> ≤ λ<sub>p</sub>/λ<sub>s</sub>; OSNR ≈ 58 + P<sub>in</sub> − NF − 10 log₁₀ N in 0.1 nm; NLS in the β₂/γ form with N² = L<sub>D</sub>/L<sub>NL</sub>; bidirectional lightpaths counted once per pair with one wavelength on both fibers.
- Kept but not checked against a source this session: isolator isolation 30 to 60 dB and insertion loss 0.5 to 1 dB, SOA noise figure 6 to 9 dB, erbium level-2 lifetime about 10 ms, the 58 dB OSNR constant, and the qualitative switch-element table (switching times only; the draft's dB columns were dropped as unverified).
- Dropped the MIT OpenCourseWare link (university-hosted); RP Photonics and ITU-T kept.

## ec-optical-u4 (Claude correction pass, 21 Nov 2026)

- Packet left unchanged (owner's rule for the communication subjects). Chapters 4.1, 4.4 and 4.6 are tagged advanced but carry the queue's calculations, so they run longer than the 650 to 900 words the tag asks for.
- Only one syllabus lists photodetector noise and optical receivers for this unit, and none names BER; the others stop at PIN and APD detectors, and one teaches detectors in its sources unit. The packet keeps noise, receivers and BER here (two as advanced chapters), which fits the subject.
- Conventions used throughout: q = 1.602 × 10⁻¹⁹ C, h = 6.626 × 10⁻³⁴ J·s, c = 3 × 10⁸ m/s, k<sub>B</sub> = 1.38 × 10⁻²³ J/K (k is kept for the ionisation ratio); R = ηλ/1.24; surface reflectivity r, extinction ratio r<sub>ex</sub>; f<sub>tr</sub> ≈ 0.44/t<sub>tr</sub> (some textbooks use v<sub>sat</sub>/2w); F = kM + (1 − k)(2 − 1/M); APD sensitivity (Q/R)(qFBQ + σ<sub>T</sub>/M); BER = ½erfc(Q/√2), Q = 7.03 for 10⁻¹².
- Kept but not checked against a source this session: v<sub>sat</sub> of 6.5 × 10⁴ m/s for InGaAs holes, typical k values (Si 0.02–0.05, InP about 0.5, Ge near 1), F ≈ M<sup>x</sup> with x = 0.3 (Si) and 0.7 (InGaAs), and "APD receivers 5 to 10 dB better than PIN".

## ec-comm-u3 (Claude correction pass, 21 Nov 2026)

- Packet left unchanged (owner's rule for the communication subjects); no errors found in its subtopics or exam weights. All eight subtopics already had chapters, so none were added; each chapter now carries two worked examples carried to the answer.
- Conventions used throughout: β = Δf/f<sub>m</sub>; Carson B<sub>T</sub> = 2(Δf + f<sub>m</sub>); figure of merit = (S/N)<sub>o</sub> over the channel SNR with total received power in N<sub>0</sub>W (AM m²/(2 + m²), DSB-SC and SSB 1, FM 3β²/2 with tone modulation); FM threshold taken at a carrier-to-noise ratio of 10 dB in B<sub>T</sub>, with 13 dB mentioned as the other common figure; stereo separation from pilot phase error φ as 20 log₁₀[(1 + cos φ)/(1 − cos φ)] (the draft's 20 log cot φ was wrong).
- Kept but not checked against a source this session: the edition of Taub and Schilling (listed without one), and the click-noise expression for the FM threshold curve (not used; the threshold figure marks the fall below threshold as not to scale). The 50 µs de-emphasis is described as the value used outside the Americas, without naming countries.
- Dropped the MIT OpenCourseWare link (university-hosted); kept two Wikipedia pages, two All About Circuits pages and dspguide.com.
## ec-comm-u1 (Claude correction pass, 21 Nov 2026)

- The packet was not changed (owner's rule for these subjects). Several `where` lists for this unit belong mostly to other units: two of them list AM, FM and PCM topics (the modulation and digitisation units). Only their block-diagram, Fourier, random-process and noise topics are covered here.
- One convention throughout: R<sub>X</sub>(τ) = E[X(t + τ)X(t)]; two-sided PSD N₀/2; T₀ = 290 K; noise factor F linear and NF in dB; Friis in F and in T<sub>e</sub>, with T<sub>e</sub> referred to the stage input; complex envelope x̃ = x<sub>I</sub> + jx<sub>Q</sub> with x(t) = Re[x̃ e<sup>j2πf<sub>c</sub>t</sup>] and ỹ = ½ x̃ ∗ h̃.
- Bandwidth of a T-second pulse given in all three forms: null-to-null 2/T band-pass (1/T one-sided baseband) and full 3-dB width 0.886/T (0.443/T one-sided).
- MIT OCW links dropped from the sources (university-hosted). The web could not be reached from this session, so only pages the pipeline had already opened are listed (dspguide.com, the Communication Systems Wikibook and PySDR).
## ec-antenna-u4 (Claude correction pass, 21 Nov 2026)

- The packet was not changed. Its nine subtopics match the draft's nine chapters, and each is covered in full (there is no `where` list for this unit).
- Rat-race numbering used throughout: arcs 1–2 = λg/4, 2–3 = 3λg/4, 3–4 = λg/4, 4–1 = λg/4; port 1 is the sum port, port 3 the difference port, outputs 2 and 4. The draft's numbering made port 1 a difference port, and the reviewer's suggested numbering was also inconsistent with the stated arcs.
- Conventions: Sᵢⱼ = bᵢ/aⱼ with the other ports matched; coupler ports 1 input, 2 through, 3 coupled, 4 isolated, I = C + D; reflex modes N = n + ¾ (n = 0, 1, 2 …); Gunn transit-time mode n₀L > 10¹² cm⁻², LSA 2 × 10⁴ < n₀/f < 2 × 10⁵ s/cm³.
- Not checked against a source this session: the GaAs velocity–field curve in the Gunn figure is an empirical fit (threshold 3.2 kV/cm, peak near 2 × 10⁷ cm/s); typical ranges (magnetron 40 % to 70 %, IMPATT up to about 15 %, spiral-inductor Q about 10 to 20) are textbook-typical figures quoted without a citation. The draft's "±20 % bandwidth" for the Wilkinson was removed as unverified.
- Sources: three textbooks (Pozar 4th, Collin 2nd, Liao 3rd), Microwaves101 and five Wikipedia pages; no university-hosted pages.

## ec-antenna-u6 (Radar Systems) correction pass, 21 Nov 2026

- Packet left unchanged (owner's rule for the communication subjects); no `where` list, so every packet subtopic is covered in full; no chapter added.
- Conventions: R<sub>max</sub> uses S<sub>min</sub> = kT<sub>0</sub>BF·(S/N)<sub>min</sub> with a system loss L; Doppler positive for a closing target; FMCW f<sub>b</sub> = 2RΔf/(cT<sub>m</sub>) per sweep, with the triangular textbook form 4RΔf·f<sub>m</sub>/c shown beside it; matched-filter peak S/N 2E/N<sub>0</sub> (E/N<sub>0</sub> on the average-power basis); CA-CFAR formula stated for a square-law detector; monopulse horns A top-left, B bottom-left, C top-right, D bottom-right.
- Kept but not checked against a source this session: typical cross sections (insect 10⁻⁵ to ship 10⁴ m²), the IEEE band edges, the ~1.4/τ filter within 1 dB of matched, ~13 dB plain-chirp sidelobes, 60–70 dB TR-tube isolation. The sphere curve, CFAR multipliers and Albersheim estimate are computed, not quoted.
- Only one online source is left (radartutorial.eu); MIT OCW, NPTEL (university-hosted) and the Internet Archive home page were dropped, and the container could not open new pages to add others.

## ec-antenna-u3 (Antenna Arrays, Types and Propagation) correction pass, 21 Nov 2026

- Packet left unchanged (owner's rule for the communication subjects); no `where` list, so every packet subtopic is covered in full; no chapter added.
- Conventions: θ measured from the array axis throughout, ψ = βd cosθ + α with α the lead of the next element; scan angles from broadside are converted (θₛ = 90° − θ₀); Dolph-Chebyshev sidelobe level written as a positive dB number in R = 10^(SLL/20); dish HPBW ≈ 70λ/D (58λ/D stated for uniform illumination); radio horizon 4.12√h km (4/3 earth).
- Kept but not checked against a source this session: the optimum-horn beamwidth constants 56λ/B and 67λ/A (Kraus), typical Yagi/LPDA gains and dimension ranges, patch bandwidth ranges, and the 0.85 × MUF optimum working frequency rule. Every worked number (array patterns, Chebyshev currents, beamwidths and directivities, LPDA, horn, dish, patch, measurement and ionosphere values) was computed in Python.
- Sources: four textbooks (Balanis 4th, Kraus and Marhefka 3rd, Pozar 4th, Saunders and Aragón-Zavala 2nd), antenna-theory.com and five Wikipedia pages; no university-hosted pages.

## ec-comm-u5 (Claude correction pass, 21 Nov 2026)

- Packet left unchanged (owner's rule for the communication subjects); it has no `where` list for this unit, so every packet subtopic is covered in full and no chapter was added.
- "Correlative coding and M-ary PAM" carries the M-PAM symbol error derivation; "Optimum detection and probability of error" keeps binary, the union bound and decision regions and points to it, so the two chapters do not repeat each other.
- Draft error beyond the reviewer notes: it said the nearest-point rule is ML only for equal energies. Minimum distance is ML in AWGN for any energies; it is the bare largest-correlation rule that needs equal energies. Fixed in the text, a trap and a worked example (r = (1.4, 0.3) against points of energies 1, 2, 2).
- Conventions used throughout: overall pulse p(t), channel samples h<sub>m</sub>, equalizer taps c<sub>k</sub>, combined response v<sub>m</sub>; polar duobinary with levels −2, 0, +2 and the |c<sub>k</sub>| < 1 → 1 rule (unipolar mod-2 form mentioned once); M-PAM levels ±d … ±(M − 1)d, P<sub>e</sub> = 2(1 − 1/M)Q(√(6E<sub>s</sub>/((M² − 1)N₀))); duobinary P<sub>e</sub> = 1.5 Q((π/4)√(2E<sub>b</sub>/N₀)) derived for an equal transmit/receive split of the 1 + D response with symbol-by-symbol detection (2.1 dB).
- Kept but not checked against a source this session: "about 2 dB" soft-decision gain (Beyond the syllabus only), DVB-S2 roll-off menu, PAM4 in 400G Ethernet.
- MIT OpenCourseWare dropped from the sources (university-hosted).

## ec-comm-u6 (Claude correction pass, 21 Nov 2026)

- Packet left unchanged (owner's rule for the communication subjects); every packet subtopic is covered in full and no chapter was added. Spectral density comparison, m-sequences, FH processing gain, coherence bandwidth and time, Rayleigh fading and diversity were added inside the existing chapters.
- Packet note: one of the unit's `where` entries lists the topics of a whole first communication-systems course (unit 1 of that course) rather than passband modulation topics, so it gives no useful coverage signal for this unit.
- Conventions: P<sub>b</sub> against E<sub>b</sub>/N<sub>0</sub> throughout, with E<sub>s</sub> = E<sub>b</sub>log<sub>2</sub>M for M-ary schemes; Gray coding with P<sub>b</sub> ≈ P<sub>s</sub>/log<sub>2</sub>M; DPSK P<sub>b</sub> = ½e<sup>−E<sub>b</sub>/N<sub>0</sub></sup>, non-coherent BFSK ½e<sup>−E<sub>b</sub>/2N<sub>0</sub></sup>; MSK tone spacing 1/(2T<sub>b</sub>); DSSS processing gain T<sub>b</sub>/T<sub>c</sub> and jamming margin G<sub>p</sub> − (E<sub>b</sub>/N<sub>0</sub>)<sub>req</sub> − L; OFDM Δf = 1/T<sub>u</sub> with the guard interval added to the symbol time.
- Kept but not checked against a source this session: the rules of thumb B<sub>c</sub> ≈ 1/(5σ<sub>τ</sub>) and T<sub>c</sub> ≈ 0.423/f<sub>d</sub>; the 99 % bandwidths (about 20.6R<sub>b</sub>, 10.3R<sub>b</sub>, 1.18R<sub>b</sub>) were found by numerical integration, not quoted. The web links were kept from the draft's checked list because the container could not open pages.
- MIT OpenCourseWare dropped from the sources (university-hosted); pysdr.org and gnuradio.org kept.
## ec-antenna-u2 (Antenna Fundamentals and Radiation) correction pass, 21 Nov 2026

- Packet unchanged. Its eight subtopics fit the unit; "Receiving antenna, reciprocity and effective area" and "Radiation resistance, efficiency, effective aperture and polarization" share effective aperture, so 2.3 defines A<sub>e</sub> and 2.7 derives Dλ²/4π on the Hertzian dipole and adds effective length, without repeating each other.
- Conventions used throughout: η = 120π Ω for the medium and η<sub>rad</sub> for radiation efficiency (the draft's unit sections used e<sub>cd</sub>); R<sub>r</sub> = 80π²(l/λ)² only for uniform current, 20π²(l/λ)² for a centre-fed short dipole with triangular current, both referred to the feed; l<sub>eff</sub> = l, l/2 and λ/π for those two and the half-wave dipole; D in 2D²/λ is the largest physical dimension.
- Far-field rule for small antennas taken as max(2D²/λ, 1.6λ), justified in the text by βr = 10 (induction term a tenth of the radiation term); the book says it is a working rule, since texts differ.
- Kept but not checked against a source this session: 0.47λ to 0.48λ resonant dipole length, μ<sub>eff</sub> "tens to a few hundred" for rods, 0.5 to 0.7 dish aperture efficiency, the Wheeler cap method in one model answer.
- NPTEL dropped from the sources (institute-hosted); the other three web sources are the draft's checked links (no web access this session, so no new links were added).
## ec-antenna-u5 (RF Circuits and Transceivers) correction pass, 21 Nov 2026

- Packet left unchanged (owner's rule for the communication subjects); no `where` list, so every packet subtopic is covered in full; no chapter added.
- Conventions: spiral Q as ωL/R<sub>s</sub> with the self-resonance correction Q<sub>eff</sub> = Q(1 − f²/f<sub>SR</sub>²); Friis written in linear factors with sensitivity −174 + NF + 10 log B + SNR<sub>min</sub>; cascaded IIP3 summed in milliwatts with each stage referred to the input; SFDR = (2/3)(IIP3 − noise floor); EIRP = P<sub>PA</sub> − L<sub>feed</sub> + G<sub>ant</sub> (no loss term from the antenna port); ACLR as wanted over adjacent power, larger is better; Leeson stated with the 2FkT/P<sub>s</sub> prefactor, the FkT/(2P<sub>s</sub>) form of some books noted beside it.
- Draft error beyond the reviewer notes: a bank answer said a filter after the LNA costs only 0.05 dB; with the stated chain the noise figure rises from 2.46 to 2.75 dB (+0.29 dB).
- Kept but not checked against a source this session: typical ranges (on-chip spiral Q 5 to 20, handset duplexer loss 1 to 3 dB, uncalibrated image rejection 30 to 40 dB). Every worked number (Q and self-resonance, varactor tuning, Friis and sensitivity, two-tone IIP3, cascaded IIP3 and SFDR, image rejection, EIRP and duplexer desensitisation, LNA matching, Gilbert-cell gain, spurs, PA efficiency and load-line match, Leeson and PLL divider) was computed in Python.
- Sources kept as in the draft: Razavi, Pozar and Lee textbooks, microwaves101, rfwireless-world, allaboutcircuits and mtt.org; no university-hosted pages.
## ae-avionics-u3 (Aircraft Electrical Systems and Instruments) correction pass, 21 Nov 2026

- Packet unchanged; all 13 subtopics (8 universal plus the 5 added for AE25301) were already in the draft, so no chapter was added. AE25301 topics folded in: lithium-ion batteries and the 2013 B787 battery events (3.3), the APU as the third source (3.4), over- and under-voltage protection with the MIL-STD-704 normal bands (3.1), limiting resistors (3.10), single- and twin-engine bus systems (3.11), engine starting and primary/secondary indicators (3.13).
- Packet data to note: chapters 3.2 to 3.4 and 3.6 are tagged advanced (one syllabus), but batteries, inverters and the APU are in the AE25301 exam course, so they were written at full depth; the "advanced" tag on 3.3 and 3.2 now undersells them. Air data (3.7) and avionics packaging/EMI (3.6) are not in AE25301 unit 1.
- Convention: aircraft AC voltages are line-to-neutral (115 V, 235 V), so three-phase power is 3 × V<sub>ph</sub> × I, or √3 × 200 V × I; the draft's B787 example had used 115 V as a line voltage.
- Kept but not checked against a source this session (no web lookups): MIL-STD-704 bands 22 to 29 V and 108 to 118 V, A320 TR 200 A and emergency generator about 5 kVA, B787 APU starter-generators 225 kVA, AWG 6 and 4 resistances (1.30 and 0.815 mΩ/m), ARINC 404 ATR and ARINC 600 MCU sizes.
- Sources: MIT, NPTEL and OpenStax links dropped; Moir and Seabridge, and Wyatt and Tooley, added to the textbooks.

## ce-rcc-u1 (Design Philosophies and Material Behaviour) correction pass, 21 Nov 2026

- Packet unchanged; the 7 subtopics were all in the draft, so no chapter was added. CE3501 unit topics folded in: design of a singly reinforced beam by the working stress method (worked example and a 15-mark model answer), IS 456 Annex B permissible stresses, the advantages of the limit state method over the other two (comparison table and a WSM-against-LSM worked example). LSM analysis and design of singly reinforced beams is covered through the stress block chapter and two bank answers; doubly reinforced beams are left to limit state design of beams.
- Packet data to note: the stress block parameters chapter is tagged advanced (one syllabus), but CE3501 uses it for every LSM beam, so it is written at full depth (about 1700 words, with the 0.36/0.42 derivation).
- Facts corrected from the draft: IS 456 creep coefficients are 2.2, 1.6 and 1.1 for loading at 7 days, 28 days and one year (draft: 2.2 at 28 days, 1.6 at one year); HYSD steel reaches 0.87fy only at 0.87fy/Es + 0.002 (SP 16 Table A), not on a yield plateau; the stress block is not a uniform 0.36fck (it is the parabola-rectangle with peak 0.446fck; 0.36 and 0.42 are its area and centroid).
- Kept from memory of the code, not looked up this session: IS 456 Tables 21/22 permissible stresses, Table 8 assumed standard deviations, Table 18 load factors, Tables 5/16 minimum grade and nominal cover, 23.2 deflection limits, 35.3.2 crack widths, IS 1786 elongations 14.5 % and 12 %, and the 1978 revision as the edition that adopted the limit state method.
- Sources: MIT OpenCourseWare and NPTEL links dropped; IS 456:2000 and SP 16 added to the textbooks.

## ae-avionics-u1 (Flight Control Systems) correction pass, 21 Nov 2026

- Packet unchanged; the 8 subtopics were all in the draft, so no chapter was added. The exam course AE25301 lists none of this unit's topics (it was built from AS3302 Flight Systems); the AS3302 and other syllabus topics are covered: components of the conventional system, flexible push-pull cables, power-actuated systems (EHA), DFBW operation and advantages, auto-throttle operation and advantages (list added).
- Packet data to note (first unit of the subject): AS3302 lists "Communication and Navigation systems" and "Instrument landing systems" under flight controls; here they belong to radio navigation and landing aids. One syllabus lists FMS, LRU and IMA under flight controls; they sit in guidance (FMS) and avionics architecture (IMA, LRU). The auto-made unit map labels chapter 1.1 "Need for control systems;" with the semicolon (render.py cuts on ":" only).
- Facts corrected from the draft: servo tab is driven by the pilot while the surface floats (draft: linked to fixed structure, which is a geared tab); the anti-servo stabilator example is the Piper PA-28, not the Cessna 172 (conventional elevator); a gas-turbine FCU uses an acceleration schedule that caps fuel against surge (draft: "acceleration enrichment", a piston-engine term); C* is rate-like at low speed and g-like at high speed (draft: "limits load factor"); triplex voting is lost at about 3p² = 3 × 10⁻⁸, not only all-fail p³; RSS on fighters is used for agility; autoland is used for Category II/III approaches (draft: autoland "classified" by category).
- Examples rebuilt: 1.1 gearing, hinge moment and rod force now consistent (MA 3.44, not an unrelated 4); 1.2 rod checked for Euler buckling with guide spacing; 1.3 boost ratio uses linkage gearing and sizes the actuator; 1.5 majority-loss probabilities; 1.6 heading-select outer loop added; 1.7 root bending added; 1.8 fuel-cost example replaced by FADEC corrected fan speed against inlet temperature.
- Kept but not checked against a source this session: A320 mechanical backup to rudder and pitch trim, Kawasaki P-1 fly-by-light, KAP-type single-axis autopilot on many C172R using the turn coordinator.
- Sources: SKYbrary autopilot and FADEC links dropped (address not confirmed); SKYbrary flight controls and autothrottle/autothrust added; Pallett and Coyle, Automatic Flight Control, added to the textbooks.

## ae-avionics-u2 (Hydraulic, Pneumatic and Environmental Systems) correction pass, 21 Nov 2026

- Packet unchanged; all 11 subtopics (including the two added for AE25301) were in the draft, so no chapter was added. AE25301 unit topics folded in: electric starting circuit and exciter energy, landing gear control units and proximity sensors, trailing-edge flap drive with asymmetry and wing-tip brakes, light-aircraft and transport stall warning with the 5 kt / 5 % margin, baggage (cargo class C and E) fire protection, windscreen heat control and rain removal. AS3302 topics added: high-pressure pneumatic power system and emergency bottles, shock absorber classes, retraction mechanism, brake system, rocket separation mechanisms (short note with landing gear).
- Packet data to note: engine fuel/lubricating and starting/ignition are tagged advanced (one syllabus), but AE25301 examines starting and ignition, so that chapter is written at full depth (about 1600 words).
- Facts corrected from the draft: 8000 ft is 75.3 kPa (draft 75.6, so Δp 51.5 kPa and 61.8 kN); Fenwal is the single-wire resistance loop and the gas-pressure loop is the Lindberg/Systron-Donner type (draft had Fenwal as pneumatic); stall speed rises as √W (draft example and quiz used 1/√m); starter cut-out on one common narrow-body is about 50 % N2 (draft 25–40 %); passenger masks are continuous flow, airliners mostly use chemical generators; boots are now cycled from the first sign of ice (draft and reviewer used the old 6–13 mm rule); simple-cycle ACM has a fan, not "no compressor and nothing else"; outflow-valve-jammed quiz rewritten (jammed closed raises Δp to the safety valve).
- Kept but not checked against a source this session: A320 auto-start values (16 % ignition, 22 % fuel, 50 % cut-out), exciter spark energies up to about 20 J, chemical generator duration 12–22 min, hydraulic accumulator precharge 1000 psi.
- Sources: MIT OpenCourseWare link dropped; Collinson replaced by Tooley and Wyatt, Aircraft Electrical and Electronic Systems.

## ce-rcc-u3 (Shear, Torsion and Bond) correction pass, 21 Nov 2026

- Packet unchanged; all 7 subtopics were in the draft, so no chapter was added. CE3501 unit topics covered: bond and anchorage behaviour, code design requirements (detailing chapter), shear and torsion behaviour, and a full design for combined bending, shear and torsion (M_e1, M_e2 and the IS 456 torsion stirrup formula, which the draft lacked; it designed torsion stirrups for V_e with the plain shear formula).
- Packet data to note: "Combined bending, shear and torsion" and "Lap splices and curtailment" are tagged advanced (one syllabus each), but CE3501 examines combined design as a long question, so both chapters run to about 1650–1700 words (above the pipeline's soft 1000-word target for advanced chapters, within the checker's 1900).
- Facts corrected from the draft: deformed-bar bond stress (draft used the plain-bar 1.4 N/mm² for M25 in the laps chapter, giving L_d = 1030 mm for a 16 mm bar instead of 645 mm); lap of bars of two diameters is based on the smaller bar (IS 456 26.2.5.1; the draft's reviewer had reversed it); curtailed bars extend by the greater of d and 12φ, not L_d; minimum clear spacing is the greater of φ and aggregate + 5 mm (no 25 mm floor in IS 456), vertical gap between layers is the greatest of 15 mm, 2/3 aggregate and bar size; compatibility torsion is neglected only if torsional stiffness is neglected in analysis (no ACI-style threshold); L_0 is measured from the support centre and 1.3 M_1/V applies with a confining reaction; τ_c at p_t = 0.89 % for M25 is 0.61 N/mm² (draft 0.62, with no p_t given).
- Kept but not checked against a source this session: τ_c and τ_c,max table values, τ_bd values and Table 16 covers are from IS 456:2000 as remembered (cross-checked against each other); a/d failure ranges are textbook values; the Wikipedia links in "Further reading online" could not be opened from this container (blocked) and were added by title.
- Sources: NPTEL, MIT OpenCourseWare and ScienceDirect dropped; IS 456, SP 16 and SP 34 added as references.

## ae-avionics-u4 (correction pass, 21 Nov 2026)

- Packet unchanged; all 11 subtopics (including the two added for AE25301, transducers and avionics electronics) were in the draft, so no chapter was added. queue.json still says 9 subtopics for this unit; the packet has 11.
- AE25301 unit topics covered: evolution of civil and military aircraft electronics (4.1), diodes and transistors, op-amps and signal conditioning, ADC and DAC, microprocessors and microcontrollers (4.11), transducers for solenoids, pressure, temperature, strain, rotary position and acceleration (4.10). Other syllabi's items covered too: organisation framework and payload types (4.1), EADI, EHSI, EICAS and electronic systems monitor displays (4.4); ADS-B is left to the navigation unit.
- Facts corrected from the draft: a 1553B receive message has one status word, as a transmit message does (the draft and its reviewer both gave it an extra one); ARINC 429 needs one pair per transmitter, not per parameter; EICAS advisories are amber (indented), not cyan; HUD collimation removes refocusing between symbols and scene, not between panel and HUD; HUD angle relabelled; ADC formulas had lost their exponents (Q = Vref ÷ 2N); scan worst-case wait is scan time minus one dwell (2.0 s, not 2.4 s).
- Kept but not looked up this session (well known, from memory): DO-178B objective counts 66/65/57/28, AFDX end-system jitter 500 µs, 1553B response time 4 to 12 µs, 10 s speed trend, ARINC 429 BNR SSM codes. Type K sensitivity 41 µV/°C is stated as a classroom approximation.
- Sources: MIT OpenCourseWare link dropped (university-hosted); FAA, RTCA, NASA NTRS and EASA kept; Eismin's Aircraft Electricity and Electronics added for the electronics chapters.

## ce-rcc-u6 (correction pass, 21 Nov 2026)

- Packet unchanged; all 9 subtopics were in the draft, so no chapter was added. The unit is outside the CE3501 exam, so no exam topics were added. The packet's `where` list holds only one prestressed course; the advanced chapter (stressing systems in detail) is marked as taught in only a few syllabi.
- Facts corrected from the draft: a straight cable over two spans is not concordant (secondary reaction 3Pe/L, pressure line e/2 above the middle support); linear transformation keeps the pressure line, not the reactions; anchorage slip with friction uses the setting length l<sub>s</sub> = √(E<sub>s</sub>A<sub>p</sub>δ/p), loss 2pl_s at the anchor; spalling comes from the restrained face behind the plate, not from the spreading of the force; flanged ultimate sections treated as in RC T-beams; "effective prestress at ultimate" in partial prestressing replaced by strain compatibility; kN/N slips in the loss formulas fixed.
- Kept but not looked up this session (given as question data or left out): IS 1343:1980 relaxation table, friction coefficients μ and k, Table 11 rows, transmission lengths. M30 as the post-tensioned minimum is from the 1980 edition; M40 pre-tensioned is current.
- Sources: NPTEL and Britannica entries dropped; Krishna Raju, Lin & Burns, Dayaratnam and Rajagopalan kept as textbooks.

## ce-rcc-u4 (Design of Slabs and Staircases) correction pass, 21 Nov 2026

- Packet unchanged; all 6 subtopics were in the draft, so no chapter was added. CE3501 unit topics covered: cantilever, one-way, two-way and continuous slabs (Table 26 and 27 panels, Table 12 and 13 coefficients), types of staircases, design of a dog-legged staircase, and an introduction to flat slabs (direct design method and punching shear).
- Packet data to note: "Staircases" is tagged advanced, but CE3501 examines a full dog-legged design as a long question, so that chapter runs to about 1380 words (above the 650–900 target for advanced chapters, within the checker's 1900). "Yield line theory" is not in CE3501; it is kept short and says only a few universities teach it.
- Facts corrected from the draft: two-way M_y was computed with l_y² (IS 456 Annex D uses α_y w l_x² both ways), which overstated the long-span moments by about 56 %; the one-way example took the clear span as the effective span (cl. 22.2 gives the smaller of clear span + d and centre to centre); the 150 mm cantilever that the draft passed fails the span/d check (basic 7 × Fig. 4 factor); the stair flight span was assumed (3.3 m) instead of going + half landing or 1 m at each end (cl. 33.1), and the 150 mm waist it used fails deflection on the correct span; the flat slab example had no punching check (the draft's 180 mm plate fails it) and now has drops with two punching perimeters; the yield-line chapter now treats the method as an upper bound with a pattern search on a rectangle (minimum at b = 2.38 m against the closed form).
- Kept but not checked against a source this session: Fig. 4 modification factors come from the standard fitted equation (marked "about" in the text); Table 19, Table 26 and Table 27 values and the 2R + T comfort range of 550–700 mm are from IS 456 and textbooks as remembered and cross-checked against each other.
- Sources: IS 456:2000, SP 16:1980 and Park and Gamble's Reinforced Concrete Slabs added; the four Wikipedia links kept.

## ae-avionics-u6 (Claude writer, 21 Nov 2026)
- Unit rewritten as "Guidance, Flight Management and Spacecraft Systems": missile guidance laws (PN, pursuit/LOS/CLOS), missile airframe, fin servos and bank-to-turn left out on purpose; GNC taught at overview level with civil examples; approach and landing guidance added. 5 chapters, 9,702 words, 6 figures.
- Writer could not fully verify: CAT IIIA RVR (book says 175 m to 200 m by authority), autoland LAND-mode arm height (given as a range), Li-ion LEO depth of discharge 20-30 % and path efficiencies 0.6 / 0.8 (textbook values).
- Syllabus data: unit 6 mixes three courses (a Flight Systems course, an EE Control and Guidance course, a Flight Control Systems unit); that last list's FBW/FBL, LRU and IMA belong to units 1 and 4; "Gyroscope and its types" belongs with unit 5; one course_names entry "Underwater Navigation Systems" looks unrelated to this subject; the spacecraft subtopic's "attitude stabilisation" match is listed for one university only.

## ae-avionics-u5 (Radio, Inertial and Satellite Navigation) correction pass, 21 Nov 2026

- Packet unchanged; all 10 subtopics were in the draft, so no chapter was added. AE25301 examines only terrain awareness and ground proximity warning from this unit (TAWS chapter: modes, FLTA, premature descent alert, Class A/B); the rest of the unit goes beyond AE25301.
- Packet data to note: the `where` list for this unit includes AS3302 flight-control topics that belong with the flight-control unit, and the SRM instrument topics overlap the gyro instruments taught in units 3 and 4.
- Facts corrected from the draft: ILS glide path sense was reversed (90 Hz predominates above, 150 Hz below) and its full scale given as ±0.35° (it is about ±0.7°, DDM 0.175); CAT IIIA/IIIB minima; Galileo and BeiDou called regional; true anomaly said to be broadcast (it is the mean anomaly); the INS one-hour gyro-bias example used the open-loop t³ formula (3.70 km) where the Schuler loop gives 1.35 km; the radar example used 1030 MHz, the SSR interrogation frequency; GPWS Mode 2/3/4 descriptions and two quiz answers; an unrealistic gyro rotor inertia.
- Kept but not checked against a source this session: the GPS error budget in one model answer is illustrative (stated as such); the nutation example assumes a transverse inertia of half the spin inertia; ICAO category minima, marker distances and TAWS class contents as remembered.
- Sources: Kayton and Fried, Groves and Skolnik added as textbooks; web links unchanged.

## ce-rcc-u2 (Limit State Design of Beams) correction pass, 21 Nov 2026

- Packet unchanged; all 7 subtopics were in the draft, so no chapter was added. CE3501 unit topics covered here: analysis and design of flanged beams (flange in the slab and in the web, with y_f), design aids for flexure (SP 16 Tables 1–4 and Table F), serviceability (L/d with k_t, k_c, k_f, Annex F crack width). The same CE3501 unit also lists bond and anchorage, shear and torsion; those are in the shear, torsion and bond book (ce-rcc-u3). The prestressed concrete course listed under this unit's "where" (WSM, end blocks, losses) belongs with the prestressed unit (ce-rcc-u6), not here. WSM analysis asked by one course is in ce-rcc-u1; the cracked-section stresses in the transformed-sections chapter use the same m.
- Examples changed from the draft: singly reinforced design gave 3 bars of 22 mm (1140 mm²) for 1022 mm² required, which puts x_u = 198.9 mm above x_u,max = 192 mm, so the "designed" beam was over-reinforced (now 112.5 kN·m from loads, 3 of 20 mm, checked); doubly reinforced design called A_st2 (211.9 mm²) the compression steel A_sc (true 217.3 mm², f_sc = 352.1 from the design curve) and over-provided 4 of 25 mm; the design-aid example used 5 bars of 16 mm in a 250 mm web (clear gap 23.5 mm, below aggregate + 5 mm); the deflection example only compared two given deflections with span/250 and span/350, now a full L/d check with k_t and k_c and an Annex F crack width. Added worked analyses: strain-compatibility over-reinforced section, doubly reinforced analysis by trials, T-beam with the neutral axis in the web and y_f, cracked transformed section with I_eff.
- Kept but not checked against a source this session: k_t and k_c come from the standard fitted equations to IS 456 Figs 4 and 5 (marked as curve fits in the text); SP 16 table numbers used in the book (Tables 1–4 singly reinforced by concrete grade, Tables 45–56 doubly reinforced, Table F for f_sc) and the Table F values (Fe415 355/353/342/329, Fe500 424/412/395/370 N/mm² at d′/d 0.05–0.20) are as remembered and agree with the Fig. 23A curve, but the printed SP 16 was not re-opened this session.
- Sources: IS 456:2000 and SP 16 added; Pillai and Menon, Varghese, Subramanian, Wight and MacGregor as textbooks; web links reduced to the BIS and ACI sites.

## ce-rcc-u5 (Design of Columns and Footings) correction pass, 21 Nov 2026

- Packet unchanged; all 8 subtopics were in the draft, so no chapter was added. CE3501 topics covered here: types of columns, axially loaded rectangular, square and circular (helical) columns, uniaxial and biaxial bending with SP 16 and the load-contour check, slender columns with the additional moment, wall footing, axially and eccentrically loaded isolated pads, sloped footing and the two-column rectangular combined footing. Retaining walls and water tanks are in the packet but not in CE3501.
- Packet data to note: the `where` list carries two exam-course units whose footing topics overlap, so footings appear twice; the retaining wall and water tank subtopics have no CE3501 counterpart.
- Examples changed from the draft: slenderness example called a ratio of exactly 12 short (IS 456 needs both ratios below 12), now slender about y with e_min 22.2/20 mm and a second example on M_a with k = 0.31; axial column 300 × 400 broke e_min ≤ 0.05D, replaced by a 400 × 400 design (6 of 25 mm, 2075 kN) and a helical column (8 mm helix at 50 mm); biaxial check used assumed SP 16 capacities, replaced by strain-compatibility uniaxial (174 kN·m at 1200 kN) and biaxial (8 of 20 mm fails at 1.31, 8 of 25 mm passes at 0.87) designs; wall footing used stirrups in a footing (below minimum) and the face moment for a masonry wall, now B 1.2 m, D 250 mm, moment at the masonry section; square pad stopped at bending depth, now a full rectangular pad with one-way, punching, central band and an eccentric pad (400.3 kN·m at the face); combined footing completed with SFD/BMD, shear with the top steel counted in the hogging zone, punching and transverse strips; retaining wall example had no geometry, now a full stability check (sliding fails, shear key) and stem design; water tank used 150 N/mm² for hoop tension, now 130 N/mm² (IS 3370-2:2009) with a thickness and concrete-tension check.
- Kept but not checked against a source this session: IS 456 and IS 3370-2 values as remembered (clause numbers given in the text); SP 16 chart readings replaced by computed p/f_ck values; the transverse-strip width for combined footings (column width + 2d) is a common choice, not a code rule.
- Sources: IS 456, SP 16 and IS 3370-2 added; Pillai and Menon, Varghese, Krishna Raju as textbooks; NPTEL and MIT links dropped.

## ce-survey-u1 (Foundations: Surveying Principles and Distances) correction pass, 21 Nov 2026

- Packet unchanged; all 6 subtopics were in the draft, so no chapter was added. CE25C03's matching unit is "Levelling" (chain surveying, datum, benchmarks, levelling methods, booking and reduction, contouring): chain surveying and datum/benchmarks are covered here; levelling, booking and contouring belong to the universal levelling unit (ce-survey-u3).
- Packet data to note (first unit of the subject): the CE25C03 unit mapped to this book is mostly levelling, which the universal syllabus puts in u3; four `where` entries (iitd, iitb, nitk, nitc) list the whole course's topics under "unit 1", so they are not a per-unit list; the SRM entry is its modern-equipment unit (EDM, total station, GPS), which overlaps u5 more than this unit.
- Examples changed from the draft: the tape that reads 100.05 m on 100.00 m was called a tape that "under-measures" (it is short and over-reads); the datum example gave a 134 m orthometric height at Chennai's coordinates, now a survey pillar plus a separate UTM zone and central meridian calculation; code-style "dry run / output" blocks removed from the scale and tape examples; new second EDM example (coarse/fine phase, prism constant, vertical angle: 423.070 → 422.460 m); quiz answers fixed for the catchment map scale (1:50,000, not 1:250,000) and the check-line verdict.
- Facts fixed: reciprocal ranging does not "prolong" a line; the 1.5 cm offset rule replaced by the limiting length of offset; scale classes (1:25,000 and 1:50,000 are medium, topographic); sag formula is per span (times n spans); "Not for exam" beyond line.
- Kept but not checked against a source this session: the 250 km² plane-survey guide (textbook value); typical chain, rod and arrow dimensions; carrier-wave grouping of EDMs; the older Indian datum on the Everest ellipsoid with origin at Kalianpur, and the open series maps on WGS84.
- Sources: S. K. Duggal added; DGCA and ISRO links dropped (not about this unit).
- Later the same day: the 13 model answers were lengthened to 444–643 words (scaled to marks) and the library copy updated.

## ce-survey-u6 (Remote Sensing and Image Interpretation) correction pass, 21 Nov 2026

- Not in the exam course CE25C03 (remote sensing is outside it); no exam topics added. Packet data looks right: the seven subtopics match the remote-sensing units of the syllabi; the only `where` entry is a remote-sensing unit of an engineering surveying course.
- Examples changed from the draft: the hazy-day reflectance example halved the radiance and so contradicted the chapter's own path-radiance paragraph (now T = 0.9, L<sub>p</sub> = 4.0: sensor 22.0, uncorrected 0.173, corrected 0.157); NDVI example now reads vegetation, soil and water from the figure (0.818, 0.100, −0.333) and shows the shaded crop unchanged; new second examples: Wien peaks (0.50, 9.66, 3.62 µm), orbital period at 705 km (98.9 min, 14.56 orbits, 2752 km spacing) and 35 786 km (86 164 s), 8-bit vs 12-bit quantisation (DN 128/128 vs 2049/2056), photo scale 1:20 000 with tower height 25.2 m from shadow, error matrix (OA 0.830, κ = 0.725).
- Facts fixed: band table (NIR 0.7–1.3, SWIR 1.3–3, mid IR 3–8, TIR 8–14 µm; no "3–15 µm window"), mid-IR window 3–5 µm, the 1.37 µm cirrus band, reflectance changes with the surface (season), irradiance with area, tilted-photo scale, small-angle GSD, 2ⁿ − 1 steps; unit numbers in prerequisites named by topic.
- Kept but not checked against a source this session: Landsat 8 at 705 km with a 185 km swath and 16-day repeat; the 6S/MODTRAN and Indian mission descriptions are qualitative.
## ei-sensor-u1 (Foundations: Sensor Characteristics and Errors) correction pass, 21 Nov 2026

- Taught as the Biomedical course Sensors and Measurements (BM25C05) unit 1. Packet data to note (first unit of the subject): the subject name in the packet is "Sensors and Transducers" (built from EI25C02), so the book's header says that, not the exam course name; the SRM entry is a Fraden-style "sensors, signals and systems" unit that also lists strain gauge, load cell and thermocouple characteristics (unit 2 material); the NITC entry is a MEMS course whose unit 1 belongs with the micro sensors unit.
- Examples changed: the loading example said 24.99 mV with a 0.01 mV loss (the loss is 0.0125 mV, 0.05 %), now with a second 10 kΩ case (23.81 mV, 4.76 %); the calibration example now has down-scale readings and hysteresis (0.04 V = 1.0 %FS) and uses the 3.98 V output span as the %FS denominator, the same convention as the static-characteristics chapter; a second dynamic example added (catheter-transducer, f<sub>n</sub> 25 Hz: ratio 2.08 at 20 Hz with ζ 0.2, 0.975 with ζ 0.6); bank Q10 recomputed (s = 11.55 mV, 95 % ±8.3 mV with t = 2.262); bank Q7 given real data; bank Q11 changed from a payment-counter scale to a neonatal scale.
- Exam topics added: measurement system configuration with a blood-pressure channel; primary and secondary transducers; primary, secondary and working standards with examples, and the 2019 SI definitions; limiting errors; test-input response table (step, ramp, impulse, sine); biomedical sensor table by physical principle.
- Facts fixed: unit cross-references by number replaced with topic names; Hall coefficient symbol and underscore maths; IRCTC dropped; OpenStax link dropped.
- Not verified this session: the 5 µV/V/mmHg disposable blood-pressure transducer rating (standard value, from memory of the AAMI figure); quartz d = 2.3 pC/N.

## ch-mass-u3 (Gas Absorption) correction pass, 21 Nov 2026

- Taught as Mass Transfer II (CH3551) unit 1, Absorption. Packet data: unit 2 of the universal syllabus already has "Stage-wise and differential contactors" and "Mass transfer with chemical reaction", which CH3551 lists under absorption; the book covers the absorption side (contactor types table in chapter 3.4, reaction regimes in 3.9) and points to the unit 2 topics by name.
- Examples changed: the running Y* = 2X example was labelled SO₂ in water, which contradicts chapter 3.1 (SO₂, H = 40 atm, m = 40); it is now acetone vapour in water, which fits m ≈ 2 and the 30 000 kJ/kmol heat effect. HETP formula fixed to H_OG ln λ/(λ − 1) (0.348 m, 4.08 stages; the draft had λ ln λ/(λ − 1), 0.256 m, 5.5 stages) and its quiz (0.324 m, not 0.487). Minimum-L/G rounding made consistent (1.809, 2.713, 257.7 kmol/h). Gas-halved quiz now recomputes N_OG (3.07) instead of assuming it constant.
- Added for CH3551: contactor types (stagewise and differential), stage-by-stage stepping table and figure for the plate absorber, multicomponent Kremser example (lean oil, four solutes), adiabatic N_OG by Simpson's rule (4.75 → 6.06), stripping minimum gas and stripping factor, 1/K_Ya = 1/k_Ya + m/k_Xa.
- Not verified this session: the 15–50 mm water per metre design pressure drop and the 50–70 % of flooding rule are standard textbook guides quoted from memory; acetone's m ≈ 2 near room temperature is an estimate from its activity coefficient and vapour pressure, so the book calls the line "the plant's equilibrium data".
## ch-mass-u1 (Mass Transfer Operations, unit 1: molecular diffusion; correction pass 21 Nov 2026)

- Mass Transfer I (CH25C05) unit 1, not part of the CH3551 exam course. Packet data to note (first unit of the subject): the IIT Bombay (CL 319) and NITK (CH251N) `where` entries hold the whole course's topic list as "unit 1" (absorption, distillation, extraction, drying), so they do not describe this unit; the same lumped lists reappear in u2 and u7. In u2 the Manipal entry is a Mass Transfer II unit (distillation, extraction, leaching), and in u7 the NITC unit 3 entry is mostly extraction (u5 material) with drying at the end.
- Examples changed: the mothball (naphthalene) example used a surface mole fraction of 0.0100, about 90 times the real vapour pressure at room temperature; now 11 Pa (y = 1.09×10⁻⁴), so the radius halves in 143 days, not 38 h. Python code dropped from the classification example. Quiz answers fixed: N_A = J_A error direction (D too large by 1/(1 − y_A)), D_AB = D_BA for any binary (not only ideal), pseudo-steady failure conditions, first-term slab series error (1.12 at Fo = 0.05), Wilke friction argument.
- Facts fixed: the two-bulb cell was called Winkelmann's method (Winkelmann's is the Stefan tube); Wilke's equation stated for a stagnant mixture, not "a dilute species"; liquid-versus-gas flux comparison (about ten times smaller, not "still significant"); unit cross-references by number replaced with topic names; underscore subscripts set as real subscripts.
- Added: liquid stagnant-film example (acetic acid through water, 1.02×10⁻³ mol/m²·s), Stefan tube and Winkelmann formulas, Chapman–Enskog and Wilke–Chang formulas with an ethanol–water example (1.47 vs 1.24×10⁻⁹ m²/s), structure-sensitive and insensitive solid diffusion, Knudsen and effective diffusivity with a pellet example, slab average-concentration series with an example (27.2 h vs 52.6 h for the centre); 12 full model answers with numbers.
- Not verified this session: naphthalene vapour pressure 11 Pa at 298 K and D = 6.1×10⁻⁶ m²/s (standard handbook values, from memory); the measured ethanol–water D of 1.24×10⁻⁹ m²/s.
## ch-mass-u5 (Liquid Extraction and Leaching) correction pass, 21 Nov 2026

- Exam course CH3551 Mass Transfer II (its extraction and leaching unit). Topics now covered: solvent characteristics, stagewise calculations for batch and continuous extractors, spray, packed and mechanically agitated contactors with design (settler area, HTU–NTU height, flooding diameter), packed bed extraction with reflux, pulsed and centrifugal extractors, supercritical extraction, solid–liquid equilibria (N–y diagram), batch and continuous leaching equipment, percolation, moving bed and the Shanks system, multistage cross-current and counter-current leaching with stage efficiency.
- Examples changed: the counter-current leaching example used one wash ratio E = V/L = 0.889 for the whole battery; with a dry feed stage 1 has a 400 kg/h overflow and stages 2–3 have 600 kg/h, so the answer is 53.7 kg/h lost and 78.5 % recovered (not 73.9 kg/h and 70.4 %), with 8 ideal stages for 95 %. The cross-current comparison in the counter-current chapter claimed 77.5 % in five cross-current stages with 500 kg/h (impossible: the limit is 65.7 %); now 60.0 % in three stages, 903 kg/h needed to match. Stage efficiency rewritten (0.7 does not make 3 real stages 2.1 ideal; 5 real stages match 3 ideal). Tie lines on a right-angled diagram said to be horizontal; driving-force claim for counter-current reversed; settler sized on the dispersed-phase flow (now continuous-phase flow over Stokes velocity); pulse velocity explanation; "caffeine is non-polar" corrected; Shanks system described with moving solids (the solids stay; the liquor inlet and outlet are switched).
- New examples: lever-rule stage on the triangle (E 147.3 kg, K 1.54, β 29.4), real-stage count at η = 0.7, Δ point at (−1.87, 0.252) and S<sub>min</sub> 362 kg/h, HTU–NTU column 3.74 m × 1.46 m, two-stage cross-current leaching (74.6 %), centrifugal settling at 2012 g.
- Packet note: the right-angled triangle method subtopic is tagged advanced (one university), but it is the standard Hunter–Nash construction most textbooks teach; the chapter is longer than the advanced target because it carries the stage construction the other chapters rely on.
- Not verified this session (no web access): CO<sub>2</sub> density about 0.84 g/cm³ at 40 °C and 200 bar (standard tabulated value).
- Follow-up the same day: the 12 bank model answers were lengthened to the brief's 360–990 words (graphical and stage-by-stage checks, solvent-ratio effects, retained-solution effect, Shanks cycle description); one limit corrected in the packed-column answer (below ε = 1 a column removes at most the fraction ε).

## ei-sensor-u4 (Piezoelectric, Hall Effect and Optical Sensors) correction pass, 21 Nov 2026

- Packet unchanged; all 11 subtopics (including the two BM25C05 additions, phototube/PMT/scintillation counter and photodiodes/cells/spectrophotometry) were in the draft, so no chapter was added. BM25C05 unit 3 topics covered: phototube, scintillation counter, PMT, photovoltaic and photoconductive cells, photodiodes, phototransistors, a comparison table of all six photoelectric devices, spectrophotometric and clinical uses (haemoglobin at 540 nm, pulse oximetry), piezoelectric transducer as pressure (pulse, heart sounds) and ultrasound transducer (imaging probe, Doppler blood flow).
- Facts corrected from the draft: stroboscope quiz (a single still mark at 1200 and 2400 flashes/min cannot mean 1200 or 600 rpm; rewritten with two marks at 4800/min giving 2400 rpm); force-balance answer said the 0.16 A coil current is sent as the output (now scaled to 16.8 mA on 4-20 mA); Hall drift remedies (ratiometric and chopper do not cancel R_H drift); permeability change under torque (rises on the tension diagonal, falls on the compression one); photoelectric threshold for semiconductors is the band gap, not the work function; critical angle measured from the normal; OTDR is not phase-sensitive (only phi-OTDR is); photodiode table rows (LDR needs a supply; light meters run photodiodes at zero bias); "absorbance adds" sentence; broken anchor to a photoelectric chapter id that does not exist; ASCII 2^N and theta_res; all unit-number cross-references replaced by topic names.
- Examples added: charge amplifier vs voltage amplifier through 100 pF cable (-0.23 V vs 0.213 V), Doppler blood flow 0.40 m/s, accelerometer design (fn 3183 Hz, H 0.9971 at 1 kHz), Hall clamp-on current sensor (31.4 mT, 11.9 mV/A), magnetostrictive position sensor (0.70 m, 28 um per count), fibre NA and critical angle, PMT photon-to-anode-current (84.5 uA), photodiode TIA readout of the spectrophotometer (T 0.50, A 0.301).
- Kept but not checked against a source this session: NaI(Tl) light yield of about 38 photons per keV, FBG sensitivities 1.2 pm/ue and about 10 pm/degC at 1550 nm, magnetostrictive waveguide speed of about 2800 m/s (stated as calibrated per sensor).
- Sources: Khandpur's Handbook of Biomedical Instrumentation and Webster's Medical Instrumentation added; the six Wikipedia links kept.

## ae-struct-u4 (Bending of Thin-Walled Beams) correction pass, 21 Nov 2026

- Packet unchanged (no subtopic added for this unit). AE3501 unit 1 topics covered in 4.2 and 4.3: the k method, the neutral axis method and the principal axis method are each taught and worked on one Z-section (171.4 MPa at the web corner by all three), and deflections under unsymmetrical bending by the curvature equations and by principal axes. SRM's "beam deflection shape using MATLAB" is a short Python program with its output (Python, not MATLAB, so it runs here); "bending moment distribution for wings and fuselages" is covered as the lift and drag moments at a station in 4.5.
- Facts corrected from the draft: restrained anticlastic stress is +νσ, not −νσ; the neutral axis "perpendicular to the moment vector" wording; the I_u/I_v labels swapped between chapters 2 and 3 (now I_u = ∫v² dA about u throughout); I_xy symmetry rule (one axis of symmetry is enough); thermal held-straight stress is not self-equilibrating (it carries a moment); lost superscripts in the thermal chapter; one sign convention (y up, M_x positive when positive y is in tension) used in every chapter.
- Packet note: the IIT Bombay `where` entry for every ae-struct unit is the whole-course description, not a unit topic list; harmless but uninformative.

## ce-survey-u3 (Levelling and Contouring) correction pass, 21 Nov 2026

- Packet unchanged. The draft run stopped on an error: chapter 2 ("Levels and their temporary and permanent adjustments") was empty and there was no unit.json or web.json, so chapter 2 and all unit sections were written new.
- CE25C03 unit topics covered: datum, benchmarks, levelling methods including fly and check levelling, booking and reduction (with inverted staff and missing entries), contouring. "Chain surveying" in the same CE25C03 unit belongs to the foundations unit (chain and tape surveying), so it is not taught here.
- Packet data to note: "Curvature and refraction; reciprocal levelling" is tagged advanced, but it is in every standard textbook and a regular exam problem; the chapter says only that few syllabi list it by name. "Areas, volumes and reservoir capacity" is tagged advanced and kept short.
- Facts corrected from the draft: capacity now includes the volume below the lowest contour; HE doubling statement tied to the gradient, not the angle; valley floor (not sides) rises upstream; HI booking check extended to the intermediate sights; the arithmetic checks no longer claimed to catch misread readings; prismoidal rule given in its standard contour form (odd number of contours).
- Kept but not checked against a source this session: the 1/7 refraction factor and 6370 km radius (standard textbook values); the permissible-error constant is given only as C√K with the value set by the specification.
- Sources: four Wikipedia pages and the Survey of India note on the vertical datum, all opened this session; Punmia, Duggal, Basak, Subramanian and Ghilani and Wolf as textbooks.

## ae-struct-u1 (correction pass, 21 Nov 2026)

- Packet unchanged; all 10 subtopics were in the draft, so no chapter was added. queue.json says 9 subtopics for this unit; the packet has 10 (stress analysis of fuselage and tail unit was added for AE3501).
- AE3501 exam topics covered: loading and analysis of wing, fuselage and tail unit (shear and moment on the wing, pressure plus bending on the fuselage, tail balancing load, fin torque); use of the V-n diagram for sizing wing, fuselage and tail. The subtopic id still reads "v-n-diagram-and-its-use-in-wing-sizing" though the chapter now covers fuselage and tail sizing too.
- Facts corrected from the draft: n<sub>max</sub> is flat from V<sub>A</sub> to V<sub>D</sub> for transport aircraft (the draft's reviewer said it falls to 2.0 at V<sub>D</sub>, which is wrong); n<sub>min</sub> is −1 to V<sub>C</sub> then rises to 0 at V<sub>D</sub>; taper lowers the root bending moment; the torsion box resists twist through its enclosed area; leading and trailing edge order; stringer and longeron roles.
- Kept but not looked up this session (well known, from memory): CS-25 limit load factors 2.5 (or 2.1 + 24 000/(W+10 000) lb) and −1.0; design gust velocities about 20/15/7.5 m/s EAS at V<sub>B</sub>/V<sub>C</sub>/V<sub>D</sub>; material property values in the specific-strength table.
- Sources: MIT OpenCourseWare link dropped (university-hosted); FAA, EASA and NASA kept.

## ce-survey-u7 (Geographic Information Systems) correction pass, 21 Nov 2026

- Not in the exam course CE25C03 (GIS is outside it); no exam topics added. Packet data looks right: the six subtopics match the GIS units of the syllabi, and the application topics in the `where` entry (drought management, rural school planning, building attributes, zonal planning) are covered in the chapters and the question bank.
- Examples changed from the draft: the metro-station buffer example now gives each street's distance from the station and computes the new pipe from chord lengths 2√(R² − d²) (Market Street 366.6 m + Lake Road 124.9 m = 491.5 m, buffer 125 664 m²); the wells example tests "inside ward 7" on the coordinates, so the spatial and attribute queries return different wells; new second examples: vector against raster storage (16 016 B against 4 MB, ratio 250) and slope and aspect from a DEM window (13.5°, 24.0 %, 213.7°).
- Facts fixed: affine fit (3 points fix it exactly, 4 or more by least squares, second order needs 6 or more); dangle, undershoot and overshoot; Everest and WGS84 described correctly; grid length reduces to the ellipsoid before the 0.9996 scale factor (1000 m at h = 100 m gives 999.584 m); datum shift "a hundred metres or more"; sliver and spatial-query glossary entries; unit and chapter numbers named by topic; DGCA and a GIS blog link dropped.
- Kept but not checked against a source this session: none of the numbers depend on outside data; the UTM easting of about 391 600 m for 80° E, 13° N is a rounded spherical estimate.

## ce-survey-u2 (Compass, Plane Table and Traversing) correction pass, 21 Nov 2026

- Packet unchanged; all 6 subtopics were in the draft, so no chapter was added. CE25C03's matching unit is "Control Surveying, Adjustment": traversing, coordinate computation, errors, weights and adjustment are covered here (weights of observations and weighted angle corrections added to the traverse chapter); horizontal and vertical control, triangulation and trilateration belong to the universal control-survey unit (ce-survey-u4). The SRM entry mixes contours and curves (u3/u4) with traverse computation.
- Examples changed from the draft: the closing-error example used sums (−0.34, −0.19) that did not come from any traverse in the book; it now adjusts the traverse of the latitude and departure chapter (ΣL −0.23, ΣD −0.12, e 0.259 m at 207°33′, 1 in 2950, Bowditch coordinates traced to the millimetre); the omitted-measurement example now uses the same traverse (DA 226.03 m at 303°24′); a second area example computes the area of that adjusted traverse (36 047 m²); the bank questions that said "given" without data now carry full data (local attraction, Bowditch, area, Bowditch vs transit, blunder hunt).
- Facts fixed: rule for leftover minutes in the compass chapter; the trap on bearings; a paragraph on carrying bearings from interior angles for theodolite traverses; precision limits stated without invented specification numbers; "only a few universities teach it" removed; Unit 1, Unit 4, Unit 7 and chapter-number cross-references replaced by topic names.
- Kept but not checked against a source this session: compass traverse acceptance of about 1 in 300 to 1 in 600 (textbook value); the 5″√n angular allowance is not used in this unit.
- Sources: MIT and OpenDroneMap links dropped (not about this unit); USGS link retitled; Basak textbook title corrected.
## ei-sensor-u2 (Resistive Transducers and Strain Gauges) correction pass, 21 Nov 2026

- Taught as the Biomedical course Sensors and Measurements (BM25C05). Examples changed: the column load-cell output was 1.59 mV, which treats all four gauges as seeing the axial strain; with two axial and two transverse gauges it is V<sub>s</sub>·GF·ε(1 + ν)/2 = 1.03 mV (text, key term and figure corrected); the thermistor at 37 °C is 6349.6 Ω; the hot-wire example lost its code, dry run and output and uses √u; the LDR quiz gives slopes (12.5 mV/lux at 100 lux, 1.39 mV/lux at 500 lux); bank Q7 restated with both the linear law (130.80 Ω) and Callendar–Van Dusen (130.90 Ω, 0.3816 Ω/°C) instead of "β = 0"; bank Q8 outline fixed (2530 Ω, −88.9 Ω/°C, not −0.11 kΩ/°C); bank Q9 put in the book's E and u notation; bank Q11 changed from cement bags to an invasive blood-pressure transducer design; a potentiometer trap now says loading error in volts peaks near two-thirds of the stroke.
- New second examples: electrogoniometer (1.324 V ideal, 1.298 V loaded, 1.7°), cantilever half bridge (600 µε, 3.0 mV), torque shaft (32.6 MPa, ±204 µε, 4.07 mV, 15.7 kW), clinical thermistor divider (1.961/2.018/2.156 V, 27.9 mV/°C, self-heating 0.26 °C at 3.3 V).
- Exam topics added: bonded and unbonded gauges, half and exact quarter-bridge formulas, cantilever displacement and diaphragm pressure transducers, the disposable blood-pressure transducer, Seebeck/Peltier/Thomson effects stated correctly, and biomedical uses (electrogoniometer, ventilator and spirometer flow, incubator humidity, needle thermocouples, hospital weighing).
- Facts fixed: unit references by number replaced with topic names; underscore and caret maths; key terms for CVD, thermistor β, hot-wire, LDR, Seebeck S and load cell; Webster and Khandpur added to the textbooks; MIT and NPTEL links dropped.
- Not verified this session: the 5 µV/V/mmHg transducer rating (same as unit 1); thermistor dissipation constants (1–2 mW/°C) and the 5 mW/°C RTD figure are typical values.

## ae-struct-u2 (correction pass, 21 Nov 2026)

- Packet unchanged; all 8 subtopics were in the draft, so no chapter was added. The unit is AE25C02 (Structures I) and outside the AE3501 exam, so no exam topics were added. The AE25C02 line "basic computational analysis and validation" is covered by a short paragraph in the truss chapter on checking a matrix program by hand.
- Facts corrected from the draft: the propped cantilever's largest sagging moment is 9wL²/128 (6.75 kN·m in the example), not R_A²/(2w) (18.75), which ignored the fixing moment; distribution-factor key term said k = I/L (now 4EI/L or 3EI/L); fixed end moment key term pointed at the wrong chapter.
- Reviewer notes on the draft that were already fixed in the draft text (sudden load four times the energy, fixed-fixed contraflexure at 0.211L, the moment-distribution sign sentence, the wL⁴/(4EI) quiz) were checked and kept.
- Sources: MIT OpenCourseWare, NPTEL and OpenStax links dropped (university-hosted); Megson, Hibbeler and Timoshenko kept as textbooks.


## ae-struct-u3 (correction pass, 21 Nov 2026)

- Packet unchanged; all 9 subtopics were in the draft, so no chapter was added. The unit is AE25C02 (Structures I) and outside the AE3501 exam, so no exam topics were added.
- Packet note: the `where` list includes an SRM unit-4 plate-buckling course; plate buckling belongs with the thin-plates unit, not this column unit, and is only mentioned here as local buckling.
- Facts corrected from the draft: the end-conditions example used Euler for the fixed-fixed strut at 276 MPa, past the 200 MPa proportional limit (now marked invalid, with the limiting slenderness 99.3 for steel and 58.8 for aluminium); the beam-column example's EI did not match its E (now E = 70 GPa, EI 2520 N·m², P/P_E 0.603, factor 2.52, 102.0 MPa; exact tan u/u 2.24 gives 97.3); λ_t was defined two ways (now λ_p for the proportional limit and λ_J = 65.7 for the Johnson/Euler tangent point); σ_y meant both the y-direction stress and the yield stress (yield now σ_Y); Rankine-Gordon is presented as empirical, not derived.
- Examples added or changed: steel tube strut by Rankine-Gordon (λ 156.2, P_R 34.05 kN, safe 11.35 kN); secant bow 2.375 mm; Marin endurance limits 244.8 and 163.2 MPa (Marin factors given as question data, not read from charts).
- Sources: MIT OpenCourseWare link dropped (university-hosted); textbooks kept.
## ei-sensor-u5 (Chemical, Smart and Micro Sensors) correction pass, 21 Nov 2026

- Packet unchanged; all 10 subtopics were in the draft, so no chapter was added. BM25C05 Biosensors topics covered: advantages and limitations, components (block diagram), classification by transduction (electrochemical, optical, acoustic, calorimetric) and by biological element (enzyme, immunosensor), ISFET and IMFET (and EnFET), blood glucose sensors (first and second generation, strips, continuous monitors). Biomedical uses added across the unit: Clark pO2 electrode and paramagnetic O2 in anaesthesia, incubator and ventilator humidity, arterial-line pressure transducer (5 uV/V/mmHg), microneedles and lab-on-chip, smart pressure and SpO2 modules, acoustic immunosensors, fuel-cell breath alcohol.
- Facts corrected from the draft: zirconia temperatures made consistent (conducts above about 350 degC, run at 600-800 degC; example moved to 973 K, 49.2 mV; quiz to 1073 K, 70.3 mV); potentiometric "no current" now "ideally no current"; enzyme selectivity answer (electrode oxidises H2O2, not glucose); absolute humidity constant only at fixed volume; piezoresistor placement (opposite signs come from the longitudinal and transverse coefficients of p-type Si, not stretched vs compressed); capacitive gap quiz (exact 5.26 %, 5 % is the estimate); strain "band bending" replaced by band-structure change; PET temperature contradiction; inverse-variance fusion needs independent errors; voting needs a tolerance; YSZ "needs 700 degC"; SAW mass check (50 kHz/ng for 2 ng was about 400 times too high for a real device; now 13.5 Hz per ng/cm2 and 7.4 ug/cm2); normal fasting glucose 3.9-5.5 mmol/L (draft said 4-7); glucose-strip 1.06 mA marked as an upper bound; strip volume under 1 uL; IMFET, EnFET, FAD expanded; ISFET sub-Nernstian SiO2 noted; all unit and chapter-number cross-references replaced by topic names; ASCII subscripts and carets; a university-count sentence and an MIT OCW link removed; mismatched SparkFun link removed.
- Examples added: two-standard glucose calibration (S 15 nA per mmol/L, I0 15 nA, 7.0 mmol/L = 126 mg/dL), RH and dew point (60.0 %, 33.8 %, 16.7 degC), capacitive pressure sensor (4.427 to 4.660 pF), KOH mask opening (505 um, 361 min, 1714 um), smart BP module with temperature compensation (123 vs 120 mmHg), ISFET at 37 degC (61.5 and 55.4 mV/pH, -5.54 mV).
- Kept but not checked against a source this session: SAW mass sensitivity 13.5 Hz per ng/cm2 at 100 MHz (order of magnitude from the Wohltjen constants for ST quartz); CO cell 70 nA/ppm in a model answer (stated there as an assumed data-sheet figure).
- Sources: Khandpur and Webster added; Wikipedia ISFET, Surface acoustic wave and Glucose meter added.

## ch-mass-u4 (Distillation) correction pass, 21 Nov 2026

- Taught as Mass Transfer II (CH3551) unit 2, Distillation. All eight exam topics are covered: VLE and Raoult's law with ideal and non-ideal systems (activity coefficients, positive and negative deviation), enthalpy-concentration diagrams, flash, differential and steam distillation, multistage rectification, McCabe-Thiele and Ponchon-Savarit, total, minimum and optimum reflux, multicomponent shortcut methods, azeotropic and extractive distillation. Packet data looks right; no subtopic was missing, so no chapter was added.
- Examples changed: the McCabe-Thiele example claimed 13 stages without showing them; it is now stepped off in a table (13 stages incl. reboiler, feed on stage 7). The reflux example multiplied a rounded R_min (1.3 × 1.44 = 1.872 ≈ 1.88); it is now 1.3 × 1.444 = 1.878 and continues to 14 stages at R_opt, checked by Gilliland (14.0). The Ponchon-Savarit chapter described the construction loosely and only had the flat-enthalpy case; it now steps three trays on sloped lines (H = 50 − 10y, h = 20 − 4x: Δ_D 89.1, Δ_B −26.6 kJ/mol, L/V 0.663 → 0.653). The multicomponent chapter's only example was binary; it is now a benzene-toluene-xylene case (N_min 8.49, θ 1.428, R_min 1.25, 19 stages). The flash example was given V/F; it now computes it. Steam distillation example added (5.03 mol, 0.588 kg steam per kg organic) and the Rayleigh example's average distillate (0.556). Azeotrope also given in mol % (89.5). A quiz with y_i/x_i = y_j/x_j = 1.2 (impossible for a binary) replaced.
- Facts fixed: two-phase pressure condition stated as necessary only; adiabatic flash wording; a Rachford-Rice cross-reference that pointed to the multicomponent chapter; "Unit 3" named by topic; Lewis relation and the reboiler basis for tray counts added; trap lines in the azeotrope chapter were written as bare false statements and now say what is wrong; tangent pinch and the saturated-vapour R_min (2.90) added; bank Q6 had no relative volatility (α = 2.5 added) and two bank outlines had wrong formulas.
- Not verified this session: the pressure at which the ethanol-water azeotrope disappears (written as "roughly 10 kPa"); latent heats quoted in one model answer (benzene 30.7, toluene 33.2, methanol 35.3, water 40.7 kJ/mol) are handbook values from memory; the 16.8 kPa organic vapour pressure in the steam example is given data, not a real compound.
- ch-mass-u3 also rebuilt with one cosmetic fix: commas that had slipped inside subscripts (Y<sub>in,</sub>) moved outside; no text changed.

## ch-thermo-u5 (Solution Thermodynamics) correction pass, 21 Nov 2026

- Packet unchanged; all 8 subtopics were in the draft, so no chapter was added. The exam course CH25301 (Thermodynamics I) does not cover this unit (it is Thermodynamics II), so coverage was checked against the other syllabi's lists: generalized correlation for fugacity coefficients (worked), fugacity of liquids with the Poynting factor, heat effects of mixing (Q = nH^E), two-parameter Margules, consistency testing.
- Facts corrected from the draft: μ defined as a rate per mole, not "one mole added"; "escaping tendency" removed as a synonym for μ; (Z − 1)/P tends to B/RT, it does not vanish; Pitzer virial range stated by reduced pressure, not "a few bar"; Σ xᵢ ln xᵢ is negative; reasons for ΔH^id = 0 and ΔV^id = 0 separated; ΔU^id = 0 too; activity is a fugacity ratio, not an "effective amount"; G^E/RT = Σ xᵢ ln γᵢ needs pure-liquid standard states; van Laar and Wilson become symmetric with equal constants; Wilson cannot split because ΔG_mix has no hump; "Duhem relation" removed as a name for Gibbs–Duhem; a mixture analyze answer that wrongly concluded "not an ideal solution" from Gᴿ ≠ 0; Duhem's theorem dropped from this unit's key terms and glossary (it belongs to phase equilibria).
- Kept but not checked against a source this session: n-butane Tc 425.1 K, Pc 37.96 bar, ω 0.200 (standard table values); ethanol–water azeotrope about 89 mol % ethanol near 78 °C at 1 atm.

## ch-mass-u2 (Mass Transfer Operations, unit 2: mass transfer coefficients and interphase transfer; correction pass 21 Nov 2026)

- Mass Transfer I (CH25C05) unit 2, not part of the CH3551 exam course. Packet data to note: the IIT Bombay (CL 319) `where` entry is the whole-course list again (see ch-mass-u1), and the Manipal entry (Mass Transfer II, CHE 2222, unit 1) is a distillation, extraction and leaching unit that does not match this unit's topics.
- Examples changed: the evaporation example used a water-vapour concentration of 0.50 mol/m³ at the surface (about a third of saturation); now saturated air at 300 K (1.42 mol/m³) against 30 % humidity, with k_G, k_y and the stagnant-air correction. The film/penetration/renewal example worked backwards (a δ chosen to give k_L); now each theory is fitted to one oxygen measurement and used to predict a second solute (2.29 against 3.02×10⁻⁵ m/s). The analogy example used f = 0.008 on a laminar flat plate (the laminar value is 0.006); now a measured pipe pressure drop gives k_c, compared with the Linton–Sherwood correlation. The packed-height example had NTU given; now N_OG is computed from end driving forces and checked through HETP and Kremser (2.15 m both ways). The Murphree example was labelled an absorber although the vapour gained solute; now a distillation tray.
- Facts fixed: the NTU integral was written with y* − y (negative for absorption); "E_o is usually less than E_M" replaced by Lewis's relation (E_o above E_M when mV/L > 1); stages now numbered from the top; caustic enters a counter-current scrubber at the top, not the bottom; CO₂–MEA Hatta numbers are several tens, not about 10; quiz Q4 in 2.2 no longer says the liquid film "controls" at 65 %; units written as kmol/(m²·s) instead of kmol/(m²·s·Δy); carets and lost superscripts set as real superscripts; cross-unit references named by topic.
- Added: stagnant-B and equimolar coefficient types (k_G p_Bm = k′_G P), chord slopes m′ and m″ for curved equilibrium lines and the Henry's-law form 1/K_G = 1/k_G + H/k_L, Buckingham π argument for Sh = φ(Re, Sc), laminar pipe Sh = 3.66 and the Gilliland–Sherwood correlation with a wetted-wall example, Toor–Marchello film-penetration model, Lewis E_o–E_M relation, Kremser worked example, closed-form N_OG and HETP = H_OG ln λ/(λ − 1); nine figures drawn from the worked examples; 13 full model answers with numbers.
- Not verified this session: water vapour pressure 3.54 kPa at 300 K, naphthalene–air D = 6.1×10⁻⁶ m²/s, CO₂ Henry constant 1650 atm at 25 °C, and the CO₂–MEA rate constant "a few thousand m³/(kmol·s)" (standard handbook values, from memory); the Wikipedia further-reading links could not be fetched from this container.

## bm-instr-u1 (Bioelectric Signals, Electrodes and Recorders) correction pass, 21 Nov 2026

- BM3591 unit 1 topics covered: ECG normal and abnormal waves (5), heart-rate monitor, Holter and ECG troubleshooting (8), multichannel EEG, epilepsy, evoked potentials, MEG and now EEG maintenance and troubleshooting (9), EMG recording, analysis and fatigue (6), nerve and muscle stimulators with NCV (7), EEG and EMG biofeedback (10), load cell (3) and pedobarograph, gait and limb position (11).
- Packet problem: two `where` entries for unit 1 (MT4024E Biosensors and Devices; ECE 4320 Introduction to Biosensors) are biosensor courses and belong with unit 4 (Biosensors); the ECE 4320 entry's title reads "Total Number of contact hours" and its first topic "36 Biosensor classification" (a PDF parsing slip). Harmless for this book, which does not use them.
- Web sources in the draft that never loaded (NCBI Bookshelf, Khan Academy: captcha pages) and one university-hosted site were dropped.

## bm-instr-u2 (Cardiovascular and Respiratory Measurements) correction pass, 21 Nov 2026

- Packet unchanged; all 8 subtopics (including the BM3591 addition, whole-body plethysmograph, residual volume and airway resistance) were in the draft. BM3591 unit 4 topics covered: phonocardiography, spirometer lung volumes and vital capacity (bell spirometer V = A × Δh, BTPS factor), residual volume (body box plus helium dilution and nitrogen washout, added), pneumotachometer and airway resistance (interrupter method added; box method), whole-body plethysmograph, intra-alveolar and thoracic pressures (transpulmonary, chest-wall and transrespiratory defined), apnoea monitor (thermistor, mattress and capnography alternatives added).
- Facts corrected from the draft: the plethysmograph "exam approximation" V_tg = V_box × ΔP_box/ΔP_mouth (wrong: ignores the adiabatic box gas, the subject's volume and water vapour) replaced by the piston-calibrated ΔV and Boyle's law on the dry lung gas (30 mL × 970/9.7 = 3.0 L); R_aw from the closed- and open-shutter slopes (1.50 cm H2O per L/s); SpO2 "R = 0.55 reads 98 %" replaced by the textbook line SpO2 ≈ 110 − 25R (96 %); "sensors inside the alveoli" removed; pneumotachograph "sensitivity" renamed resistance R_pt; syringe checks volume, known flows check linearity; FEV1/FVC 0.75 alternative replaced by the lower limit of normal; restriction needs a low TLC; S1/S2 frequency band; methaemoglobin effect; radial-line vs cuff example now shows systolic up, diastolic down, MAP unchanged; ICG iodide wording; heart-sound and impedance-pneumography details; ASCII subscripts; all unit-number cross-references replaced by topic names.
- Examples added or rebuilt: dye curve from sampled points with trapezoids and an extrapolated tail (61.3 mg·s/L, 4.9 L/min; 3.7 L/min if recirculation is counted), thermodilution 5.04 L/min and the room-temperature area 1.93 °C·s, Doppler foetal shift 390 Hz, bell spirometer with BTPS (3.70 L to 4.00 L), interrupter R_aw, helium dilution FRC 3.0 L.
- Bank: BTPS item recomputed (factor 1.075, 3.22 L, not 1.08 and 3.24 L); pneumotachometer item changed to a realistic 0.5 cm H2O per L/s head; "UPI-era" wording removed; full model answers for all 13 long questions.
- Kept but not checked against a source this session (no web access): impedance-pneumography change of the order of 1 Ω per litre (stated as approximate), oscillometric amplitude ratios about 0.5 and 0.8 (given as an example only), K1 = 1.08 for 5 % dextrose. Sources: NPTEL and MIT OpenCourseWare links dropped (university-hosted); four Wikipedia article links added without opening them (Wikipedia is blocked from this container).
- Packet note: the anna BM25C08 `where` entry lists "Blood cell counter" under cardiac output; that topic belongs to Clinical Laboratory Instruments.

## ch-thermo-u1 (Basic Concepts and the First Law) correction pass, 21 Nov 2026

- Taught as CH25301 (Chemical Engineering Thermodynamics I) unit 1. All nine exam topics are covered, including the two the draft was thin on: compression and expansion of gases (isothermal, polytropic and isentropic ∫v dP work, compressor and turbine efficiency) and duct flow of compressible fluids (speed of sound, Mach number, area–velocity relation, critical pressure ratio, choking). The flow-processes chapter was rewritten for this; no subtopic was missing, so no chapter was added.
- Packet data to note (first unit of the subject): the Anna CH3401 entry has the title "9" (the hours column read as the title); the IIT Delhi (CHL2002), NIT Trichy (CLPC14) and NITK (CH202N) `where` entries hold the whole course's topic list as "unit 1" (PVT, second law, reaction heat effects), and several entries split one topic mid-phrase at commas ("mass and introduction to work-energy conversions"). Harmless for this book.
- Examples changed: the compressor example now runs to the actual outlet temperature and power (176.0 → 220.0 kJ/kg at η 0.80, 518.9 K, 110.0 kW; isothermal 69.3 kW); new nozzle example (206.2 m/s), unsteady tank-filling example (420 K, 2.489 kg), constant-volume gas thermometer example (372.86 K), and a three-step cycle checking ΣQ = ΣW; steady-flow quiz numbers rechecked (helium 501 K, 210 kJ/kg); code output removed from the heat-capacity example and its table corrected (29.10 J/(mol·K)).
- Facts fixed: bank Q9 claimed the reversible isothermal path gives maximum work in every case; bank Q6 assumed negligible velocity change across a nozzle; bank Q5 called electrical input to an insulated vessel "heat"; bank Q8 gave the wrong reason for equal ΔU; a nozzle was defined only by falling area (true only below Ma = 1); the kelvin was defined by the triple point (now the 2019 Boltzmann-constant definition, with ITS-90); flow speed written c so it no longer clashes with volume V; one sign convention (ΔU = Q − W) used throughout; university-hosted links dropped.
- Not verified this session: steam-table values in bank Q6 (v ≈ 0.2580 m³/kg at 1 MPa, 300 °C; ≈ 0.9599 m³/kg at 0.2 MPa, 150 °C) and the enthalpies there are standard table values from memory; bank Q13 uses explicitly assumed casing-loss and h₂s numbers.
## ch-thermo-u3 (Second Law, Entropy and Cycles) correction pass, 21 Nov 2026

- Packet: all 10 subtopics were in the draft, so no chapter was added. CH25301 topics checked: entropy from a microscopic point of view (its own chapter, now with a four-molecule Ω count and the R ln 2 link) and the steam power plant (Rankine chapter, now worked from IAPWS-IF97 steam values). Packet note: queue.json still lists 9 subtopics for this unit; the packet has 10 (the microscopic-entropy subtopic was added later).
- Examples rebuilt or added, every number rerun in Python (steam from IAPWS-IF97, R-134a and nitrogen from CoolProp): perfect engine plus a COP-3 refrigerator (300 kJ Clausius violation); heat pump against its reversible limit (3.5 vs 9.90); triple-point temperature scale (546.32 K); free expansion S_gen 5.76 J/K; 2 kg/s turbine (S_gen 0.689 kW/K, η_t 0.85) and a heat exchanger (0.0639 kW/K); absolute entropy 148.2 J/(mol·K) from four pieces; turbine ideal and lost work (η_II 0.872); Rankine 4 MPa/400 °C/10 kPa (35.3 %, 30.0 % with an 85 % turbine); R-134a cycle 0.14/0.8 MPa (COP 3.97 vs Carnot 5.08); Linde nitrogen at 200 bar (y = 0.0741).
- Facts fixed: Kelvin–Planck "some syllabi call this" wording; 2019 kelvin definition through k_B; CO residual entropy R ln 2 with the measured value about 4.6; Pauling ice R ln 1.5; Linde yield formula; nitrogen critical temperature 126 K; macrostate defined by a measured quantity; ideal work defined with T₀; other-unit references named by topic; MIT and NPTEL links dropped.
- Not checked against a source this session (no web access): measured CO residual entropy about 4.6 J/(mol·K); Pauling's ice value "close to measured".

## ce-survey-u5 (Modern Surveying: Total Station and GNSS) correction pass, 21 Nov 2026

- Packet unchanged; all 7 subtopics were in the draft, so no chapter was added. CE25C03's matching unit is "Modern Surveying" (total station components, working, errors and applications; bathymetry; GPS components, data acquisition, errors and applications; drone and LiDAR): all covered; GNSS data acquisition and applications paragraphs added.
- Examples changed from the draft: the bathymetry example added the tide instead of subtracting it (a tide above chart datum makes the charted depth smaller: 30.50 − 1.20 = 29.30 m), and ignored the transducer draft; the matching quiz answer and trap were reversed the same way; the total station quiz gave ΔE 170.573 (170.574); the drone example used a 150 m footprint that did not follow from the camera (now 3648 px × 3.27 cm = 119.4 m, 127 images, strips 53.7 m apart). New second examples: RL and stake-out from the total station, a pseudorange from satellite coordinates, DRMS/2DRMS/CEP/vertical 95 %, airborne LiDAR swath and point density, setting out with a check from the backsight and a peg level, and the two-wire shaft transfer with its lateral error.
- Facts fixed: 2DRMS is 95 % to 98 % (about 98 % for circular errors), not "95 % for circular"; GNSS frames (GPS WGS84, GLONASS PZ-90, Galileo GTRF) instead of "GNSS computes in WGS84"; multirotor no longer said to carry heavier payloads; DTM/DSM/DEM made consistent; one pulse can give several returns; vacuum speed of light noted as a 0.03 % approximation; azimuth measured clockwise; "only a few universities teach this" removed twice; other-unit and plain chapter-number references replaced by topic names and links.
- Reviewer flags already fixed in the draft before this pass: prism constant applied before reduction, α/β reuse in the total station chapter, pseudorange formula, mask-angle quiz answer.
- Kept but not checked against a source this session: typical accuracies quoted for airborne, terrestrial and mobile LiDAR, RTK and drone (1 to 3 GSD vertical); the Drone Rules, 2021 summary (Digital Sky registration, remote pilot certificate, green zone up to 120 m, yellow and red zone permissions, five weight classes); production rates of 400 and 800 points a day in the 200 ha comparison are stated as typical assumptions.
- Sources: QGIS documentation dropped (GIS, not this unit); DGCA, GPS.gov, Navipedia, FIG and OpenDroneMap kept.

## ce-survey-u4 (Theodolite, Tacheometry and Control Surveys) correction pass, 21 Nov 2026

- Packet unchanged; all 8 subtopics were in the draft, so no chapter was added. Every chapter was rewritten from the draft and its reviewer notes, and every example, quiz and bank number was run in Python.
- CE25C03 unit topics covered: horizontal and vertical angles, temporary and permanent adjustments, trigonometric levelling (single and double plane), stadia, subtense and tangential tacheometry, horizontal and vertical control, triangulation, traversing and trilateration, coordinate computation (triangle coordinated and checked from two stations; closed traverse with Bowditch adjustment), errors, weights and adjustment of observations (weighted mean, normal equations, station and triangle adjustment).
- Packet data to note: "Simple, transition and vertical curves" is not in CE25C03 (it comes from other syllabi); the chapter is kept. "Coordinate computation" and "traversing" are in CE25C03 but have no packet subtopic of their own; they are covered in the triangulation and control chapters. Trigonometric levelling and weights are tagged advanced although CE25C03 lists both; the chapters say only that few syllabi list them by name.
- Facts corrected from the draft: the plate level test swings the instrument through 180° about the vertical axis (the draft transited the telescope); the cross-hair ring test tilts the telescope, not a swing; the collimation test hair goes to BC/4 from C; the additive constant is about 0.3 to 0.45 m for external focusing and zero only with an anallatic lens or internal focusing; the subtense bar is set square to the line of sight; the face mean does not remove vertical-axis tilt or refraction; the chainage of the second tangent point is T₁ + curve length (the draft gave I + T, 2559.19 instead of 2550.25 m); σ₀ uses n − u; e = V²/gR is a ratio; summit curve sign restored; true circular offsets distinguished from the parabola.
- Kept but not checked against a source this session (standard textbook values): the triangulation order table (base and side lengths, average and maximum triangle closures 1″/3″, 3″/8″, 6″/12″), spherical excess of about 1″ per 196 km², traverse precision about 1 in 25 000 for first order and 1 in 5000 to 1 in 10 000 for site work, tacheometric accuracy 1 in 500 to 1 in 1000, c = 0.3 to 0.6 m/s³ and a superelevation cap of 0.07.
- Sources: six Wikipedia pages (Theodolite, Tacheometry, Triangulation (surveying), Traverse (surveying), Track transition curve, Least squares) and the NGS home page, all opened this session; the draft's gps.gov, Ordnance Survey and DGCA links were dropped as off-topic for this unit. Textbooks: Punmia, Duggal, Basak, Subramanian, Ghilani and Wolf.
## ae-struct-u5 (Shear Flow, Shear Centre and Torsion) correction pass, 21 Nov 2026

- Packet unchanged. AE3501 unit 2 topics covered: shear flow due to bending (first two chapters), open sections with and without stiffening elements (Z-section by integration, channel with booms by jumps), torsion of open sections (angle against a closed tube from the same strip, channel stringer), shear centre of symmetric and unsymmetric open and closed sections (channel, Z, stiffened channel, box with a thick front wall, two-cell box, mixed section), idealisation, single and multi-cell bending and torsion, tapered beams, Wagner. SRM's "rate of twist of a wing section using MATLAB" is a short Python program solving the two-cell box under shear.
- Facts corrected from the draft: boom area for a spar web (stress ratio −1, not +1); Wagner boom force; the open-section torsion example's stress (1250 MPa) and its unequal-material comparison; ∮ds/t is dimensionless; sweep does not feed the vertical taper flow; the multi-cell shear-centre procedure; the diagonal tension trap direction.
- Packet note: as for every ae-struct unit, the IIT Bombay `where` entry is the whole-course description.
- Unverified and left out: web links other than Continuum Mechanics (the network blocks fetching, so nothing new could be checked).


## ch-mass-u6 (Adsorption, Ion Exchange and Crystallization) correction pass, 21 Nov 2026

- Exam courses: CH3551 Mass Transfer II (adsorption, ion exchange and membrane unit) and CH25C05 Crystallization. Topics now covered: types of adsorption and adsorbents (with zeolites 3A/4A/5A/13X and carbon molecular sieve), isotherms with the effect of pressure and temperature (heat of adsorption from two isotherms), stagewise (single, cross-current, counter-current), moving-bed and simulated moving-bed, fixed bed and breakthrough with LUB scale-up, ion-exchange principle, resins, selectivity, cycle, co- and counter-current regeneration, two-bed, mixed-bed and continuous units, solid and liquid membranes, osmosis and RO with J = A(ΔP − Δπ), UF with MWCO and gel layer, electrodialysis with I = zFQΔC/(εN); crystal geometry (seven systems, habit, polymorphs, shape factors), solid–liquid equilibrium with hydrates, yield and purity, heat effects, Miers theory, classical nucleation theory, growth in series and the ΔL law, CSD, MSMPR derivation and moments, crystallizer classes (Swenson–Walker, FC, DTB, Oslo) and batch and continuous design.
- Examples changed: fixed-bed example now integrates the area above the curve (q at break point 3.16 mg/g, saturation 6.03 mg/g, LUB 0.28 m; the draft used C<sub>0</sub>Qt/W shortcuts that overstate the loading); solubility figure drawn with the cooling path horizontal at 40 g per 100 g water from 60 to 20 °C (the draft path was wrong); crystallizer heat balance no longer double-counts (cooling: sensible + crystallization = 37.0 kW; vacuum: Vλ = sensible + crystallization, 54.8 kg/h vapour, 171.0 kg/h crystals); MSMPR quiz corrected (lowering supersaturation at fixed τ lowers G and 3Gτ; size grows with τ only as τ<sup>(i−1)/(i+3)</sup>); growth example rescaled to a realistic rate (0.072 mm/h); ion-exchange quiz on ion count (two Na<sup>+</sup> per Ca<sup>2+</sup>, equivalents equal); anion selectivity series put in the right order; zeolite N<sub>2</sub>/O<sub>2</sub> reason (equilibrium, quadrupole; carbon sieve is the rate case); Langmuir K<sub>L</sub> = slope/intercept and Freundlich slope = 1/n wording; football-field area comparison replaced; "6.4"/"Unit 3" cross-references replaced by links.
- New examples: monolayer capacity 0.32 g/g; Langmuir and Freundlich fits from data (q<sub>m</sub> 40.0, K<sub>L</sub> 1.50; 1/n 0.311, K<sub>F</sub> 22.7); stagewise carbon 2.52 / 1.67 / 1.12 kg; demineraliser 48 L + 72 L resin; MgSO<sub>4</sub>·7H<sub>2</sub>O yield 50.8 %; nucleation r* and ΔG* at S = 1.5, 2, 4; MSMPR fit (G 0.10 mm/h, M<sub>T</sub> 85 kg/m³, L<sub>D</sub> 0.60 mm) and mass fractions; RO 22.8 m²; ED 7.6 A, 0.92 kWh/m³. Nine figures hand-drawn from the worked examples; 13 bank questions with full model answers.
- Packet note: queue.json lists this unit with 8 subtopics but the packet has 9 (the membrane chapter). Crystallization takes four of the nine chapters but is in CH25C05 only, not in CH3551.
- Not verified this session (no web access): tabulated solubilities used in quizzes (KNO<sub>3</sub> 110 and 32 g per 100 g water at 60 and 20 °C, NaCl 36–39 g), the Na<sub>2</sub>SO<sub>4</sub> transition at 32.4 °C and seawater osmotic pressure about 27 bar.

## ei-sensor-u3 (Inductive and Capacitive Transducers) correction pass, 21 Nov 2026

- Taught as the Biomedical course Sensors and Measurements (BM25C05). The draft had stored chapter 3.3's examples under the wrong key (so the book failed to build) and drew its synchro figure as a box diagram; both fixed. Packet unchanged; all 7 subtopics were in the draft, so no chapter was added.
- Examples changed or added: push-pull variable reluctance pair (69.81 and 57.12 mH, 0.250 V rms either way, against +0.132/−0.119 V for one coil); LVDT tendon rig (0.24 V/mm at 3 V, ±0.60 V full scale, linearity ±6.25 µm, −1.20 mm gives 0.288 V antiphase and −4.80 V after the demodulator); synchro example rewritten with stator voltages (5.90, 0, −5.90 V at 30°) and a 10° control-transformer error of 1.736 V; induction potentiometer (0.868 V at 10°, 2.500 V at 30°, sine-law errors 0.5 % and 4.7 %, resolution 0.057°); eddy-current skin depth (Al 0.259/0.082 mm, stainless 1.35/0.43 mm at 100 kHz/1 MHz; a 0.5 mm sheet needs 1 MHz); centrifuge proximity tachometer (4 slots, 400 Hz = 6000 rpm; 15 000 rpm needs 1000 Hz, above an 800 Hz sensor); differential three-plate capacitor (1.968/1.610 pF, ratio 0.100, 0.500 V; one gap gives +11.1/−9.1 %); ventilator capacitive pressure sensor (7.083 → 7.699 → 11.805 pF, 0.308 and 2.361 V, small-change formula 8 % and 40 % low).
- Facts fixed: microsyn described correctly (four-pole stator, dumbbell rotor); synchro supply is single-phase AC, not three-phase; coupling-coefficient and demodulator answers; lift-off trap; bank Q8 outline (44.27/49.19 pF; 2.46 pF/µm average, 2.21 at rest); bank Q11 changed to a ventilator airway-pressure sensor (0–100 cmH₂O); quizzes and traps that duplicated the examples removed for length; unit references by number replaced with topic names; OpenStax link dropped; Webster and Khandpur added.
- Exam topics added: push-pull variable reluctance, differential capacitor, skin depth, and biomedical uses (respiratory inductance plethysmography, variable reluctance airway-pressure transducers, LVDT biomechanics rigs, ventilator capacitive pressure sensors, electret stethoscopes and microphones, incubator capacitive humidity, proximity sensing in hospital equipment).
- 14 full model answers (sketches of the variable reluctance transducer and the LVDT in Q1 and Q2); seven figures hand-drawn from the worked examples.
- Not verified this session: medical-device usage claims (Validyne-type variable reluctance transducers in lung-function testing, LVDTs in physiological pressure transducers, capacitive ECG electrodes); the IEC assured operating distance of 0.81 S<sub>n</sub>; typical proximity correction factors (stainless 0.70, brass 0.50).
- Packet note: one source entry lists this as its unit 3 correctly; another source's entry is a generic sensors list that does not match this unit.

## ei-sensor-u6 (Signal Conditioning, Data Acquisition and Actuators) correction pass, 21 Nov 2026

- Packet unchanged; all 10 subtopics were in the draft, so no chapter was added. BM25C05 topics covered: bridges (Wheatstone, Kelvin, Maxwell, Hay, Schering), filters (low-pass, high-pass, band-pass, band-stop, notch), pre-amplifiers, differential and isolation amplifiers, displays (DVM, multimeter, CRO with CRT deflection, DSO, spectrum analyser). Biomedical uses added across the unit: ECG front end (1 mV on up to ±300 mV offset, 0.05 Hz high-pass, notch, driven right leg, isolation to about 10 uA leakage), patient-monitor DAS, telemetry and MRI fibre links, ventilator and infusion valves, syringe pump, nitinol stents, bioimpedance (four-terminal), patient monitor as a slow DSO, EEG FFT bands.
- Facts corrected from the draft: 50 Hz hum is cut to about a third by a 15.9 Hz first-order filter, not removed; isolation test voltage vs working voltage; the 5/2 valve (not the cylinder) is the electro-pneumatic interface; hydraulic/pneumatic force ratio 25 (150/6 bar), with the table rows on force and cleanliness fixed; lead vs pitch for a lead screw, and step count depends on drive mode (stepper quiz answer corrected); CMRR of a four-resistor difference amplifier with 1 % resistors at gain 100 is about 68 dB (three places); Wheatstone key term now R1/R3 = R2/Rx; all unit and chapter-number cross-references replaced by topic names; ASCII subscripts and carets; a "few universities" sentence, a college name, and MIT OCW and OpenStax links removed.
- Examples added (one per chapter): thermistor interpolation 37.0 degC and 0-10 V divider 3.125 V; patient-monitor DAS (1850 S/s, 540.5 us, 76.3 uV, 0.153 uV at the electrodes, 250 Hz); RTD lead error (3.9 and 0.13 degC) and 12.4 mA = 78.75 degC; cylinder retraction 890.6 N vs hydraulic 29.4 kN; solenoid peak-and-hold (2.0 A 48 W, 0.5 A 3.0 W, 10 % duty); syringe pump (3200 microsteps, 0.3125 um, 0.175 uL, 15.9 pulses/s for 10 mL/h); piezo stack 5.0 um vs NiTi wire 2.0 mm; Hay (Q 15.9, Lx 0.996 H, Rx 393 ohm) and Schering (500 pF, tan delta 0.0101); ECG CMRR (5 mV hum at 100 dB vs 0.5 V at 60 dB; high-pass 0.048 Hz); CRT S = 0.2 mm/V, 50 V per cm, 1250 Hz.
- Kept but not checked against a source this session: typical ranges quoted in model answers (sigma-delta up to about 1 MS/s, PZT hysteresis 10-15 %, SMA fatigue 1e6-1e7 cycles, Kelvin bridge 0.1-0.2 % at 1 mOhm); the k = 10 N/m spring used for the 8.18 V pull-in is an assumed value, stated as such.
- Sources: Khandpur and Webster added; Wikipedia Wheatstone bridge, Instrumentation amplifier, Oscilloscope and Successive-approximation ADC added.

## bm-instr-u5 (Therapeutic Equipment) correction pass, 21 Nov 2026

- BM3591 topics covered: internal and external pacemakers with batteries (pacemakers and defibrillators), AC and DC, internal and external defibrillators with the Lown circuit (same chapter), defibrillator protection circuit and cardiac ablation catheter (last chapter), ventilators cycled by pressure, volume, time, flow and patient (ventilators), humidifiers, nebulizers and inhalators, muscle and nerve stimulators (electrotherapy).
- Packet problem: the only `where` entry (BM3591) carries "unit": 1 and the title "Cardiac Equipment; Respiratory Assist", which joins two syllabus units; its topics match this unit, so the book follows them. Heart-lung machine, diathermy, lithotripsy and cryogenic techniques come from the universal subtopics, not from that entry.
- Not verified against a source in this session: the 80 nF electrohydraulic capacitor (typical of the classic water-bath lithotripter), the mercury-zinc pacemaker cell life of 2–3 years and the 33–44 mg/L, 34–41 °C humidity target for intubated patients; all are standard textbook values.

## ch-thermo-u6 (Phase Equilibria) correction pass, 21 Nov 2026

- Packet unchanged; all 7 subtopics were in the draft, so no chapter was added. The exam course CH25301 (Thermodynamics I) does not cover this unit (it is Thermodynamics II), so coverage was checked against the other syllabi's lists: stability and the binodal/spinodal, phase rule and Duhem's theorem, P-x-y and lever rule, bubble and dew calculations (bubble T by iteration), azeotropes from activity coefficients, Henry's law, phi-phi flash with Rachford-Rice, LLE, SLE and the eutectic.
- Facts corrected from the draft: the phase rule used P for both pressure and the number of phases, now π; equal pressure needs a flat interface; μ defined as a rate per mole; stability stated as the sign of d²(g^M/RT)/dx₁² (∂²g^M/∂x₁² = RT times it); binodal is the common-tangent locus, not the tangent line; Raoult's two assumptions (ideal-gas vapour, ideal solution with f = P^sat) separated; "a two-parameter model needs Gibbs-Duhem as the second relation" was wrong (one azeotrope gives two γ, enough for van Laar or two-parameter Margules); "unlike molecules repel" changed to "attract less"; CO₂ Henry constant 1.6 × 10³ changed to 1670 bar (molality 0.0999, not 0.1043 mol/kg); SLE equation limited to T < T_m with the subcooled-liquid reference; plait point wording; K_D basis noted; LLE three-phase quiz garbled answer rewritten; Duhem's theorem now says one of the two variables must be extensive when F = 1; bank outlines with a wrong azeotrope degree-of-freedom count and a wrong three-phase statement fixed; a "taught by only a few universities" sentence removed; MIT OCW and LearnChemE web sources removed (university-run).
- Examples added: binodal and spinodal for A = 2.5 (0.145/0.855 and 0.276/0.724), lever rule for benzene–toluene at 100 kPa (x₁ 0.2436, y₁ 0.4388, 19.9 % liquid), bubble temperature of benzene–toluene at 101.325 kPa (92.0 °C, y₁ 0.714), O₂ from air (4.83 × 10⁻⁶, 8.6 mg/kg), Wilson-K and Rachford-Rice flash of methane/propane/n-butane at 300 K and 20 bar (β 0.368), ideal eutectic (311.7 K, x_A 0.652); azeotrope of the A = 1.2 system worked in the text (x₁ 0.958, 60.13 kPa).
- Kept but not checked against a source this session: Henry constants of CO₂ (1670 bar) and O₂ (4.4 × 10⁴ bar) in water at 298 K; methane and propane critical constants (190.6 K, 45.99 bar, 0.012; 369.8 K, 42.48 bar, 0.152); SVN Antoine constants for benzene and toluene; ethanol–water azeotrope about 89 mol % near 78 °C at 1 atm.

## bm-instr-u3 (Clinical Laboratory Instruments) correction pass, 21 Nov 2026

- Packet unchanged; all 8 subtopics were in the draft, so no chapter was added. This unit is not in BM3591; the BM25C08 topic "Blood cell counter" is covered by the cell-counter chapter, and the ICPE11 topic "intra-arterial blood gas analyzers" now has a paragraph (fibre-optic optodes).
- Facts corrected from the draft: flame temperatures (air–LPG about 1900 °C, air–acetylene 2200–2300 °C, not 1700–2000 °C); the lithium internal standard sits in the diluent and serves the K channel too, with a note that lithium itself cannot then be measured that way; 766 nm needs a red-sensitive detector; blood gas lead (pO₂ is oxygenation, not acid–base); the "cold sample reads low pCO₂" claim replaced by 37 °C reporting and patient-temperature correction; base excess wording; co-oximetry measures haemoglobin species only; Coulter dilutions (RBC/PLT about 1:50 000, WBC about 1:500 on a separate lysed aliquot, not 1:500 for red cells); "D is often 1:200" made D = 200; chromatography retention time for columns, Rf for plates; SDS binds to proteins; friction factor N·s/m; centrifuge lead (denser than the liquid; lighter particles move inward); Stokes' law units; serum protocol given in × g; sievert defined with the weighting factor; GM dead-time formula; "most large Indian laboratories" removed; "only a few universities" removed from the about text and two chapters; ASCII powers and subscripts.
- Examples added or rebuilt: flame K/Li internal standard (0.42/0.50 × 0.10 × 50 = 4.2 mmol/L, ratio unchanged at −10 % spray); Winter's check (30.5 ± 2 mmHg); Coulter RBC 4.8 × 10¹² and WBC 7.0 × 10⁹ per litre; ALT kinetic rate 88.4 U/L; carryover 0.81 %; TLC Rf 0.25/0.70; albumin mobility 6.25 × 10⁻⁹ m² V⁻¹ s⁻¹; 1500 × g needs 2990 rpm at 15 cm (750 × g at 7.5 cm); red cell Stokes settling 2.2 µm/s (8 mm per hour); GM dead time 1000 → 1250 counts/s. Quiz items with implausible results rebuilt (sodium 80 mmol/L, a 2000-cell Neubauer square).
- Bank: flame item changed from 180 mmol/L to 141 mmol/L; the Henderson–Hasselbalch item (pH 7.30, pCO₂ 45) is a mixed metabolic and respiratory acidosis by Winter's formula, not a plain metabolic acidosis; the Coulter item changed to a white cell count (8.0 × 10⁹ per litre) because 75 000 per µL fitted no cell type; the "same diluted sample" sodium and red cell item rewritten so the two results come from two dilutions. Full model answers for all 14 long questions.
- Kept but not checked against a source this session (no web access): the ¹²⁵I counting efficiencies in the GM versus scintillation answer (1 % and 75 %, labelled illustrative); the Coulter sensing-zone volume of about 6 × 10⁻⁷ mL (labelled an estimate); the platelet and red cell thresholds (2–20 fL, about 36 fL). Web sources were already Wikipedia only; not reopened (blocked here).

## ch-thermo-u2 (PVT Behaviour and Equations of State) correction pass, 21 Nov 2026

- Taught as CH25301 unit 2. All four exam topics are covered: PVT behaviour of fluids (now with the volume expansivity and isothermal compressibility of liquids), mathematical representation of PVT behaviour (virial and cubic equations, with the generic cubic table for van der Waals, RK, SRK and PR and how to solve for the volume root), the generalized compressibility factor correlation (Z = Z⁰ + ωZ¹ with ω defined) and generalized equations of state (Pitzer virial correlation and the generalized cubic in reduced form, both worked). No subtopic was missing, so no chapter was added.
- Packet data to note: the IIT Bombay entry (CL 260, Molecular and Statistical Thermodynamics) is a statistical-mechanics course and does not belong to this unit; the Anna CH3401 entry has the title "9" again; the IIT Delhi, NIT Trichy and NITK entries repeat the whole-course "unit 1" lists seen in ch-thermo-u1.
- Draft status was "error": the phase-diagram figure had fallen back to a box diagram. All five figures are now hand-drawn from the worked examples (log-P phase diagram of water, three compression paths, CO₂ ideal against van der Waals, Z against Pr at Tr = 1.2, ice-to-steam enthalpy path).
- Examples changed: the phase example now uses the real 1 bar saturation temperature (99.6 °C) and the duplicate molar-volume example became a cross-check step; the ideal-gas paths get a second example with W, Q and ΔU for each path; new van der Waals volume-root example (Newton, CO₂ at 40 bar, 0.4996 L/mol, Z 0.801); the chart example's Z was 0.65, now 0.61 to match the generalized Peng–Robinson value (0.609); new n-butane example (Pitzer 0.879, PR 0.858); new ammonia heat-of-reaction example (ΔH°298 −92.22 kJ, ΔU −87.26 kJ, Kirchhoff to 700 K −110.5 kJ).
- Facts fixed: missing Z < 1 sentence; RK term written as T0.5; critical-point derivative wording; adiabatic compression explained as heating (396 K), not cooling; lost superscripts in PV^k and TP^((1−γ)/γ); Kay's rule named with its limits; "factor of five" claim removed; ΔH°f temperature stated; integral limits; three broken links to anchors that do not exist; bank Q0 outline said molecular size fails first (attraction does, Z < 1 at moderate pressure); bank Q1 heating path mixed the three pressure ranges; bank Q4 used the opposite sign convention to the book; glossary isobaric work had the wrong sign; university-hosted links dropped.
- Not verified this session (standard table values from memory): methane Tc 190.6 K, Pc 45.99 bar, ω 0.012; n-butane Tc 425.1 K, Pc 37.96 bar, ω 0.200; water β ≈ 2.6×10⁻⁴ K⁻¹ and κ ≈ 4.5×10⁻⁵ bar⁻¹ at 25 °C; h_fg 2256.4 kJ/kg at 100 °C; the steam-table check in bank Q10 (about 2625 kJ/kg); the measured CO₂ vapour pressure at 280 K (about 42 bar) quoted against van der Waals in bank Q14.

## ch-mass-u7 (Mass Transfer Operations, unit 7: humidification, cooling towers and drying; correction pass 21 Nov 2026)

- Mass Transfer I (CH25C05) unit 4, not part of the CH3551 exam course. All 9 packet subtopics were in the draft, so no chapter was added; the one CH25C05 topic the draft lacked, vapour–liquid equilibrium and enthalpy of a pure substance, is now a section of the humidity-terms chapter (Antoine equation for water checked at 40 °C: 7.36 against 7.38 kPa; liquid and vapour enthalpy, h_v ≈ 2501 + 1.88T). NIT Trichy's "air conditioning" and "recirculating water gas humidification" topics are covered in the humidification chapter. Packet data to note: the NIT Calicut (CH2005E) unit 3 entry is mostly extraction topics with drying added; the IIT Bombay and NITK entries are whole-course lists again.
- Examples changed: comfort dew point (30 °C and 40 % RH gives about 15 °C, not 16 °C; the sticky-air case is now 30 °C and 70 % RH, dew point near 24 °C); percentage-against-relative-humidity quiz now at 60 °C and 50 % RH (44.5 % against 50 %); adiabatic saturation example used c_s 1.04 (now 1.022, closing the check at 0.0092); spray-chamber example gains its transfer units, NTU = ln[(T_in − T_as)/(T_out − T_as)] = 1.27; cooling-tower example had saturated inlet humidity with a 24 °C wet bulb and h*(40 °C) = 166.9 (now 30 °C dry bulb, Y1 = 0.0163, h* = 166.1, KaV/L = 1.23 by Simpson and Chebyshev, outlet Y 0.0313, evaporation 0.0135 kg/s); through-circulation example now computes the outlet temperature on the adiabatic line (31.5 °C, 75 % RH), the saturation limit (27.6 °C, Y 0.0236) and the bed's heat-transfer units (2.1); rotary-dryer heat example now finds the heat supplied and the drying efficiency (47 %).
- Facts fixed: the constant-H_s enthalpy NTU was applied to an adiabatic washer (whose enthalpy hardly changes); now limited to water held at a fixed temperature, with the adiabatic form beside it; humid volume valid only at 101.325 kPa; percentage humidity sentence about an examiner; wet-bulb temperature defined where the chart is introduced; enthalpy read along the wet-bulb line; forced and induced draught naming; dryer heat supplied versus "fuel duty /η"; glossary "compression humidification" (compression dehumidifies); key term KaV/L now carries c_p; cross-unit references named by topic; "only a few universities teach this chapter" removed; NPTEL and MIT links replaced by Wikipedia.
- Added: constant-rate prediction R_c = h(T − T_w)/λ_w with h = 0.0204 G^0.8 and an example (2.15 kg/(m²·h)); graphical integration of a curved falling-rate stage (4.09 h); through-circulation bed relation (T2 − T_as)/(T1 − T_as) = exp(−h a z/(G c_s)); rotary-dryer heat-transfer units N_t (economic 1.5 to 2.5); nine figures drawn from the worked examples on real IAPWS-IF97 curves; 13 full model answers with numbers.
- Not verified this session: the parallel-flow coefficient h = 0.0204 G^0.8 and its range, the N_t economic range 1.5 to 2.5, and the toluene–air psychrometric ratio near 1.8 (standard textbook values, from memory; the last also follows from (Sc/Pr)^(2/3)); the Wikipedia further-reading links could not be fetched from this container.

## ch-thermo-u4 (Thermodynamic Property Relations) correction pass, 21 Nov 2026

- Packet: all 8 subtopics were in the draft, so no chapter was added; CH25301 unit 4 topics (U, H, A, G; Maxwell relations; partial derivatives and the Jacobian method; residual properties; property tables and diagrams) are all covered.
- Examples added, every number rerun in Python (steam from IAPWS-IF97/IAPWS-95, CO₂ and propane checked against CoolProp): boiling water ΔA = −PΔV = −3.05 kJ/mol with ΔG = 0; van der Waals CO₂ expansion ΔU 327.6 J/mol; liquid water 1 → 100 bar by Maxwell relations (ΔS −0.0460, ΔH 165.2 J/mol vs tables −0.0469 and 164.5); CO₂ at 350 K, 20 bar by virial/Abbott (Z 0.9425, H^R −598.4, S^R −1.231, φ 0.944; accurate 0.940, −604, −1.243, 0.944); superheated steam by interpolation (231.2 °C vs 230.7); ice Clapeyron slope −135 bar/K (pressure melting cannot explain skating); van der Waals Cp − Cv for CO₂ 11.35 J/(mol·K) (accurate 14.6); (∂T/∂P)_S = TVα/Cp by Jacobians (0.182 K for water to 100 bar, tables 0.187). Water Cp − Cv example re-based on IAPWS data at 300 K (0.910, not 0.793).
- Facts fixed: −ΔG is the largest non-expansion work and −ΔA the largest total work; ΔA = ΔU − TΔS only at constant T; A and G stated as extensive state functions; Gibbs–Helmholtz derived and used; molar heat-capacity units; (∂G/∂T)_P < 0 from S > 0, not "stability"; Cp ≥ Cv (equal when α = 0); broken ice-melting link and the ice-skating myth removed; Jacobian expansion of (∂S/∂P)_T in (T, V) spelled out; bank: (∂U/∂V)_T for P(V − b) = RT is 0 (draft said bP²/RT), ideal-gas Cp − Cv is R (draft said 0), Jacobian (∂H/∂P)_T outline corrected, key terms for Cp − Cv and γ rewritten; residual-versus-excess question replaced by a propane virial residual calculation. NPTEL, LibreTexts, OpenStax and a mismatched Wikibooks page dropped from the web sources; other-unit references named by topic.
- Not checked against a source this session (no web access): formation values for NH₃ (ΔH_f −45.9, ΔG_f −16.4 kJ/mol) and the H₂ fuel cell (ΔH° −285.8, ΔG° −237.1 kJ/mol) are standard table values; Abbott correlation constants as in the standard textbook; helium inversion temperature about 40 K.

## bm-instr-u4 (Biosensors) correction pass, 21 Nov 2026

- Packet unchanged; all 7 subtopics were in the draft, so no chapter was added. This unit is not in BM3591; no exam-course topic was missing.
- Facts corrected from the draft: transducer output is proportional for amperometric and logarithmic for potentiometric sensors, and sensitivity is given both as µA per mmol/L and mV per decade; the worked example's glucose oxidase Km of 5.0 mmol/L (made up, and below the reported 20–40 mmol/L) replaced by 25 mmol/L with an apparent 60 mmol/L; "an enzyme electrode pulls an unfavourable equilibrium" replaced by the real reason the electrode oxidises H₂O₂ or the mediator; "cells and chemoreception" sentence rewritten; ISFET fabrication steps put in CMOS order with the sensing-layer deposition; V_T, I_D, V_G and powers of ten written with real subscripts and superscripts; glucose-dose part (d) rebuilt (the unit mix-up gives 73.9 units, about 40 times the 1.84 units needed, or no correction at all the other way round); DNA wash at Tm removes only about half the mismatch; T10 is a linker, MCH backfill still done; ferrocene tag always present; FRET spelt out before its formula; R0 about 4–7 nm for quantum-dot donors; the 2–10 nm size is the core; "sensitive without complex optics" limited to gold strips; unit-number cross-references replaced by topic names.
- Examples added: blank standard deviation and LOD (0.030 mmol/L); antibody occupancy at 0.1, 1 and 9 times Kd; potentiometric urea electrode (4.75 mmol/L); ISFET read at 37 °C with a 25 °C slope (0.012 pH error); CGM MARD (8.1 %); DNA impedance R_ct (5 %, 30 %, 150 %); FRET distance from quenching (4.34 nm); Debye length in serum and 100-fold dilution (0.79 and 7.9 nm).
- Bank: full model answers for all 14 long questions; the calibration item worked by least squares (11.79 nA per mmol/L, intercept 2.3 nA, LOD 0.15 mmol/L by 3σ/S, or 0.21 mmol/L by blank + 3σ).
- Kept but not checked against a source this session (no web access): glucose oxidase Km of 20–40 mmol/L (from the reviewer note); Si₃N₄ ISFET slopes of 45–56 mV per pH; the troponin numbers in the lateral-flow answer (24 kDa, an assumed Kd of 0.1 nmol/L, labelled illustrative); the selectivity table in the biosensor-versus-chemical-sensor answer (labelled illustrative). Sources: NPTEL, MIT OpenCourseWare and the Open Textbook Library (university-hosted) dropped; NIBIB, LibreTexts and the IUPAC Gold Book kept; Wikipedia list unchanged, not reopened (blocked here).

## ch-thermo-u7 (Chemical Reaction Equilibria) correction pass, 21 Nov 2026

- Packet unchanged; all 8 subtopics were in the draft, so no chapter was added. The exam course CH25301 (Thermodynamics I) does not cover this unit (it is Thermodynamics II), so coverage was checked against the other syllabi's lists: extent of reaction and mole tables, the minimum-G criterion, ΔG° and K with activities, van't Hoff with and without ΔCp°, K to composition, Q against K with conversion, yield and selectivity, pressure and inert effects, heterogeneous and multireaction equilibria with the reacting phase rule.
- Facts corrected from the draft: van't Hoff now derived from Gibbs–Helmholtz; the ΔCp° correction sign and the "plot ln K against 1/T" intercept stated correctly; "K is nonlinear in ξ" reworded (the equation in ξ is nonlinear, K is a constant); Q defined each time it is used; n_T basis stated for multireaction mole fractions; K_y defined at fixed T and P; inert added at fixed volume leaves ideal-gas partial pressures unchanged; the reacting phase rule used P for both pressure and phases and C/R symbols, now F = N − π + 2 − r; the claim that φ corrections are always small softened; a "taught by only a few universities" sentence and "some syllabi" asides removed; a quiz answer with a broken exponent (K_y = K(P/P°)²) fixed; bank items rewritten with worked numbers (ammonia K to 500 K: 0.174 with constant ΔH°, 0.103 with a constant ΔCp° of −38.3 J/(mol·K); ammonia at 700 K and 200 bar, K 8.56 × 10⁻⁵, X 0.458; liquid-phase K = 4 gives ξ 0.553, 0.592 with K_γ 0.8; Q 9.26 × 10⁻⁵ gives ΔG −29.0 kJ); MIT OCW web sources removed (university-run).
- Examples added: steam reformer with two extents (0.40/2.20/0.40/2.00/0.20 mol, total 5.20, X 0.60 and 0.267); G(ξ) for A ⇌ B at 500 K (slopes −8567 and +5134 J/mol, minimum ξ 0.724, 5345 J below pure A); ammonia K at 298.15 K from ΔG_f° (ln K 13.272, K 5.81 × 10⁵, 762 per mole NH₃); ammonia K at 500 K (0.174 constant ΔH°, 0.100 with ΔCp°, ΔH° −100.0 kJ at 500 K); water-gas shift with K = 1 (ξ 0.500 and 0.667); yield and selectivity (X 0.70, Y 0.50, 0.714, S 2.5); ammonia conversion against pressure at 500 K (0.158 at 1 bar, 0.846 at 100 bar, 0.832 with 10 % argon).
- Kept but not checked against a source this session: NH₃ ΔG_f° −16.45 and ΔH_f° −46.11 kJ/mol; the textbook Cp constants for NH₃, N₂ and H₂ used for the ΔCp° integration; water-gas-shift K ≈ 1 near 1100 K; CaCO₃ decomposition ΔH° about +178 kJ/mol with p_CO₂ reaching 1 bar near 1170 K; ethanol–water azeotrope about 89 mol % near 78 °C.

## bm-instr-u6 (Diagnostic Devices and Electrical Safety) correction pass, 21 Nov 2026

- Packet unchanged; all 8 subtopics were in the draft, so no chapter was added. BM3591's sensory-diagnostic topics (polygraph, BSR and GSR, pure-tone and speech audiometry, tonometers, slit lamp, auto refractometer) were all covered; speech audiometry (speech recognition threshold, word score) and audiogram conventions were filled out. The ICPE11 entry lists only "Electrical safety" and has an empty title.
- Facts corrected from the draft: insert-earphone reference 20 µPa and TDH-39 RETSPL 7 dB SPL (45 µPa) at 1 kHz, so the example's TDH-39 part is 67 dB SPL, 44.8 mPa; Hughson-Westlake steps and the 40 dB masking rule; dental X-ray: self-rectified and high-frequency supplies, dead-man switch, filtration 1.5/2.5 mm Al, cone 20 cm and 6 cm beam, new section on image receptors and dose; catheter path of 500 Ω at 0.1 V gives 200 µA (not the draft figure); microshock about 100 µA (20 µA in some studies) and 10 µA as the CF limit; earth continuity 0.1 Ω (0.2–0.3 Ω with cord); leakage limits table for normal and single fault (earth 5/10 mA, enclosure and B/BF 100/500 µA, CF 10/50 µA) with the 1 kΩ measuring device; tongue depressor reclassed as transient orifice use, class A; Goldmann 1 g reads 10 mmHg; refraction, cylinder axis and acuity wording; bank outlines for the leakage limits, the 0.8 Ω / 0.5 MΩ / 300 µA test and the pulse-oximeter licensing route fixed; a city name, an "Indian hospitals" aside and two "only a few universities" sentences removed.
- Examples added: dental exposure energy (70 keV, 0.0177 nm, 294 J in, 1.7 J of X-rays, 0.57 %); CF monitor on the analyser (8 µA passes, 62 µA fails the 50 µA single-fault limit); four more devices classed (thermometer A, urinary catheter B, bone screw C, stent D, mean rank 2.43); skin conductance (6.67 to 8.33 µS, a 25 % rise); auto-refractometer reading (−2.00 and −2.75 D meridians, SE −2.38 D, far points 0.50 and 0.36 m); pure-tone average quiz (45 dB HL, SRT 35–55).
- Bank: full model answers for all 13 long questions (393 to 570 words each).
- Kept but not checked against a source this session (no web access): the TDH-39 RETSPL of 7 dB SPL at 1 kHz; the 20 cm minimum focus-to-skin distance above 60 kVp; CDSCO class B for a pulse oximeter; the 2010 Supreme Court ruling on involuntary polygraph and narco tests. Sources: NCBI dropped; OSHA kept; Wikipedia pages added for audiometry, endoscopy, electrical injury, electrodermal activity, ocular tonometry and slit lamp.

## ae-struct-u6 (Plates, Buckling, Crippling and Composites) correction pass, 21 Nov 2026

- Packet unchanged. AE3501 unit 4 topics covered: rectangular plate under compression and the governing equation (derivation, k against a/b, k for other edge supports), sheets and stiffened panels under compression with effective sheet width, buckling under shear and combined loading, crippling (Needham and Gerard with worked numbers). SRM topics added: principal moments and anticlastic/synclastic surfaces, combined bending and in-plane loading (exact Navier magnification), local buckling of composite shapes, inter-rivet buckling and wrinkling, thin-walled column strength (Johnson parabola), torsional and flexural–torsional buckling (full coupled root), shear lag.
- Facts corrected from the draft: effective width 1.9 t√(E/σ) is the total width per stringer, not each side; compression with shear follows R_c + R_s² = 1 (the draft's circle overestimated the allowable shear by about 20%); M_xy had a factor-2 error; flange k = 0.425 not 4; Q_11 corresponds to ε₂ = 0; narrow-beam EI = b(D₁₁ − D₁₂²/D₂₂); divergence written with the aerodynamic centre offset e; damping cases; free-edge conditions.
- Constants checked against NASA TM-108399 (Needham C_e 0.316/0.342/0.366, Gerard 0.56 and 0.85, g = flanges + cuts, the compression–shear margin formula). Gerard's two-corner (Z, channel) constants differ between sources, so the book gives no numbers for them.
- Packet note: as for every ae-struct unit, the IIT Bombay `where` entry is the whole-course description.

## me-metro-u1 (Foundations: Measurement, Standards and Errors), new book, 1 Jan 2027

- 7 chapters, 21 figures (7 with a 3D model), 56 worked examples, 108 exercises, 13 long questions with full answers. Checker with --ncert --render: OK. No chapter on hold.
- Packet errors, whole subject: all seven `out` paths use the old 03_Books folder; IIT Bombay is in `taught_at` but not in `syllabi_compared`; `course_names` has "Software Quality Assurance" (a CSE subject) twice and the typo "Totalqualitymanagement".
- Packet errors, unit 1: the NIT Trichy `where` entry is its unit 4 (instrumentation), but standards, precision and accuracy are in its unit 1. No subtopic names air gauging or measurement system analysis; both are covered (generalized system, uncertainty).
- Packet errors, unit 6: the Manipal `where` entry is a powder metallurgy unit; SRM and NIT Trichy are missing. Unit 7: the only `where` entry (Anna, Basics of Metrology) is not about TQM.
- Checked at source: ISO 1:2022, IS 2984:2003, IS 2967:1983, IS 7014:1973, the Legal Metrology (National Standards) Rules 2011, ISO 10012:2026, ISO/IEC Guide 98-3:2008, NIST SP 330, NASA's 1990 Hubble report, and the BIS programme of work for editions (IS 19839:2026 micrometers stands beside IS 2967:1983).
- Not confirmed at a source: laser wavelength 0.632991 um ("assume" in the book); prototype metre 1020 mm long with a 20 mm section; the 10 % and 30 % gauge R&R limits; ISO/IEC 17025:2017 as the current edition; exam papers could not be opened.
- The page title keeps "Unit 1" because the checker demands it.

## me-metro-u1: Fact check, 1 Jan 2027 (Opus 5.6)

- Recomputed from the question's own numbers: all 56 worked examples and 162 questions (exercises, check-yourself and long answers). No wrong answer found.
- Fixed: the LVDT chain no longer calls an externally powered transducer "active" (many textbooks call it passive); the unconfirmed 20 mm section of the prototype metre was taken out.
- Confirmed: bar of about 102 cm with X section and 571 mm supports (UK Weights and Measures Act, Schedule 2, on the British copy); the 10 % and 30 % limits for gauge R&R (Minitab, quoting AIAG); ISO 10012:2026; IS 15371 (Part 1):2023 and IS 19839:2026 (BIS list PGD 25, 1 January 2027).
- Stays unconfirmed: ISO/IEC 17025:2017 as current edition rests on a page of the Swiss standards body updated in April 2026; the laser wavelength 0.632991 um is an assumed value in the book.
- Checker with --ncert --render: OK.

## me-metro-u2 (Linear and Angular Measurements), written 1 Jan 2027

- Packet: all 7 chapters written. One `where` row mixes thread and gear topics into this unit, and two others belong mostly to threads, gears or the introduction; those topics are left to Thread, Gear and Surface Metrology. Depth micrometer, clinometer, angle dekkor and alignment telescope are listed but have no subtopic of their own; they are covered inside the chapters on hand instruments, levels and the autocollimator.
- Standards read in full: IS 2984:2003, 2967:1983, 5359:1987, 5979:1981, 6231:1971, 7599 (Part 1):1975, 12257 (Part 1):1987, 4440:1996. Newer editions on the BIS PGD 25 list, texts not read: IS 6231:2026, 19839:2026, 16491 (Part 1):2024, 4239:2023.
- Not confirmed: R. K. Jain's textbook (left out); typical values for protector slips (2 mm), clinometers (1′ to 10″) and the angle dekkor (1′). No exam papers were at hand, so no question kind is marked often.
- Mikrokator: 9.1 l/(w² n) holds for the whole strip length l and n turns in each half, with edges that do not stretch (checked numerically).

## me-metro-u2: Fact check, 1 Jan 2027 (Opus 5.6)

- Recomputed: all 46 worked examples and 156 questions. No wrong final answer found.
- Fixed: the sign rule in the autocollimator squareness example contradicted its own subtraction; the sine-centre error in the taper-plug long answer was for the half angle but was compared with a full angle; four printed roundings that did not reproduce (66.18 rad per mm, 0.002909 rad, 41 254 mm); typical values of clinometer and angle dekkor are now called typical; the title and edition of Dotson's book.
- Phone: every table that scrolls sideways, the slip-gauge table first, now shows a hint above it at small width.
- Confirmed: Johansson's 102 blocks, 1896 and 1899 (Linda Hall Library); sets and limits of IS 6231:1971 and IS 5359:1987 read again; IS 6231:2026, 19592:2026, 19839:2026, 16491 (Part 1):2024 and 4239:2023 on the BIS list.
- Stays unconfirmed: 2 mm protector slips, clinometer 1 minute to 10 seconds and angle dekkor 1 minute are textbook values; the new 2026 editions were not read.
- Checker with --ncert --render: OK.

## me-metro-u3 (Limits, Fits, Tolerances and Gauges), new book, 1 Jan 2027

- Packet: one syllabus's topic list for this unit is a broad modern-manufacturing unit, and most of its topics belong to other subjects. "Filler gauge" should be "feeler gauge". Process capability is listed here by one syllabus, but it belongs to Statistical Quality Control (used here only to choose a grade). Tolerance charting is covered in the advanced stack-up chapter.
- Standards read: IS 919 Parts 1 and 2:1993, IS 3455:1971, IS 7859:1975, IS 7876:1975, IS 7018 (Part 1):1983, IS 3179:1990, IS 2102 (Part 1):1993 (archive.org copies), and an open copy of ISO 286-1:2010 for the newer terms.
- Not confirmed: the textbook rule of gauge tolerance = 10 % of work tolerance and wear allowance = 10 % of gauge tolerance (left out below about 0.09 mm); the values in IS 3455:2026 and IS 3179:2024, which could not be opened; the text of IS 919:2014; whether IS 7018 (Part 1):1983 is still in force.
- 8 chapters, 21 figures, 5 3D models (three.js r170, MIT notice kept), 52 examples, 107 exercises, 12 long questions with full answers. Checker: OK with --ncert --render.

## me-metro-u3: Fact check, 1 Jan 2027 (Opus 5.6)

- Recomputed: all 52 worked examples and 154 questions, with the IS 919 deviations and tolerances. No wrong answer found.
- Fixed: eight "A favourite question" lines and one "Most syllabi ask" line had no source; they now say what to be ready for.
- Confirmed on the BIS lists of 1 January 2027: IS 919 (Parts 1 and 2):2014, IS 7018 (Part 1):1983 still in force (reaffirmed February 2019), IS 7859 and IS 7876 reaffirmed February 2025, IS 3455:2026, IS 3179:2024, IS 8000 (Part 1):2019 and (Part 2):2024, IS 10721:2023, IS 18229 (Part 1):2023.
- Stays unconfirmed: the values in IS 3455:2026 and IS 3179:2024 and the text of IS 919:2014 could not be read; the book says so. The 10 % gauge tolerance rule is a teaching rule and is named as one.
- Checker with --ncert --render: OK.

## me-metro-u4 (Thread, Gear and Surface Metrology), new book, 1 Jan 2027

- 8 chapters, 50 figures, 12 turnable 3D models beside matching drawings. All 26 single drawings are 430 units wide, so labels stay at 11 px or more on a 390 px phone and no figure scrolls.
- Packet data: `out` still holds an old 03_Books path. The `where` row of a modern manufacturing course lists mostly manufacturing topics; only surface roughness belongs here. One unit title is cut off ("Measurement Of Linear, Angular Dimensions, Assembly And") and "TRANSMISSION ELEMENTS" is fused into its first topic. One university marked as covering 5 subtopics has no `where` row, and one in `taught_at` is missing from `syllabi_compared`. `course_names` holds an unrelated course (Software Quality Assurance). Some two-wire and three-wire lists also name 3D coordinate measuring machines, which belong to unit 5. Some gear and thread topics stand under other units.
- Standards read on the Bureau of Indian Standards lists on 1 Jan 2027: IS 4218 (Part 1):2025, IS 4211:2026, IS 7504:1995, IS 3681:1995, IS 4071:1986, IS 6311:1978, IS 6150:1971, IS 5440:1969, IS 18432 (Part 1):2024, (Part 2):2023 and (Part 3):2023. IS 15263:2002 and IS 10719:1983 are no longer listed and the book says so or uses them as older editions.
- Not confirmed: the websites of NPL (UK), ISO and NIST were refused by the network, so no fact is credited to them. The edition and year of Galyer and Shotbolt are not given. R. K. Jain's book was left out of the sources because it could not be confirmed.

## me-metro-u4: Fact check, 1 Jan 2027 (Opus 5.6)

- Recomputed: all 57 worked examples and 198 questions, the nine flatness heights and the roundness circles. No wrong answer found.
- Fixed: the caption of the gear pitch figure pointed to Example 7; its data are those of Example 6. Tables that scroll sideways on a phone now show a hint.
- Confirmed on the BIS lists of 1 January 2027: IS 4211:2026, IS 6311:1978, IS 6150:1971, IS 5440:1969, IS 12937:1990, IS 10275:1982, IS 2334:2001, IS 3073:1967, IS 7504:1995, IS 3681:1995, IS 4071:1986, IS 18432 (Parts 2 and 3):2023.
- Stays unconfirmed: edition and year of Galyer and Shotbolt (not given in the book).
- Checker with --ncert --render: OK.

## me-metro-u5 (Laser Metrology and Coordinate Measuring Machines), 1 Jan 2027

- New book: 8 chapters, 11 drawings paired with turnable 3D models and 16 more drawings. Every number was computed in code and checked by a second route. No chapter is on hold.
- Packet: one `where` entry (NIT Trichy) lists comparator and surface-texture topics that mostly belong to other units of the subject. The subtopic list itself needed no change.
- Standards confirmed from the BIS lists and the sample pages: IS 15635 (Part 2):2014 = ISO 10360-2:2009, IS 15635 (Part 5):2024 = ISO 10360-5:2020, IS 2063 (Part 2):2016 = ISO 230-2:2014, IS 2063 (Part 3):2023 = ISO 230-3:2020, IS 2063 (Part 4):2023 = ISO 230-4:2022, IS 1878 (Part 1):1993, ISO 1708:1989.
- Not confirmed against a full text: the detailed acceptance-test steps of ISO 10360-2 (only a general sentence is used), ISO 230-2:2014 (only a draft sample was read), IEC 60825-1 beyond class 2 up to 1 mW, newer editions of R. K. Jain's book, the 2023 approval of LIGO-India, the air correction values (computed with the modified Edlén equation of Birch and Downs, 1994; the NIST page that documents it could not be opened), and the suggested numbers of probing points (given as good practice, not as a rule). Machine data in the examples are typical or made up.
- Sites the network refused: NIST, ISO, BIPM, ANSI store, Mitutoyo, Renishaw, Zeiss quality forum, PMC, Law Resource, and the OUP India and Routledge pages.

## me-metro-u5: Fact check, 1 Jan 2027 (Opus 5.6)

- Recomputed: all 65 worked examples and 181 questions. No wrong answer found and no change made to the book.
- Confirmed: the air correction values with an independent modified Edlen calculation; LIGO-India approved in 2023 near Aundha (LIGO Laboratory, 17 April 2023); IS 15635 (Part 2):2014, (Part 5):2024, (Part 12):2023 and (Part 13):2026 on the BIS list; five test lengths and the repeatability range R0 in the sample of ISO 10360-2:2009; the formulas for accuracy, repeatability and reversal in the sample of ISO 230-2:2014; ISO 1708:1989 limits.
- Stays unconfirmed: the suggested numbers of probing points (named in the book as good practice), IEC 60825-1 beyond class 2 up to 1 mW; the two NPL guides could not be opened again from this session.
- Checker with --ncert --render: OK.

## me-metro-u6 (Statistical Quality Control), batch 3, 1 Jan 2027

- Written on Opus 5.6. 9 chapters, 62 worked examples, 107 chapter exercises, mixed set of 5 examples and 12 exercises, 12 question bank questions with full answers, 32 figures, 6 of them with a 3D model. No chapter on hold.
- Packet errors: one `where` list for this unit is a tolerance analysis unit (only process capability fits here), and another is a powder metallurgy and forming list that does not belong. No list covers the statistical quality control topics themselves, so the depth follows the standard textbooks.
- Standards, from the lists of the Bureau of Indian Standards (MSD 3, MSD 2), December 2026: IS 397 (Part 10):2024 = ISO 7870-2:2023 for Shewhart charts, with IS 397 Parts 1 and 2 of 2003 withdrawn; IS 2500 (Part 1):2000 = ISO 2859-1:1999, 2 amendments; IS 10645 series = ISO 22514; IS 10708:2017; IS 4905:2015; IS 12801:1989 and SP 28:1994 withdrawn.
- Not confirmed: the tables of ISO 2859-1:2026 (third edition, January 2026) could not be opened, so the plans follow the 1999 text and the book says so; the 2 amendments of IS 2500 (Part 1) were not read; the exact quality definition in ISO 9000:2026 was not seen (the book gives the sense of the 2015 wording and says so); IS 10708:2017 was seen by title only, its 1985 edition was read.

## me-metro-u6: Fact check, 1 Jan 2027 (Opus 5.6)

- Recomputed: all 67 worked examples and 176 questions; the chart constants for n = 2 to 10 by integration; the normal, Poisson and hypergeometric values, OC and AOQL points. No wrong answer found.
- Fixed: the definition of quality is now quoted from ISO 9000:2026, which keeps the 2015 words; year of Montgomery's 8th edition is 2020. The constants table shows a scroll hint on a phone.
- Confirmed: ISO 2859-1:2026, third edition, January 2026 (first pages); IS 10708:2017 and IS 18901:2024 on the BIS list.
- Stays unconfirmed: the tables of ISO 2859-1:2026 and the two amendments of IS 2500 (Part 1) were not read, and IS 10708:2017 was seen by title only; the book says so. The BIS list of the statistics committee was not opened again.
- Checker with --ncert --render: OK.

## me-metro-u7 (Total Quality Management), 1 Jan 2027

- Written on Opus 5.6. 9 chapters, 24 figures (20 of them also in a narrow phone version), 3 models to turn (drill fixture, insulated bottle, syringe), 60 worked examples, 108 exercises, 12 full question-bank answers.
- Packet data: `out` has an old folder path; `where` lists one course only, "Basics of Metrology", which belongs to unit 1 of this subject, so there is no syllabus list behind this unit.
- Syllabus gaps: FMEA, TPM and OEE, supplier partnership and rating, cost of quality and 5S are common in TQM papers but have no subtopic; they are covered briefly inside the nine chapters. ISO 13485 is unusual in a mechanical TQM unit.
- Editions used: ISO 9000:2026, ISO 9001:2026 (IS/ISO 9001:2026), ISO 13485:2016, IS/ISO 10002:2018, Medical Devices Rules 2017.
- Not confirmed at an official source: the ISO 13485 clause details in the comparison table, the text of the Fifth Schedule of the Medical Devices Rules, and 30 September 2029 as the end of certificates to ISO 9001:2015 (taken from certifiers' pages). No example depends on them.

## me-metro-u7: Fact check, 1 Jan 2027 (Opus 5.6)

- Recomputed: all 60 worked examples and 166 questions, with the networks, houses of quality, loss functions and sigma table. No wrong final result.
- Fixed: the normal table gives z = 2.93 for 0.99833, not 2.94, so the sigma level after the change is 4.43 (rounded answer 4.4 is the same); "Two theories are asked most often" had no source; the link to the Medical Devices Rules now goes to the copy of CDSCO that was read.
- Confirmed: clause titles of ISO 13485:2016 used in the comparison (contents pages) and its review in 2025; definitions in ISO 9000:2026; 31 March 2028 and 30 September 2029 (LRQA and an auditor training body); risk classes, licensing authorities and the Fifth Schedule as quality system in rules 3, 4 and 8 of the Medical Devices Rules; IA9100:2026 (December 2026); IS/ISO 9001:2026 on the BIS list; BHEL Hyderabad and QCFI 1982.
- Stays unconfirmed: the text of the Fifth Schedule itself was not read; the sites with the PDSA history, the 14 points and the 85 % OEE figure could not be opened again from this session.
- Checker with --ncert --render: OK.

## me-power-u1 (Thermal Power Plants and Steam Cycles), first unit of Power Plant Engineering, 1 Jan 2027

- Packet audit, whole subject: one university's entries come from a Thermal Power Plant Instrumentation course although its Power Plant Engineering course is in `course_names`; `main_course_at` names a third university whose syllabus is not in `syllabi_compared`; "Importance of instrumentation in power generation" and "building blocks" are in the topic lists but have no subtopic (covered in the survey and layout chapters); the unit 1 lists include combined cycle, cogeneration, sub- and supercritical boilers, boiler types, circulation and fluidised beds, which belong to other units; the unit 2 list of one university holds boiler control topics that belong to unit 6; fuel cells are listed under unit 4 by one university but placed in unit 5; "Plant auxiliaries" is taught at one university but has no `advanced` tag; `usual_sem` is empty; the packet's `out` is a 03_Books path.
- Steam properties computed with IAPWS-IF97. Every worked example and exercise recomputed in Python.
- Not confirmed: nine of the 12 source links could not be tested from the writing environment (network settings): Ministry of Power, Central Electricity Authority (3), e-Gazette, electricity regulator's site (2), chimney height rule, Power magazine. The energy auditors' cooling tower chapter returned "not found", so it is named without a link. The 68 t wagon load is assumed; the split of auxiliary power and the feed-line and draught pressures are typical values, marked so; freight and line costs in the site example are given data.
- Figures are drawn 400 units wide so they fit a 390 px phone; two-part figures stand side by side on a wide screen.

## me-power-u1 (Thermal Power Plants and Steam Cycles), Fact check, 1 Jan 2027

- Checked: all 44 worked examples and 81 questions; every numerical answer recomputed in Python from the question's numbers. Formulas, limits and standards checked against opened sources.
- Fixed: precipitator lanes rounded up (141 and 193, not 140 and 192), with the gas speeds; bag filter fan power 1315 kW; three products printed with too few digits; condenser pressure added to the 47.9% cycle; load factor of coal stations "about 65%" in 2025-26; water figure of 2.5 m³/MWh called a target, because the legal limit for new plants is 3.0; design heat rates called typical values.
- Sources: the nine links that did not open are replaced by pages that were opened, and the cooling tower chapter now has a working link.
- Not confirmed: the design heat rates and the exact 2025-26 load factor of coal stations alone (65.2% found for all thermal stations). 65.6% stays as given data in examples.
- Checker (`--ncert --render`): OK.

## me-power-u2 (Steam Boilers and Steam Turbines), 1 Jan 2027

- Packet: one `where` list for this unit belongs to a plant instrumentation course (burner management, combustion control, air/fuel ratio of fluidised beds, cyclone furnaces), so it fits this subject only partly. The turbine topics come from one list only. `usual_sem` is empty, so the book shows no semester.
- Steam and water values are computed from IAPWS-IF97. Every example is computed in Python.
- Checked on BIS lists: IS 8753:2024 and IS 13979:2025 (boiler testing).
- Not confirmed, and so not quoted as a rule: Indian Electricity Grid Code 2023 figures, Central Electricity Authority construction rules, NFPA 85 purge figures (the example says "assume that the rule book asks"). Typical ranges (gas speeds, excess air, droop) are common textbook values without an opened source.
- Question kinds come from the syllabus topics and judgement, not from a count of exam papers.

## me-power-u2 (Steam Boilers and Steam Turbines), Fact check, 1 Jan 2027

- Checked: all 57 worked examples and 104 questions; every numerical answer recomputed in Python. Khargone, Parsons, Benson and Philo dates and data confirmed.
- Fixed: no wrong answer found. A double full stop, and a sentence about what "most syllabi" stress that had no source.
- Not confirmed: typical ranges (gas speeds, excess air, droop) have no single opened source; the book calls them typical.
- Checker (`--ncert --render`): OK.

## me-power-u3 (Diesel, Gas Turbine and Combined Cycles)

- 6 chapters in packet order, 27 figures (21 drawings, each with its own phone version, and 6 drawings with a 3D model). Every number is computed; steam data are IAPWS-IF97.
- Packet: the old `out` path in the packet file is from the 03_Books layout; the queue path was used. The Anna Univ `where` entry is an instrumentation course (CIC342) that hardly covers diesel plants. The NIT entry has an empty title. `usual_sem` is empty, so the book has no semester chip.
- Syllabus gaps: none of weight. Gas turbine testing is not in the packet and is only touched through correction factors. IGCC and the air standard cycles sit inside the chapters that own them.
- Not confirmed and left out: ISO 3046-1 reference values, ISO 15550, CPCB numeric limits, editions of El-Wakil, Horlock and Kehlhofer.

## me-power-u3 (Diesel, Gas Turbine and Combined Cycles), Fact check, 1 Jan 2027

- Checked: all 58 worked examples and 91 questions; every numerical answer recomputed in Python.
- Fixed: loss at 1000 m altitude 11.3 %; regenerator limit at pressure ratio 12.8; best-work pressure ratios 11 and 18; heat rate change for a 10 K hotter inlet −0.3 %; cogeneration rule of 45 % dated 2009; three sentences about examiners and syllabi without a source; outline of 710 figure labels, where a piece of template code had been left in the style.
- Sources: links that did not open are replaced by pages that were opened.
- Not confirmed: ISO 8528-1 and ISO 3977-2 full texts (title, edition and ratings only); later editions of the cogeneration rule.
- Checker (`--ncert --render`): OK.

## me-power-u4 (Hydro-Electric and Nuclear Power Plants), new book, 1 Jan 2027

- Packet: `where` lists "Fuel cells" in one entry, which belongs to the renewable power unit; another entry comes from an instrumentation overview course and does not describe this unit; `usual_sem` is empty; `out` still has the old 03_Books path.
- Cross sections (0.025 eV) are the IAEA 2017 standards values: U-233 533/44.9/2.49, U-235 587/99.5/2.42, Pu-239 752/270/2.88. Turbine ranges follow IS 12837, draft tube proportions IS 5496.
- Left out because not confirmed: AERB exclusion zone distances. Usual textbook values, not traced to one source: draft tube efficiencies, 8.5 kg natural uranium per kg of PWR fuel, coal plant comparison figures. PFBR and Rajasthan 8 are described only as critical. The NRC and AERB links could not be opened by direct download.
- Figures: 9 drawing and 3D model pairs, 12 drawn figures; each of the 12 also has a narrow version for phones (stacked panels or a redrawn graph), and print uses the wide one.

## me-power-u4 (Hydro-Electric and Nuclear Power Plants), Fact check, 1 Jan 2027

- Checked: all 55 worked examples and 114 questions; every numerical answer recomputed in Python. IS 12800 Parts 1 and 3, IS 12837, IS 5496 and IS 4410 Part 10 values compared with the opened standards.
- Fixed: Kaplan example takes 52 poles and 115.4 rpm (26 pairs, the nearest lower speed with an even number of pairs), and the exercise that uses it: specific speed 651, σ 0.817, setting −3.17 m; water power check 87 209; world reactor figures rounded (413 reactors, about 376 GWe) and the capacity factor example set on rounded values, 78.9 %.
- Sources: NRC, AERB and IAEA links did not open and are replaced by pages that were opened.
- Not confirmed: world nuclear energy made in 2025 and the number of reactors being built (sources differ); cross sections at the IAEA source itself; draft tube efficiencies, 8.5 kg of natural uranium per kg of fuel.
- Checker (`--ncert --render`): OK.

## me-power-u5 (Renewable Power and Plant Economics), 1 Jan 2027

- 4 chapters, 24 figures (5 of them 3D models: trough, tower, four wind rotors, nacelle, PEM cell and stack), 41 worked examples, 79 exercises, 14 question bank answers written in full. Every kind of question marked often has an example.
- Packet: one `where` entry is a thermal plant instrumentation course; its topics mostly belong to other books of the subject. Neither `where` list names fuel cells, although the packet has a chapter on them. The packet's `out` still has the old 03_Books path; the book is at the queue.json path.
- Not confirmed, so left out: the 85 % availability norm and the heat rate norms of the 2024 tariff regulations (the regulator's site was blocked). Collector ranges such as the concentration ratio of a dish are typical textbook values. Prices in the economics examples are made up, and the book says so.
- Source links not reopened in the last check: solarpaces.nrel.gov, energy.gov and osti.gov (blocked by the network) and the Wikipedia page on Betz's law (rate limit).

## me-power-u5 (Renewable Power and Plant Economics), Fact check, 1 Jan 2027

- Checked: all 41 worked examples and 79 questions; every numerical answer recomputed in Python.
- Fixed: no wrong answer found. The check of the trough plant example now uses arithmetic, because the mirror area and energy of the Godawari plant could not be confirmed.
- Sources: NREL, US Department of Energy and OSTI links did not open and are replaced by pages that were opened; links added for the wind potential and the cost figures.
- Not confirmed: final text of the 2024 tariff regulations (70:30 and 15.5 %; the draft gives 15.5 %); grid factor 0.710 for 2024-25 at the authority's own site.
- Print repair: the print copies of the flat drawings had lost their arrowheads, because the copied markers kept the ids of the hidden original. Each copy now gets its own ids (same line as in mm-phys-u6). Seen in print media: arrowheads back.
- Checker (`--ncert --render`): OK.

## me-power-u6 (Power Plant Instrumentation and Control), 1 Jan 2027

- Packet: no errors found. `where` is empty and there is no usual semester, so the header has no semester chip. All 8 subtopics written; no chapter on hold.
- Book: 8 chapters, 71 worked examples (5 mixed), 116 exercises (12 mixed), 12 long questions; 30 figures, 11 of them a drawing beside a 3D model.
- Not confirmed at the original source: NFPA 85 was not opened (five air changes and five minutes from a POWER magazine article; 25 % minimum purge air flow from secondary pages only). The full texts of ISO 5167 and ISO 20816-2 were not read (only the public sample of ISO 20816-2), so no vibration zone limits are quoted. The October 2020 change of the NOx limit for older units was not opened, so limits for older units are not quoted. The acid dew point formula (Verhoff and Banchero) and the type K thermocouple values are standard data, not taken from an opened page.
- Level and vibration trip values in the examples are assumed and marked so in the text.

## me-power-u6 (Power Plant Instrumentation and Control), Fact check, 1 Jan 2027

- Checked: all 71 worked examples and 116 questions; every numerical answer recomputed in Python. The construction standards of 2022 were compared with the gazette text.
- Fixed: roundings in the chimney draft, steam moisture and drum level examples (436 mm, 86 mm too high).
- Sources: the purge rule (25 % air flow, five volume changes, five minutes) is confirmed by FM data sheet 6-2, which replaces the link that did not open.
- Not confirmed: NFPA 85 itself, the full texts of ISO 5167 and ISO 20816-2, and the source of the acid dew point formula.
- Checker (`--ncert --render`): OK.

## au-chassis-u1 (Vehicle Layout, Frames and Axles), new book and packet audit of the subject, 1 Jan 2027

- Unit 1: the Anna list is its own unit 3 "Rear Axle and Tyres": it has no layouts or frames, brings wheel and tyre topics that belong to unit 6, and carries residue ("Page 89", "Full" and "Floating" split). The SRM list has lab text merged in; its multi-link rear axles and roll cage have no subtopic. The NITT entry "Comfort and Safety Automobiles" is garbled. The Manipal list stops at "layout of an automobile with" and is tagged for topics it does not show. The packet's `out` path is the old 03_Books path.
- Unit 2: Anna and Manipal are tagged but missing from `where`. Unit 3: Manipal is tagged but missing.
- Unit 4: slip angle, over- and understeer, wheel wobble, centre point steering and turning radius have no subtopic. Manipal is tagged on "Ackermann and Davis" but lists only Ackermann.
- Unit 5: electronically controlled air suspension is not named. Unit 6: EBD, ESP, TCS, parking and engine brakes and power-assisted brakes are not named.
- Checked on a source that opens: axle limits S.O. 3467(E), 2018 and vehicle dimensions G.S.R. 414(E), 2020 (PIB press notes); categories M and N, IS 14272:2011 (archive.org); platforms (Wikipedia).
- Left out because no source that opens confirms it: the legal 60% limit on rear overhang (in the book it is a design value given in the question), the legal width and rigid-truck length, the rule on automatic control of lift axles, and maker data for one truck frame and one 6 x 2 model. IS 5986:2017 is named from a search result, not read.

## au-chassis-u1 (Vehicle Layout, Frames and Axles): Fact check, 1 Jan 2027

- Checked: every worked example, exercise answer and long answer, 320 printed calculation steps, computed again in Python or by hand; numbers in the figures against the text; definitions, formulas and standards; symbols and values against the other five books of the subject.
- Fixed: the rear-drive hill rule (tan θ larger than μ itself); one shear step (8.993 × 4.2, −23.67); 2 × 11 039 = 22 078 N m in two places; the lift-axle example (a bare "less than" sign, and 17.69 t now compared with the 21 t tandem limit); the effect of raising a pusher axle (front heavier) and a tag axle (front lighter); MQB dated 2012, first under the Audi A3; the front axle share of a loaded and an empty truck; the load case for the axle beam (hard braking or a heavy bump).
- Confirmed: axle loads S.O. 3467(E) and dimensions G.S.R. 414(E) (Press Information Bureau), IS 5986:2017 (title).
- Still not confirmed: a legal limit of 60% on rear overhang (the book uses it only as a design value given in the question). Ranges called typical are general textbook values.
- Checker with --ncert --render: OK. No chapter on hold.

## au-chassis-u2 (Clutch, Gearbox and Automatic Transmission), 1 Jan 2027

- Packet: no errors found. Nine subtopics, two syllabi in `where`; the old `out` path in the packet was ignored.
- 37 figures, 10 of them with a 3D model beside the drawing. The checker counts every drawing (74): each of the 27 wide figures has a second, 340 px drawing for phones.
- Not confirmed: editions of Kirpal Singh Vol. 1 and Bhandari (listed without edition); text of IS 3649:2018 (seen only in the BIS listing); "stage" and "phase" against SAE J641 (only its title is open).
- Powerglide tooth numbers are assumed to give the published low ratio of 1.82; the book says so.

## au-chassis-u2 (Clutch, Gearbox and Automatic Transmission): Fact check, 1 Jan 2027

- Checked: every worked example, exercise answer and long answer, 353 printed calculation steps, computed again in Python or by hand; numbers in the figures against the text; definitions, formulas and standards; symbols and values against the other five books of the subject.
- Fixed: the brake band example (e^0.6702 = 1.9546, T₂ = 4310 N, T₁ = 8424 N); the CVT loss in the comparison table (belt slip, high-pressure oil pump). Editions added: Kirpal Singh Volume 1, 14th; Bhandari, 5th. Author order of The Motor Vehicle as on the 13th edition.
- Confirmed: title of IS 3649:2018 on the BIS TED 2 list.
- Still not confirmed: the text of IS 3649:2018, and "stage" and "phase" against the text of SAE J641. The Powerglide tooth numbers are assumed, and the book says so.
- Checker with --ncert --render: OK. No chapter on hold.

## au-chassis-u3 (Driveline, Final Drive and Differential), 1 Jan 2027

- 8 chapters, 56 chapter examples and 112 exercises, 5 mixed examples and 11 mixed exercises, 14 long questions with full answers, 27 figures, 14 models that can be turned (each beside a matching drawing).
- Packet: no errors found. Side thrust, radius rods, stabilizers, multi-axled vehicles, differential housings, limited slip differential and the workshop questions (dismantling, finding the ratio) have no subtopic of their own in the packet; they are taught in the nearest chapter.
- Gear teeth of the spiral bevel, hypoid, worm and differential models are computed as meshing surfaces (10/41 teeth, hypoid offset, 4-start worm with 31 teeth).
- Checked at a source: balance grades G 16 and G 40 (ISO 21940-11), ISO 23509:2016, IS 1118:2019, ball and tripod joint angles and plunge, Spicer angle rules for truck shafts, torque bias ratio 2.5 to 6, two-speed axle locking, history of the Hotchkiss drive (1905) and of the differential (Pecqueur, 1827).
- Not checked at a source: backlash of 0.1 to 0.2 mm as typical for cars; final ratios below 2.5 in some new highway trucks; usual ranges of final drive ratios (3 to 5 in cars, about 7 as the limit of one pair).

## au-chassis-u3 (Driveline, Final Drive and Differential): Fact check, 1 Jan 2027

- Checked: every worked example, exercise answer and long answer, 291 printed calculation steps, computed again in Python or by hand; numbers in the figures against the text; definitions, formulas and standards; symbols and values against the other five books of the subject.
- No wrong number or definition found. Changed: edition of Kirpal Singh Volume 1 (14th) added.
- Confirmed: the Hotchkiss drive of 1905.
- Still not confirmed: backlash of 0.1 to 0.2 mm, final ratios below 2.5 in some new trucks and the usual ranges of ratios; all stand as typical values.
- Checker with --ncert --render: OK. No chapter on hold.

## au-chassis-u4 (Steering Systems and Wheel Geometry), 1 Jan 2027

- 8 chapters, 29 figures (12 of them a drawing beside a 3D model that can be turned), 51 chapter examples and 5 mixed ones, 12 long questions with full answers. Every number was computed in Python first.
- Read at the source: IS 12222:2011 and IS 11948:2010 (archive.org), IS 9435:2004, IS 12159:2007, rule 98 of the Central Motor Vehicles Rules 1989 as amended by G.S.R. 1463(E) of 27 Nov 2017. Editions in force checked on the BIS TED 4 list, 1 Jan 2027.
- Not confirmed: the two amendments each of IS 11948 and IS 12222 and the text of IS 12159:2018 were not read, and the book says so. Left out for want of a source: a formula for parking torque and the fuel saved by EPS.
- Packet: no wrong entry found. `out` in the packet names an old 03_Books path. Rule 98(2) of the CMVR names IS 12222 in the rule on steering gears, although that standard is about the turning circle.
- No chapter on hold.

## au-chassis-u4 (Steering Systems and Wheel Geometry): Fact check, 1 Jan 2027

- Checked: every worked example, exercise answer and long answer, 356 printed calculation steps, computed again in Python or by hand; numbers in the figures against the text; definitions, formulas and standards; symbols and values against the other five books of the subject.
- Fixed: the bus rule of IS 12222:2011 (a single-deck bus for more than 22 passengers and wider than 2.3 m must stay inside a ring 7.2 m wide, 12.5 m and 5.3 m radius, in place of the general rule). Author order of The Motor Vehicle as on the 13th edition.
- Confirmed: IS 12222:2011, IS 11948:2010, IS 12159:2018, IS 14269:2024, IS 9435:2004 and CMVR rule 98.
- Still not confirmed: the amendments of IS 11948 and IS 12222 and the text of IS 12159:2018, as the book says.
- Checker with --ncert --render: OK. No chapter on hold.

## au-chassis-u5 (Suspension Systems), 1 Jan 2027

- Packet: no error found. All eight subtopics are in the book, in the packet's order. The packet's `out` still gives the old `03_Books/...` path; the book follows queue.json.
- Book: 8 chapters, 38 figures (15 of them pairs of a technical drawing and a matching 3D model), 65 worked examples, 122 exercises with answers, 13 long questions with full answers. Every number was computed in Python.
- No chapter on hold.
- Standards named, with the titles and years checked: IS 1135:2018, IS 15453:2004, IS 7001:2017, IS 3431:1982, IS 7906 (Part 1):1997, ISO 2631-1:1997 (IS 13276 (Part 1):2000). Axle load rule for pneumatic suspension (1 tonne more on an axle): Press Information Bureau, 18 July 2018.
- Not confirmed: the text of IS 1135:2018 and IS 15453:2004 could not be read (only titles and dates; for IS 1135 the 1995 text was read). The band of 4 to 12 Hz for vertical shaking is worded as a general range, without a standard, because no source that gives it could be opened. Usual ranges (damping ratio 0.2 to 0.4 and nitrogen at 20 to 30 bar) are general textbook values. The damper curve is an example shape, and the text says so.

## au-chassis-u5 (Suspension Systems): Fact check, 1 Jan 2027

- Checked: every worked example, exercise answer and long answer, 337 printed calculation steps, computed again in Python or by hand; numbers in the figures against the text; definitions, formulas and standards; symbols and values against the other five books of the subject.
- Fixed: the coil spring design (rate 21.87 N/mm, deflection 229 mm in both lines); the anti-roll bar stress (0.2856 rad, 224 N/mm² in both lines); the damper coefficient 3375 N s/m; the text description of the frequency graph (1.37 to 1.21 Hz); a remark that 766 N/mm² at rest is too close to the 800 N/mm² limit for a real spring; title of IS 7001:2017; Kirpal Singh Volume 1, 14th edition.
- Confirmed: IS 1135:2018, IS 15453:2004, IS 7001:2017 and IS 7906 (Part 1):1997 on the BIS lists; title of IS 3431:1982. The graphs of the quarter-car model and of camber change were computed again and match.
- Still not confirmed: the text of IS 1135:2018 and IS 15453:2004; the band of 4 to 12 Hz, the damping ratio of 0.2 to 0.4 and nitrogen at 20 to 30 bar stand as general values.
- Checker with --ncert --render: OK. No chapter on hold.

## au-chassis-u6 (Brakes, Wheels and Tyres), 1 Jan 2027

- Packet: the third `where` entry (Automobile Engineering) has an empty title, and its list mixes steering, wheel alignment and suspension topics with brakes; those belong to the steering and suspension units and were only cross-referenced. Packet `out` is the old 03_Books path; the book follows queue.json.
- Syllabus names covered inside the nine chapters: single and double cam, radial mounted calipers, cross-drilled and slotted discs, air-assisted hydraulic brakes, bleeding, EBD, TCS, ESP, regenerative braking, balancing and alignment.
- Checked: CMVR 1989 rule 94 (tread 1.6 mm; 0.8 mm for two- and three-wheelers) and the BIS lists of TED 4 and TED 7 for the editions named; FMVSS 116 boiling points; NASA TN D-2056 (hydroplaning); NHTSA DOT HS 811 182; PIB release of July 2020 (TPMS and spare wheel).
- Not confirmed at an official source: the 1 April 2019 date of the Indian ABS rule for cars (press only); the stopping distances of CMVR rule 96 for cars, so the book does not quote them; the Type-0 table of UN R13-H, also not quoted; the table of CMVR rule 95 (rolling resistance, wet grip, sound) was read only in part; retread curing temperatures come from one trade journal (1996); Kirpal Singh's Automobile Engineering, Vol. 1, was only weakly confirmed, so it is listed without an edition.

## au-chassis-u6 (Brakes, Wheels and Tyres): Fact check, 1 Jan 2027

- Checked: every worked example, exercise answer and long answer, 309 printed calculation steps, computed again in Python or by hand; numbers in the figures against the text; definitions, formulas and standards; symbols and values against the other five books of the subject.
- Fixed: one rounding in the hot tyre pressure answer (920.2, result 819 kPa unchanged); retread curing temperatures (hot 140 to 160 °C, cold 100 to 125 °C, after a patent and the trade journal); Kirpal Singh Volume 1, 14th edition.
- Confirmed: the standards named for brakes, wheels and tyres on the BIS TED 4 and TED 7 lists; CMVR rule 96 for tractors (10 m from 25 km/h); ABS on all new cars from 1 April 2019 and ABS or CBS on two-wheelers (press report of that date).
- Still not confirmed: the official text of the ABS notification (site not reachable); the table of CMVR rule 95 was read only in part. UN R13-H and the car stopping distances of rule 96 are not quoted.
- Checker with --ncert --render: OK. No chapter on hold.

## au-vd-u1 · Vehicle Dynamics · Foundations: Vehicle Modelling and Coordinates (batch 3 core, first unit of its subject)

- 6 chapters, 19 figures (6 with a 3D model), 46 examples and 85 exercises; checker OK with --ncert --render. No chapter on hold. ISO 8855:2011 axes (x forward, y left, z up) throughout, with the older SAE style shown beside them.
- Not confirmed at a source: Olley's test cars with movable weights; the details of the older SAE z-down convention (only the listing of SAE J670, June 2022, was seen, not the text); the amendment to IS 9435 was not read.
- Packet data for the subject: au-vd-u2 to au-vd-u6 have no `where` lists; only au-vd-u1 has them. `out` in all six packets still points to the old 03_Books folder; queue.json has the right path.
- Packet data for this unit: the `srm` entry is that course's second unit (longitudinal and vertical dynamics), the `nitk` entry lists the whole course, and `nitt` is in `taught_at` but has no `where` entry.

## Fact check: au-vd-u1, 1 Jan 2027

- Recomputed in Python from the questions' own numbers: 229 values (examples, exercises, long answers, figure labels). No errors; the book is unchanged.
- Confirmed: ISO 8855:2011 (axes, intermediate axes; harmonised with SAE J670 of January 2008), SAE J670 edition June 2022, IS 9435:2004 (reaffirmed March 2025) and IS 9211:2003 (reaffirmed May 2024, kerb weight with 90 percent fuel), NATRAX 11.3 km (29 June 2021), vehicle data of the Swift, Nexon and Ace, titles and years of the papers of Becker, Olley (1946), Riekert, Segel, Bekker, Crolla and Bakker.
- Confirmed from the old "not confirmed" list: Olley's test car with movable weights (the "K² rig", a changed Cadillac; macsmotorcitygarage.com).
- Stays unconfirmed: the text of the older SAE z-down standard; the one amendment to IS 9435.

## au-vd-u2 (Tyre Mechanics), 1 Jan 2027

- New book: 9 chapters, 26 figures (9 with a 3D model), 61 worked examples, 127 exercises, 13 question bank questions. Checker OK with --ncert --render. No chapter on hold.
- Not confirmed: the limits in AIS-142 and the text of AIS-154 were not read (the book gives the UN R117 limits and only names the two Indian standards). The temperature factor of ISO 28580 (K = 0.008) is question data, not a quotation; a search result showed an ISO 28580:2026 that was not opened, and the book cites IS/ISO 28580:2018.
- Links not opened in the final test: Wiley, MDPI and energy.gov (blocked by the network settings) and NASA (no response).
- Assumed values, and the book says so: diesel at Rs 92 a litre and the power-law exponents. The data of the 205/55 R16 tyre used all through are typical values, not those of one product.
- Packet note: some `where` topic lists describe a whole course or mix in topics of other units (steering geometry, for example). These were left to their own units.
- The self-aligning torque chapter has 4 examples, the minimum, because it is tagged advanced.

## Fact check: au-vd-u2, 1 Jan 2027

- Recomputed in Python: 235 values. No wrong answers.
- Fixed: the dates of the Indian tyre rule. G.S.R. 453(E) of 20 June 2023 replaced "new designs from 1 October 2022" by 1 January 2024 (rolling resistance, wet grip) and 1 October 2024 (rolling noise), for new and existing designs.
- Fixed: fuel saving by tyre pressure now from fueleconomy.gov (the energy.gov page is refused by the network). Ranges made equal with au-vd-u5: cornering stiffness 30 to 120 kN/rad, pneumatic trail 15 to 40 mm, relaxation length 0.3 to 0.7 m.
- Sources: links refused by the network (Wiley, MDPI, energy.gov) replaced; ISO 28580:2026 named beside IS/ISO 28580:2018, which is still the Indian edition.
- Confirmed: IS 15633:2022 (two amendments), IS 15636:2022, belt modes 51, 54, 73 and 85 Hz (Massaro and others 2023), NASA TN D-2056, rule changes of July 2020 and June 2022.
- Stays unconfirmed: the limit tables in AIS-142 (the book gives UN R117), the text of AIS-154, the constants of the vertical stiffness formula at the original paper (only its abstract page opened).

## au-vd-u3 (Longitudinal Dynamics and Braking), 1 Jan 2027

- Packet: no errors found. Nine subtopics, nine chapters, in the packet's order.
- One book car (1200 kg, L = 2.5 m, h = 0.55 m, 62 kW) runs through all chapters. Its engine curve is made up and the book says so. All numbers computed in Python and checked by a second route.
- Brake test limits are quoted from IS 11852 Part 3:2001 and Part 9:2003, and the book marks them so. The text of the newer IS 11852:2019 and IS 15986:2015 could not be opened: compare the limits when it is available.
- Left out because no official text could be opened: the superelevation and side friction limits of the IRC codes (used only as given values), the adhesion curves of UN R13-H, the table of CMVR rule 96, the dates of the ABS notifications.
- Stopping distances on a slope neglect the slope during the short build-up of the brakes (stated in the book; the error is below 1.5 %).

## Fact check: au-vd-u3, 1 Jan 2027

- Recomputed in Python: 329 values.
- Fixed: 0 to 100 km/h time of the book car 13.9 s, not 14.6 s. The old step-by-step calculation limited the engine force in first gear before the inertia of the engine was taken off, which did not agree with the acceleration figure. The speed-time curve, its marker and labels were drawn again; two gear changes, not three.
- Fixed: best speed on a 4 percent climb 150 km/h (not 152); the tipping speed of 61 km/h on R = 50 m now says "the same superelevation"; label 0.622 in the 1/a figure; figure description of the wet slip curve (12 percent, 0.34).
- Confirmed: titles and years of IS 11852:2019, IS 15986:2015, IS 14664:2010, IS 13988:2014, IS 14785:2000 (BIS list of committee TED 4, 1 Jan 2027); limits in IS 11852 Part 3:2001 and Part 9:2003; K = 1.035 in IS 14785; axle loads of July 2018 (PIB).
- Stays unconfirmed: the limits in IS 11852:2019 and IS 15986:2015 (texts not open; the book says that its table is from the older edition). Revisions of IS 14785 and IS 14664 are finalized drafts.

## au-vd-u4 (Vibrations and Vertical Ride Dynamics), new book, 1 Jan 2027

- Nine chapters as in the packet; 11 drawings with a 3D model beside each, 27 computed graphs and diagrams, one unit map. Nothing on hold.
- Packet data: the SRM row is a mixed unit ("Longitudinal Dynamics and Vertical Dynamics"); the NITK row is a description of the whole course; the NITT row has no unit title; Manipal is named in main_course_at but has no `where` row; the packet's `out` is an old 03_Books path (queue.json was followed).
- Dunkerley, Rayleigh and Holzer are credited to NITT, but its topic list does not name them.
- Roll centre and roll axis are listed here by one syllabus but belong to the lateral dynamics unit: only the basics are given, with a cross-reference.
- Asked by one syllabus without a subtopic of their own: random vibration and road roughness, rms acceleration, suspension bushes, suspension travel and road holding. They are covered in the human response, car model and suspension chapters.
- Standards checked: IS 13276 (Part 1):2000 = ISO 2631-1:1997 (weightings, comfort scale, crest factor 9); a new ISO 2631-1 was in final ballot in December 2026, not published; IS/ISO 8608:2016; Directive 2002/44/EC Article 3 (0.5 and 1.15 m/s²).
- Typical values without a single source: isolator frequency ranges, rebound to bump ratio of 2 to 3, monotube gas at 20 to 30 bar, some tens of watts for a semi-active damper.
- The `<title>` holds "Unit 4" only because the checker asks for it.
- Source links that the network refused on 1 Jan 2027 (one click each to test): iso.org, legislation.gov.uk, link.springer.com, stacks.cdc.gov, millikenresearch.com, ingveh.ulg.ac.be, patents.google.com, acs.psu.edu. archive.org and Wikipedia opened.

## Fact check: au-vd-u4, 1 Jan 2027

- Recomputed in Python: about 180 values. No wrong answers.
- Fixed: W_k at 1.25 and 16 Hz is 0.484 and 0.768 in Table 3 of IS 13276 (Part 1):2000 (the book had 0.485 and 0.769 from the filter formula); the steps of two examples and one exercise changed in the last digit, the answers did not. Body resonance 4 to 6 Hz and 7 to 15 Hz, as in the source that could be read. Figure description: wheel hop near 12 Hz.
- The eight source links that did not open: Directive 2002/44/EC now from EUR-Lex; seated body, Olley, Janeway and Frahm from other sources that were read; the ISO status page, the Springer paper and the absorber animation taken out.
- Confirmed: comfort scale, crest factor 9, k factors, eVDV; 0.5 and 1.15 m/s²; ISO 8608:2016; Karnopp 1974; Active Body Control 1999; monotube gas about 18 to 25 bar in one trade source, which fits the "some 20 to 30 bar" of the book.
- Stays typical values without one source: isolator ranges, rebound to bump ratio 2 to 3, some tens of watts for a semi-active damper. ISO 2631-1 is being revised (final draft at the end of 2026).

## au-vd-u5 (Lateral Dynamics and Handling), 1 Jan 2027

- New book: 9 chapters, 64 chapter examples and 5 mixed, 130 exercises and 14 mixed, 33 figures (12 of them drawing and 3D model side by side). The 21 single figures have a second, narrow drawing for phones; print and desktop use the wide one. All numbers computed in Python for one car (1500 kg, a 1.20 m, b 1.50 m, C_f 80 and C_r 90 kN/rad per axle).
- Packet notes: one list calls IS 12222 and IS 11948 "homologation for steering system"; they are about turning circle and manoeuvrability, and steering effort. The same list holds shock absorber, quarter-car and LQR topics that belong to the ride unit. One list is the description of the whole course. Another includes the vertical dynamics models of the ride unit. `out` has the old 03_Books path.
- Not confirmed at the source: the year of IS 17128 (Part 3), so the book gives none; ISO 13674-1:2023 and ISO 4138:2021 were seen in listings only; the text of IS 11948:2010 could not be opened; that the maker stopped the sales after the 1997 elk test (standard ESP is confirmed); typical ranges (steering ratio 12 to 20, tyre cornering stiffness 30 to 100 kN/rad, relaxation length 0.3 to 0.7 m, K 1 to 4 degrees per g, weave test near 0.2 Hz) are general engineering values.
- ISO 3888-2:2011 was withdrawn and replaced by ISO 3888-2:2025; the book uses the new edition.

## Fact check: au-vd-u5, 1 Jan 2027

- Recomputed in Python: 454 values.
- Fixed: natural frequency of the overloaded car 0.62 Hz (not 0.63) in the table and the long answer; error of the 18 degree linkage "about 0.4 degrees" (largest 0.42); figure description 31.1 degrees.
- Fixed: year of IS 17128 (Part 3) is 2021; Part 5:2026 added. After the 1997 elk test the maker stopped the production until February 1998 (confirmed). Cornering stiffness range 30 to 120 kN/rad, as in au-vd-u2.
- Confirmed: IS 12222:2011, IS 11948:2010, IS 12159:2018 (BIS list), ISO 3888-2:2025, ISO 13674-1:2023, sine with dwell limits (35 and 20 percent), rollover thresholds of cars and light trucks.
- Stays unconfirmed: text of IS 11948:2010; the 95 percent share of tripped rollovers and the truck rollover table were not read again (sites refused by the network); typical ranges (steering ratio 12 to 20, K 1 to 4 degrees per g, weave test near 0.2 Hz).

## au-vd-u6 (Vehicle Aerodynamics and Dynamic Control), 1 Jan 2027

- New book: 8 chapters, 31 figures (8 with a 3D model beside the drawing), 47 worked examples and 5 mixed, 107 exercises and 11 mixed, 13 bank questions with full answers. Checker with --ncert --render: OK. No chapter on hold.
- Packet errors: `out` says 03_Books/… while queue.json says books/…; one syllabus list mixes lab practices and case study items with the theory; "origin offered and moments" is a garble of "origin of forces and moments"; one list puts rolling resistance factors and central tyre inflation here, though they belong to Tyre Mechanics (both are covered briefly in this book).
- Question kinds come from the packet's topic lists and standard exercises: no open exam papers for this unit were found.
- Not confirmed at the original source: the blockage correction of a quarter of the area ratio (seen only in a search title of the wind tunnel handbook; the book calls it a simple estimate); SAE 840300 (Ahmed body), abstract seen in search results only; SAE J1594 on where the axes start, text not seen; ISO 20270, ISO 21448 and ISO 26262 named from knowledge in "Beyond the syllabus" boxes; the Indian rules for trucks, vehicle sound alerts (AVAS) and the Level 2 driver assistance draft read on news and compliance sites, not in the Gazette.

## Fact check: au-vd-u6, 1 Jan 2027

- Recomputed in Python: 330 values. No wrong answers.
- Fixed: SAE J3016 has a new edition of September 2026 (six levels kept); the caption of the ABS stop now gives the smallest brake torque (520 N m) without which 35.1 m cannot be found again; the caption of the friction curves says why its dry peak is above the 0.85 of the other books.
- Confirmed in the Gazette: vehicle sound alerts, G.S.R. 07(E) of 2 January 2026 (AIS-173, 1 October 2026 and 2027); emergency braking, lane departure, drowsiness and blind spot systems with their dates, G.S.R. 834(E). Links changed to the Gazette. Also confirmed: 40 CFR 1066.310, FMVSS 126 limits, ISO 15622:2018 time gaps, friction curve constants, 2.6 percent drag per foot of gap.
- Stays unconfirmed: the blockage estimate of a quarter of the area ratio (the book calls it a simple estimate); text of the correction G.S.R. 862(E); drag values of the Ahmed body at the original paper (link taken out, title kept); SAE J1594; ISO 20270, 21448 and 26262 are only named. ISO 15622 is being revised (draft of May 2026).

## au-design-u1 (Design of Helical and Leaf Springs), written 1 Jan 2027

- First unit of the subject, so the packet data of the whole subject was checked.
- Unit 1: the two leaf-spring subtopics are credited to one syllabus whose topic list has no leaf springs (its `where` title is "Design of Helical Springs"). `taught_at` lists three universities, but only one syllabus was compared, and the first has no course name.
- Unit 2: the course list includes worm gears, but no subtopic covers them (syllabus gap); the `where` entry for the spur-gear unit is missing.
- Units 3 and 5: the `where` topic lists are cut off at "Design of", so the ropes and chains lists are lost.
- Unit 6: every subtopic is tagged "added", with no syllabus.
- The packet's `out` still has the old 03_Books path; the book is at the path in queue.json.
- Standards read: IS 7906 (Part 1):1997, IS 7906 (Part 2):1975, IS 7906 (Part 5):2004 (since revised), IS 4454 (Part 1):2001, IS 3431:1982, IS 1135:1995. The smallest-gap formula of IS 7906 (Part 1) prints 0.015 in the archive text; only 0.0015 fits the worked example of the standard, so the book uses 0.0015 and says so in Sources.
- Not confirmed: the rule that endurance and yield strength in shear are 0.21 and 0.42 of the tensile strength (the book calls it a rough rule); the 15 to 20 times rule for surge and the 15 % clash allowance (usual textbook rules); the text of IS 1135:2018 (not opened).

## au-design-u1 (Design of Helical and Leaf Springs) Fact check, 1 Jan 2027

- Recomputed in Python: 171 numerical answers (61 worked examples, 110 exercises and long answers). Every chapter was read in full, with figures against text, and the six books of the subject were compared with each other.
- Fixed: the long question on a concentric valve spring for 5 kN allowed 450 MPa, but the chosen 12 mm wire gave 460 MPa. The question now allows 470 MPa: d1 = 11.87 mm, take 12 mm, 460 MPa, safe.
- Checked at source: IS 4454 (Part 1):2001 (all strengths in the table), IS 7906 (Part 1):1997 (elastic constants, 0.56 rule, inactive coils, smallest gap, buckling, impact), IS 7906 (Part 5):2004 (alternate hands in nests), IS 3431:1982 (50Cr4V2), IS 1135:1995 (scragging, endurance test). BIS pages: IS 4454-1:2001, IS 7906-1:1997, IS 3431:1982 and IS 1135:2018 are in force; IS 1135:1995 is withdrawn, as the book says.
- Stays unconfirmed: 0.21 and 0.42 of the tensile strength, the 15 to 20 times surge rule and the 15 % clash allowance (usual textbook rules, marked as such); the text of IS 1135:2018 and the three amendments of IS 3431 were not opened.
- Checker with `--ncert --render`: OK. Figures and the changed places looked at in a 390 px window.

## au-design-u2 (Spur, Helical and Bevel Gear Design), new book, 1 Jan 2027

- Written in NCERT mode: 9 chapters, 23 figures, 8 models in 3D, 65 examples, 126 exercises and 13 long questions with full answers. Checker OK with `--ncert --render`. No chapter on hold.
- Syllabus gap: the packet's topic list names worm gears, but no subtopic (so no chapter) covers them.
- Packet: only one syllabus is compared, and it numbers this unit 4 ("Design of Helical Gear"). The packet's `out` has the old 03_Books path; the path in queue.json was used.
- Method: Lewis equation, Buckingham dynamic load (constant 21, N, mm, m/s), static strength and wear strength, as in Indian design textbooks. Form factor fit Y = π(0.154 − 0.912/z), kept to four decimals through the book.
- Standards read: IS 2535 (Parts 1 and 2):2004, IS 5037 (Parts 1 and 2):2004, IS 2048:1983 (reaffirmed August 2023).
- Not confirmed: IS 19153:2025 (identical to ISO 6336) was seen only in the BIS list of committee PGD 33; its text was not opened. It is named only in "Beyond the syllabus" and in the sources. Allowable stresses and service factors are the usual textbook values, not from a standard.
- Sites refused or not answering: archive.nptel.ac.in, highered.mheducation.com, law.resource.org, khkgears.net, www.roymech.co.uk, gennonotes.github.io, vikramuniv.ac.in, www.formuladen.com, www.geartechnology.com, ntrs.nasa.gov (timed out). Other sources were used.

## au-design-u2 (Spur, Helical and Bevel Gear Design) Fact check, 1 Jan 2027

- Recomputed in Python: 178 numerical answers (65 worked examples, 113 exercises and long answers). Every chapter was read in full, with figures against text, and the six books of the subject were compared with each other.
- Fixed: differential example, a bend of 12 m radius at 54 km/h is not possible on a road; now 18 km/h with 159.2, 149.9 and 168.4 rpm. Power 2,978 x 5.498 = 16.37 kW (was 16.38). Dynamic load in the comparison table 12,993 N, as in the example before it (was 12,991). Broken link to the BIS list of gear standards repaired.
- Checked at source: IS 2535 (Parts 1 and 2):2004, IS 5037 (Parts 1 and 2):2004 and IS 2048:1983; the BIS list of committee PGD 33 (1 January 2027) has IS 19153 (Parts 1, 2, 3, 5 and 6):2025 = ISO 6336.
- Stays unconfirmed: the text of IS 19153:2025; allowable stresses and service factors (usual textbook values).
- Gap, not filled here: the packet's topic list names worm gears, but the book has no chapter on them.
- Checker with `--ncert --render`: OK. Figures and the changed places looked at in a 390 px window.

## au-design-u3 (Design of Sliding Contact Bearings), new book, 1 Jan 2027

- Written in NCERT mode: 6 chapters, 25 figures (20 of them also have a narrow phone drawing, so the checker counts 50 drawings with the 3D models), 5 models in 3D, 53 examples, 91 exercises and 12 long questions, all with answers. Checker OK with `--ncert --render`. No chapter on hold.
- Packet: the last topic of the syllabus list is cut off ("Design of"). The packet's `out` has the old 03_Books path; the path in queue.json was used. Bearing materials, and heat generated and given off, are in that list but have no chapter of their own; they are covered in the first and the last chapter.
- Read: McKee and McKee (RP1295), NACA TR 1157, ISO 7902-1 page, SAE J300 page.
- Not confirmed: the SAE J300 limits are the 2021 edition's; the 2024 edition was not opened. Allowable pressures (crank pin, piston pin, motors), the viscosity index table values L = 147.7 and H = 82.87, and the H7/f7 limits for 60 mm are the usual textbook values, not read in a standard. Check them against the prescribed data book.

## au-design-u3 (Design of Sliding Contact Bearings) Fact check, 1 Jan 2027

- Recomputed in Python: 117 numerical answers (49 worked examples, 68 exercises and long answers). Every chapter was read in full, with figures against text, and the six books of the subject were compared with each other.
- Fixed: short bearing example. Reynolds' equation solved again by finite differences gives S = 0.407 and W = 0.92 kN (was 0.88), so the short bearing formula is about 14 % too high (was 20 %).
- Checked: the table of bearing characteristics against the same solver, and every design example from the book's own tables. BIS list of committee PGD 13 (1 January 2027): IS 4774 (Part 1):2023, (Part 2):2022, (Part 3):2022 and IS 15620:2019 in force. SAE J300 limits as in the 2021 edition; the May 2024 edition exists and was not opened.
- Stays unconfirmed: allowable pressures, the viscosity index values L = 147.7 and H = 82.87, H7/f7 limits for 60 mm (usual textbook values). ISO 7902-1:2026 seen in search results only, since iso.org is refused.
- Checker with `--ncert --render`: OK. Figures and the changed places looked at in a 390 px window.

## au-design-u4 (Selection of Rolling Contact Bearings), 1 Jan 2027

- Packet: no errors found. No chapter on hold. Six chapters, 46 worked examples, 92 exercises, 10 full answers in the question bank, 21 figures (28 by the checker's count), 7 of them with a 3D model.
- Not rechecked: every number taken from the maker's catalogue NSK E1103c. It was read through a web reader before it was noticed that the network settings refuse www.nsk.com, and it was not opened again. The book calls these "typical values from one maker's catalogue" and gives no link. They are:
  - the table of 19 deep groove bearings from 6204 to 6310: sizes, C, C0, f0 and grease speed limit;
  - roller bearing NU208: C 68.5 kN, C0 55.5 kN, grease limit 7500 rev/min;
  - taper roller bearings: 30205 (C 39.5, C0 35.0 kN), 30207 (C 66.5, C0 59.5 kN, Y0 0.88), e 0.38 and Y 1.6 for 30205 to 30208, and for 30208 a 16.6 mm and T 19.75 mm;
  - angular contact bearing 7208 with 40 degrees (C 35.5 kN), with X 0.35, Y 0.57 and e 1.14;
  - minimum static safety factors (ball 2.0, 1.5, 1.0; roller 3.0, 2.0, 1.5) and load factors f_d (1.0 to 1.2, 1.2 to 1.5, 1.5 to 3.0);
  - size 6005 in the question bank (C 11.1 kN, 25 x 47 x 12 mm).
- Also not rechecked, because they too follow makers' data: the recommended shaft and housing fits, the normal clearance of 6 to 20 um for 6308, and the hoop stress limit of about 100 MPa.
- iso.org is refused as well. The links for ISO 281:2007 and ISO 76:2006 were confirmed in search results only. The amendments to IS 4398 and ISO 76 were not read.
- The chromium range in the scan of IS 4398:1994 is unreadable; the book says "about 1.5 %".
- Left out: the usual table of recommended bearing life in hours, because its sources are makers' sites that the network refuses.

## au-design-u4 (Selection of Rolling Contact Bearings) Fact check, 1 Jan 2027

- Recomputed in Python: 121 numerical answers (43 worked examples, 78 exercises and long answers). Every chapter was read in full, with figures against text, and the six books of the subject were compared with each other.
- Fixed: life of bearing B is about 35 % longer (was 34 %). Editions: IS 17267:2026 replaces the 2019 edition; IS 3090:2026 replaces the 1965 edition, which is now named as the one read, with 80 °C as the upper limit for the oil bath; IS 4398:1994 is withdrawn, and bearing steels are in IS 17111:2025 (ISO 683-17).
- Checked at source: IS 3090:1965, IS 4398:1994 and IS 3824:2002 (texts), BIS lists of committees PGD 13 and MTD 16 (1 January 2027): IS 3823:2014, IS 3824:2014 and IS 5669:2019 in force. The contact stress of 6308 at its static rating was computed again: 4,190 MPa against the definition of 4,200 MPa.
- Stays unconfirmed: all bearing data from one maker's catalogue (ratings, factors f0, X, Y, e, Y0, speed limits, static safety and load factors), which the network refuses; fits, normal clearance of 6308 and the hoop stress limit of 100 MPa; ISO 281, ISO 76 and its amendment were seen in search results only; the new editions named above were not opened.
- Checker with `--ncert --render`: OK. Figures and the changed places looked at in a 390 px window.

## au-design-u5 (Belt, Rope and Chain Drives), new book, 1 Jan 2027

- 8 chapters, 30 figures, 9 of them with a 3D model; 59 worked examples, 117 exercises, 11 long exam questions. Checker with --ncert --render: OK. No chapter on hold.
- Packet: one syllabus list for this unit ends with an unfinished entry, "Design of". No other error found.
- Editions: values come from IS 2266:2002, IS 3973:1984 and IS 2403:1991. Newer editions are in force (IS 2266:2024, IS 3973:2022, IS 2403:2024) and could not be opened; the book says so. Not checked: whether IS/ISO 10823:2004 is still the current edition.
- Not confirmed: the V-belt rating tables of IS 2494 (Part 1):1994 could not be read, so the book uses its own rating formula with stated constants and says so. The V-flat arc factors and the added pitch diameters of V-flat wheels are marked in the book as assumed textbook values (the makers' pages are blocked by the network settings). The arc factors for two grooved pulleys are from IS 2494 (Part 1):1994, Table 8.
- Not confirmed (usual textbook values): power ranges of the belt sections A to D, mass of chain per metre, sag factor k, chain factor of safety 8 to 15, rope modulus 83 kN/mm2, wire diameter 0.063d and 0.045d, metal area 0.359d2 and 0.356d2.
- The Factories Act, 1948 (sections 21 and 29) is quoted in the past tense: the labour codes replaced it from 21 November 2025 (PIB, PRID 2192463).

## au-design-u5 (Belt, Rope and Chain Drives) Fact check, 1 Jan 2027

- Recomputed in Python: 140 numerical answers (54 worked examples, 86 exercises and long answers). Every chapter was read in full, with figures against text, and the six books of the subject were compared with each other.
- Fixed: creep is about 1 to 2 % everywhere (one place said 1 %); a second, repeated sketch note in the answer on belt layouts is gone. IS/ISO 10823:2004: now marked as missing from the BIS list for chains (committee PGD 33, 1 January 2027); it said "not checked".
- Checked at source: IS 2494 (Part 1):1994, IS 3142:1993, IS 1691:1980, IS 2122 (Parts 1 and 2), IS 2266:2002, IS 3973:1984, IS/ISO 10823:2004 (texts); BIS lists of committees PGD 40, PGD 33 and MED 10: IS 2266:2024, IS 3973:2022, IS 2403:2024, IS 11740:2026 and IS 15149:2025 as the book says.
- Stays unconfirmed: the rope safety factor 5.5 for medium duty. The text copy of IS 3973:1984 has the table as loose numbers, and they can also be read as 5.0; the page picture could not be opened. 5.5 is on the safe side. Chain breaking loads of 06B, 08A, 08B and 16A agree with IS 2403:1991; those of 10A, 12A and 20A are hard to read in the text copy. V-belt rating constants, V-flat factors, chain masses, rope modulus and metal areas are assumed or textbook values, as the book says.
- Checker with `--ncert --render`: OK. Figures and the changed places looked at in a 390 px window.

## au-design-u6 (Design of Engine and Chassis Components), 1 Jan 2027

- Packet: all nine subtopics are tagged `added`, so no syllabus text was given; the packet has no `where` lists and `other_units` holds only names. No error found in the unit's order or names. "Design of clutch and sliding mesh gearbox" joins two long topics in one chapter; the book covers both.
- One van (80 mm bore, 4 cylinders, 130 N·m, 2,500 kg) runs through all chapters, and a second exam engine or truck gives the last example of a chapter. All numbers were computed in Python.
- Drawing beside 3D model in all nine chapters (11 models; flywheel, clutch, gearbox and both axles each have their own).
- Checked at source: BIS list of committee TED 2 (IS 6740:1985 gudgeon pins, IS 8422:1977 piston rings, IS 3649:2018 clutch facings in force, read January 2027); axle weights in S.O. 3467(E), 16 July 2018.
- Not confirmed: the one amendment of IS 6740:1985 was not read. Allowable stresses and proportions are the usual textbook values, and the book says so.
- The page title keeps "Unit 6", because the checker asks for it; nothing else a student reads has a unit or chapter number.

## au-design-u6 (Design of Engine and Chassis Components) Fact check, 1 Jan 2027

- Recomputed in Python: 189 numerical answers (75 worked examples, 114 exercises and long answers). Every chapter was read in full, with figures against text, and the six books of the subject were compared with each other.
- Fixed: engine speed after the change to second gear 2,814 rpm, as in the figure (was 2,815 in the text); crankpin stress of the diesel version 85.7 MPa (was 85.8); the bending stiffness of a channel grows faster than the square of its depth (the book said almost the cube, which is true for a solid bar only).
- Checked: turning moment curves, fluctuation of energy and cam curves computed again. At source: IS 6740:1985 (58 to 65 HRC), BIS list of committee TED 2 (IS 6740:1985, IS 8422:1977, IS 3649:2018 in force), safe axle weights in the press note on S.O. 3467(E).
- Stays unconfirmed: the amendment of IS 6740:1985; allowable stresses and proportions (textbook values, marked as such); the joint angle limits of Spicer and the SAE paper (the network refuses both sites, so they could not be opened again).
- Checker with `--ncert --render`: OK. Figures and the changed places looked at in a 390 px window.

## au-fuels-u1 · Fuels, Combustion and Emissions · Petroleum Fuels: Refining and Properties (batch 3 core, first unit of its subject)

- Packet data, whole subject: the packets of au-fuels-u2 to u6 have no `where` lists; only u1 has them. Every packet's `out` points to the old 03_Books folder; the path in queue.json is the right one.
- Packet data, u1: several subtopics are marked as taught at manipal, but `where` has no manipal entry. The nitt entry lists a whole course (thermochemistry, stoichiometry, equilibrium, mass transfer, propellants), which belongs to Units 3 and 4. The anna entry is that course's unit 3 and includes biofuels (Unit 6) and lubricant additives (Unit 2).
- Not confirmed at a source: the relation CN = 0.72 DI + 10 (given as question data); the ignition delay constants (labelled "assume"); the heats of formation of methylcyclohexane and toluene (standard values); isopentane RON 92 and the blending octane number 120 of ethanol (question data); the title of SAE J313; carbon ranges of the coal ranks and the usual composition of crude oil (textbook ranges).
- Standards: IS 2796 has a seventh revision in draft, and not all its amendments were read. IS 1460 is dated 2024 in the document read and 2025 in the BIS list. Check both before a later edition.
- Figures, default and choice: coal tests as a falling mass staircase, not a table; one coal on four bases as stacked bars, not four formulas; refining units as real vessels with the catalyst loop or the temperature profile, not a block diagram; the API and K charts with real compounds; the distillation curve shaded by cut; vapour pressure of a blend against plain averaging; flash point read from the vapour pressure curve and the flammability limit; self-ignition temperature against carbon number; the bracketing line for octane number; the unit map by making and testing, not a ring of boxes.
- Seven figures have a turning 3D model beside the exam drawing: hydrocarbon molecules, the atmospheric column, alkylation, the bomb calorimeter, the Pensky-Martens cup, the self-ignition flask and the CFR engine.
## au-fuels-u2 (Lubricants and Engine Friction) new book, 1 Jan 2027

- All 7 subtopics written, none on hold. 7 examples-and-exercises chapters, 25 figures (18 have a second drawing for phones), 7 models to turn.
- Packet: tests of greases and lubricants and the re-refining of used oil are course topics without a subtopic of their own; they are covered in the properties and base-stock chapters. The packet still has an old 03_Books output path.
- Not confirmed on a primary source: the Barnes-Moss (1975) and direct-injection diesel fmep fits (taken as quoted in later texts); SAE J300 May 2024 was not read, so the limits are those of the 2021 edition; the text of IS 5759:2006 was not available; coolant change intervals are usual values.
## au-fuels-u3 (Combustion Thermochemistry and Kinetics) new book, 1 Jan 2027

- Packet note: the one college list for this unit also names fuel types, fuel production, coal characterization and propellants, which belong to other units, and mass transfer, which no subtopic of the packet has. Fick's law and the Stefan problem are taught in the chapter on property relations. Kinetics chapters have no college list behind them in the packet.
- Numbers: every example is computed in Python first; gas properties from NASA polynomials (GRI-Mech 3.0 thermodynamic data), spot-checked against JANAF tables for three gases.
- Not confirmed: the original Westbrook and Dryer paper was not opened, so A = 4.84 × 10⁹ for propane is given as data (exponents and activation energy were confirmed in a later article); Heywood and Mishra book details were seen in search results only; the hydrogen explosion-limit curve is the writer's own computation (GRI-Mech 3.0 rates with an assumed wall loss), and the caption says so.
- No open exam papers were used for the question kinds; they come from standard textbooks and the syllabus list.
## au-fuels-u4 (Flames, Ignition and Detonation), new book, 1 Jan 2027

- Checker OK with --ncert --render: 9 chapters, 35 drawings in 27 figures, 8 models that turn. Examples / exercises: 7/12, 7/13, 7/14, 5/12, 6/12, 7/13, 7/13, 7/13, 9/14; mixed 5/13. No chapter on hold.
- Packet: the nine subtopics and their order fit the unit. Only the `out` path in the packet is the old 03_Books path; queue.json has the right one.
- Flame structure, equilibrium and detonation states, and the detonation (ZND) profile were computed for this book; the other worked numbers are in closed form. Flammability limits follow Bureau of Mines Bulletin 627; flame stabilization, detonation and instability chapters use NACA Report 1300, NACA TN 2227, GALCIT FM00-1 and NASA SP-194.
- Not confirmed on a source this session: quenching distances, the hydrogen minimum ignition energy of 0.02 mJ, the spark plug gap of 0.7 to 1.1 mm, the measured range of droplet burning constants and flame radii, the dates of Burke-Schumann and Hottel-Hawthorne, the 2021 space test of a rotating detonation engine.
- Layout: figures shrink to the phone width instead of scrolling; the contents lists carry no chapter numbers.
## au-fuels-u5 (Emission Formation and Control) new book, 1 Jan 2027

- Packet unchanged; all 6 subtopics written in packet order. The packet's `out` still shows the old 03_Books path; queue.json's path was used. No topic looked wrong.
- Syllabus gaps (not added as chapters): evaporative and crankcase emissions, and two-wheeler emission limits, have no subtopic of their own; the first two are covered briefly in the legislation chapter and the HC section.
- Checked against sources: humidity correction k_H (ARAI CMVR manual, Part 3), modified Indian driving cycle 1180 s, 10.65 km, 90 km/h (ARAI, Part 14), Indian fuel sulphur limits (DieselNet, TransportPolicy.net), filter smoke number relation (Christian 1993, quoted in a 2020 paper), Nagle and Strickland-Constable soot oxidation constants (sootlib).
- Not confirmed: the Gazette texts of G.S.R. 889(E) and G.S.R. 112(E) could not be opened and were read only in reports. The BS VI diesel PUC smoke value and the BS VI two-wheeler limits were not confirmed and are left out. Values marked "typical" are general engineering knowledge.
- Drawn for illustration and said so in the captions: the HC curve against mixture, the catalyst window curves and the soot region of the soot and NO map. All other graphs are computed.
## au-fuels-u6 (Alternative Fuels and Fuel Cells), new book, 1 Jan 2027

- All 7 subtopics of the packet written in order, with 47 chapter examples, 98 chapter exercises, 5 mixed examples, 12 mixed exercises and 12 question-bank answers. Seven 3D models, each beside a drawing in the same view. No chapter on hold.
- Packet: `out` still names the old 03_Books folder; only one topic list is given in `where` although the subtopics name more universities; "Green Hydrogen and Gaseous" is a heading mixed into the topics. Straight vegetable oil, green hydrogen, electrolysis, biomass reforming, solar-thermal hydrogen, storage methods and safety from that list are all covered.
- Standards with year: IS 2796:2017, IS 17021:2018, IS 19850:2026, IS 16634:2023, IS 15464:2022, IS 17076:2019, IS 15607:2022, IS 16531:2022, IS 15958:2023, IS 16087:2025, IS 14861:2000, AIS-028, AIS-157. The B100 limits in the book were read in the 2016 edition of IS 15607, and the book says so; the 2022 edition was not seen.
- Typical values from general knowledge, marked as typical in the book: cylinder masses per litre, step efficiencies of the power-to-wheel chains, constants of the polarization curve, Wiebe shares for dual fuel.
- Not rechecked: the US energy data, energy.gov, Frontiers, FSSAI and PubMed Central sites are refused by the network here, so they are not cited. Heating values, octane numbers of the alcohols and methane, flammability limits, self-ignition temperatures, fuel cell types, hydrogen and ammonia safety values were compared with open Wikipedia pages instead. These stay as typical values and were not rechecked: octane number 96 of n-butanol, heats of vaporisation and flash points of the alcohols, LHV of LPG (46.1 MJ/kg) and biodiesel (37.8 MJ/kg), burning velocity of ammonia (about 7 cm/s) and petrol (35 to 40 cm/s).
## Fact check · Fuels, Combustion and Emissions (au-fuels-u1 to u6), 1 Jan 2027

Every worked example, exercise answer and long answer was recomputed in Python from its given data, and every printed line of arithmetic was matched. All figures were looked at on a wide page and at 390 px. Checker OK with --ncert --render for all six books.

- **au-fuels-u1**: 474 lines of arithmetic recomputed. Fixed: a rounding in the refining example on coke and air (38.6 t/h, 166 t/h, not 38.5); SAE J312 and J313 are documents, not papers. Added: a note that heating values differ between tables, and that older upright-tube tests give 5 to 15 % for methane. Confirmed: the numbers and years of the IS 1448 parts (BIS list of committee PCD 1), IS 2796:2017, the IS 1460 limits in the revision text, RON 95 from 1 April 2026. Not confirmed: heats of formation of methylcyclohexane and toluene, isopentane RON 92, ethanol blending number 120 and CN = 0.72 DI + 10 (all given as question data); ignition delay constants (assumed); the petrol gum limit; composition ranges of coal and crude (usual values).
- **au-fuels-u2**: 291 lines of arithmetic recomputed. Fixed: viscosity at 140 °C is about 60 % of that at 110 °C, not half; the sentence on ten times the load now names its bearing and its films (12.6 to 3.7 µm); lowest friction in the text description of the Stribeck curve is 0.0033; "imported used oil". IS 1448 Part 65:2018 added to the sources. Confirmed: used-oil producer targets, the viscosity loss index, SAE J300-2024 as the newer edition. Not confirmed: the Barnes-Moss and diesel fmep fits; the limits of SAE J300 May 2024 (the book gives 2021 and says so); the text of IS 5759:2006; coolant change intervals.
- **au-fuels-u3**: 415 lines of arithmetic recomputed, no error found, book unchanged. Confirmed: A = 4.84 × 10⁹ for propane, in a later source. Not confirmed: the original Westbrook and Dryer paper and two book details.
- **au-fuels-u4**: 363 lines of arithmetic recomputed. Fixed: a wrong power of ten in the check of the first laminar flame example (476 × 10⁻⁶); added that newer tests give 4.4 to 16.4 % for methane. Confirmed: quenching distances, least ignition energy of hydrogen 0.02 mJ, Burke-Schumann 1928, the space test of 27 July 2021. Not confirmed: spark plug gap 0.7 to 1.1 mm, the range of droplet burning constants, the date of Hottel-Hawthorne.
- **au-fuels-u5**: 381 lines of arithmetic recomputed, NO curves repeated with a separate calculation (within 1 to 2 %), no error found, book unchanged. Confirmed: G.S.R. 112(E) of 4 Feb 2026 in a copy of its text, the CAFE targets for 2027 to 2032 (PIB), smoke points. Not confirmed: the Gazette text of G.S.R. 889(E); values marked "typical".
- **au-fuels-u6**: 288 lines of arithmetic recomputed. Fixed: the biogas plant in the mixed examples needs 4500 kg of dung a day and about 375 cattle, not 4490 and 370. Confirmed: ethanol shares and CBG shares (PIB), IS and AIS numbers with years, AIS-157 warning at 2 % and shut-off at 3 %. Not confirmed: crude import dependence 88.1 % and the grid factor 0.675 (the official pages did not open); the limits of IS 15607:2022 (the book gives 2016 and says so); typical heating values of LPG and biodiesel.
- Between the units: methane limits (two test methods) and heating values of petrol, LPG and ethanol (two tables) differed; the books now say why. No other contradiction.
- Sites that refused or did not open and were not reached another way: cpcb.nic.in, ppac.gov.in, cea.nic.in, www.bis.gov.in, law.resource.org, transportpolicy.net and some news pages.

## ae-intro-u1 (History of Flight and Flight Vehicles), 1 Jan 2027, with the packet audit of the whole subject

- Book: 7 chapters, 13 3D models with drawings and 15 flat figures. Civil aircraft, launch vehicles and spacecraft only, so the military items that some syllabi list in the history chapter (HF-24, LCA, V-2 and others) are left out; one sentence says so.
- Packet, `out`: it still has the old 03_Books path; queue.json has the right one.
- Packet, Anna entry: units 1 to 4 and 6 have no topic list although the university is shown as covering them. Its `course_used` is the standards course, which fits unit 5 only.
- Packet, IIT Bombay entry: `where` in unit 1 is the description of the whole course, and its PART-I humanities items do not belong here.
- Packet, SRM entry: units 1, 2 and 3 carry the same mixed list. Atmosphere, lift and instruments belong to units 2 and 3.
- Packet, Manipal entry: the list in unit 1 (and 3) holds fluid mechanics topics of unit 3.
- Packet: "iitm" is in `taught_at` but not in `syllabi_compared`. Course name typo: "Elements of Aerospace Enginering".
- Packet, tags: the data marks a topic advanced when one university lists it, but the writing standard says one or two. In unit 1 this affects "Types and classification of flight vehicles", "Aircraft terminology and geometry" and "Anatomy of a space vehicle", which were written as normal chapters. Some basic topics are marked advanced only because one list names them: hydrostatic equation, equation of state and altitudes (unit 2), conservation laws (unit 3), stability (unit 4), thrust generation and piston engines (unit 6). They deserve full chapters.
- Facts not rechecked. Four sites that the network settings refuse (nps.gov, isro.gov.in, ifsca.gov.in, static.pib.gov.in) were opened early in the work with a second web tool, before the refusal was noticed. No record was kept of which page gave which fact, so every fact in the book that may rest on them is listed here:
  - Drone rules: notified on 25 August 2021, replacing the Unmanned Aircraft System Rules of March 2021; amended 2022, 2023 and 2024; up to 500 kg; five classes with limits 250 g, 2 kg, 25 kg and 150 kg; green zone up to 400 ft (120 m), 200 ft (60 m) between 8 and 12 km from an airport; yellow and red zone permissions; registration and unique number; remote pilot certificate and its exceptions (nano, and micro not used commercially); draft drone law of September 2025. No second source was found for these.
  - Aircraft definitions and the registration mark (VT, hyphen, three letters) and the title, issue and revision of Civil Aviation Requirements Section 2, Series F, Part I. No second source.
  - ISRO formed on 15 August 1969. No second source kept.
  - Wright brothers: more than 1000 glides before 1903. No second source kept. The Flyer's sizes, mass, engine and the 852 ft flight are also on Wikipedia.
  - PSLV-XL, LVM3, SLV-3, Thumba, SpaDeX and Gaganyaan data: also on Wikipedia, not rechecked on the official pages.
- Also not confirmed: editions of the textbooks (from publisher and library search results only); the free online textbook by Leishman could not be opened, so it is named without a link.

### Fact check, ae-intro-u1 (History of Flight and Flight Vehicles), 1 Jan 2027

- Recomputed: all worked examples, exercises, long answers and bank questions; 428 printed equations also by script.
- Fixed: two Comets were lost in 1954 (not "several"); flight times of the Concorde example; 7.35 N full thrust; digits of the sweep check, the small launcher (3.876 + 5.435 = 9.311 km/s) and the quadcopter power (245.5 W); range 77.5 km; "more than 1000 glides" of the Wright brothers is now "many hundreds"; issue and revision of the DGCA requirement taken out.
- Drone Rules, 2021, opened on pib.gov.in (releases 1749154, 1757850, 1776089, 1847002) and added to the sources: release on 25 August 2021, 500 kg, 250 g, 2 kg, zones and heights (120 m, 60 m, 5, 8 and 12 km), who needs no licence, and the highest fine. The 25 kg and 150 kg limits stand in a general table on Wikipedia that does not name India, so the book calls the class limits "usual" and sends the reader to the current text.
- Stays unconfirmed: 25 kg and 150 kg as limits of the Indian rules; the VT mark and the DGCA title; ISRO founded on 15 August 1969; PSLV-XL, LVM3, SLV-3, Thumba, SpaDeX and Gaganyaan data (Wikipedia only); textbook editions; status of the 2025 draft drone law.
- Sites: the network settings of the workspace refuse many sites. Some pages on refused sites were opened with a second web tool before this was noticed (iso.org, law.cornell.edu, thenextnews.com, nasa.gov, nps.gov, nal.res.in, cambridge.org, finance.yahoo.com, mondaq.com, legal500.com, blog.ipleaders.in, xboom.in, agmay.in and possibly a few more). Nothing in the book was kept or changed on the strength of those pages, and they do not count as confirmation.
- Checker with --ncert --render: OK.

## ae-intro-u2 (The Atmosphere and Flight Instruments), new book, 1 Jan 2027

- Packet: all 8 subtopics written, in packet order. The title of the instruments chapter names only the airspeed indicator and the altimeter, but the syllabi lists also ask for the vertical speed indicator, so it is covered there together with a short part on the gyroscopic instruments and the compass. Suggested packet change: "Basic flight instruments: airspeed indicator, altimeter and vertical speed indicator". One `where` entry is a whole-course list, not the list of this unit.
- Conventions: H geopotential, h geometric, H_p, H_T and H_d for the pressure, temperature and density altitudes; R 287.05, g0 9.80665, r 6356.766 km; exponents 5.2559 and 4.2559.
- Standards: ISO 2533:1975 (second edition at FDIS stage 50.20 on 23 December 2026, iso.org/standard/90293.html), ICAO Doc 7488 third edition 1993, 14 CFR 25.1325 (2012 text), FAA-H-8083-25C, FAA AC 91-85A.
- Not confirmed or left out: India's own transition altitude rules (AIP India, ENR 1.7, could not be opened), so the book says "printed on the chart". ICAO Doc 7488 was not opened; its edition is from the ICAO store listing. The polar and tropical tropopause heights are rounded from SKYbrary and UCAR. The Annales Geophysicae paper on the tropopause was read as a stored copy.
- Figures: 16 flat drawings and graphs, all computed or drawn to scale where the caption says so; 9 turning models, each with its flat drawing beside it.

### Fact check, ae-intro-u2 (The Atmosphere and Flight Instruments), 1 Jan 2027

- Recomputed: all worked examples, exercises, long answers and bank questions; 405 printed equations also by script.
- Fixed: 76.6 m/s true airspeed (two places); saturation pressure of water 5629 Pa at 35 °C and 4247 Pa at 30 °C with all following numbers (density 1.1203 and 1.1533 kg/m³, density altitude 921 m); digits of g at 12 km and of the quick rule.
- Taken out: the 80 ft limit for altimeter error as a rule and the FAA circular 91-85A; 80 ft is now an assumed value in the example.
- Stays unconfirmed: 426.8 ppm carbon dioxide in 2025 (credited to the WMO page by the writer); ICAO Doc 7488 edition; India's transition altitude (not given in the book).
- Sites: the network settings of the workspace refuse many sites. Some pages on refused sites were opened with a second web tool before this was noticed (iso.org, law.cornell.edu, thenextnews.com, nasa.gov, nps.gov, nal.res.in, cambridge.org, finance.yahoo.com, mondaq.com, legal500.com, blog.ipleaders.in, xboom.in, agmay.in and possibly a few more). Nothing in the book was kept or changed on the strength of those pages, and they do not count as confirmation.
- Checker with --ncert --render: OK.

## ae-intro-u3: Basic Aerodynamics: Lift and Drag (Jan 2027)
- 9 chapters, 31,582 words, 54 worked examples, 118 exercises, 5 mixed examples and 13 mixed exercises, 12 bank questions with full answers, 25 graphs and drawings, 9 3D models. Checker with --ncert --render: OK. No chapter on hold.
- Packet errors: `out` in the packet still has the old 03_Books path (queue.json is right). `where` lists only two syllabi, and their topics also cover atmosphere, instruments, ballooning and aircraft anatomy, which belong to other units.
- Given data not checked at a source: ball diameter 72 mm (called a rounded value), C_D 1.2 for a round rod, C_D 0.5 and 0.2 for a smooth ball below and above the critical Reynolds number.
- The trainer, airliner and glider are invented. Section data: own vortex panel method, and NeuralFoil for NACA 2412 at Re 3 million.

### Fact check, ae-intro-u3 (Basic Aerodynamics: Lift and Drag), 1 Jan 2027

- Recomputed: all worked examples, exercises, long answers and bank questions; 454 printed equations also by script.
- Fixed: the trainer had a largest lift coefficient of 1.55 and 2.1 here but 1.5 and 2.0 in the performance book; now 1.5 and 2.0 in both, so the stalling speeds are 27.3, 23.7 and 30.2 m/s and the angle-of-attack answer says 83 %. Digits of the tunnel (4.56 m/s), engine intake, airliner wing, vane force, drag and propeller steps. Note added that the fuselage Reynolds number is above the range of the friction formula.
- Confirmed on Wikipedia: first wind tunnel 1871, Wright tunnel 1901. The ball diameter of 72 mm fits the 224 to 229 mm circumference of the laws.
- Stays unconfirmed: data of the NAL tunnel in Bengaluru, separation at about 80° and 120° on the cricket ball, drag coefficients 1.2 (rod), 0.5 and 0.2 (ball): typical values.
- Sites: the network settings of the workspace refuse many sites. Some pages on refused sites were opened with a second web tool before this was noticed (iso.org, law.cornell.edu, thenextnews.com, nasa.gov, nps.gov, nal.res.in, cambridge.org, finance.yahoo.com, mondaq.com, legal500.com, blog.ipleaders.in, xboom.in, agmay.in and possibly a few more). Nothing in the book was kept or changed on the strength of those pages, and they do not count as confirmation.
- Checker with --ncert --render: OK.

## ae-intro-u4 (Performance, Stability and Control Basics) new book, 1 Jan 2027

- Packet: all 9 subtopics written. One syllabus list in `where` for this unit also holds airfoil, pressure coefficient and finite-wing topics; they belong to unit 3 (Basic Aerodynamics) and were not taught again here. The packet's `out` still uses the old `03_Books/...` path; queue.json has the right one.
- Read at the source: 14 CFR 25.107, 25.113, 25.125 and 121.195; FAA Pilot's Handbook chapters on aerodynamics of flight, flight controls and performance; NASA page on the F-8 digital fly-by-wire flight of 25 May 1972; Airbus page on the A320 first flight of 22 Feb 1987; Leh airport height and runway (Wikipedia).
- Not confirmed at a source: the page of ISO 2533:1975 and the site of Leishman's online textbook could not be opened, so both stand in the sources without a link. Friction coefficients, fuel consumption, tail data and the typical times of the aircraft motions are usual textbook values, marked as typical or as example data.
- The trainer, the airliner, the glider and the turboprop are invented aircraft; every number, graph, drawing and 3D model was computed from their data.

### Fact check, ae-intro-u4 (Performance, Stability and Control Basics), 1 Jan 2027

- Recomputed: all worked examples, exercises, long answers and bank questions; 483 printed equations also by script; take-off, landing, ceiling and top speed again with a separate program.
- Fixed: digits that did not add up as printed in the phugoid, endurance (21 820 s), Leh take-off, rate of climb, trim, glider and landing answers. No final result changed by more than a rounding step.
- Stays unconfirmed: friction coefficients, fuel consumption and tail data are typical values; the runway data of Leh are from Wikipedia; ISO 2533 and Leishman's book were not opened.
- Sites: the network settings of the workspace refuse many sites. Some pages on refused sites were opened with a second web tool before this was noticed (iso.org, law.cornell.edu, thenextnews.com, nasa.gov, nps.gov, nal.res.in, cambridge.org, finance.yahoo.com, mondaq.com, legal500.com, blog.ipleaders.in, xboom.in, agmay.in and possibly a few more). Nothing in the book was kept or changed on the strength of those pages, and they do not count as confirmation.
- Checker with --ncert --render: OK.

## ae-intro-u5 (Structures, Materials and Aerospace Standards) written 1 Jan 2027

- 8 chapters in packet order, 33 figures (12 with a 3D model beside the drawing), 49 chapter examples and 107 exercises, mixed set 5 and 12, question bank 12 with full answers.
- Packet note: the first course entry for this unit lists only standards and organisations (need for standards, ASTM, ASME, ISO, FAA, EASA, AS91XX). The subtopic on tensile, fracture, fatigue and radiographic testing standards is not in any topic list given under `where`.
- Packet note: three of the universities have no entry for this unit, so "advanced" on six of the eight chapters rests on few syllabi.
- Recent changes used: E8/E8M-25, E399-24, E647-24, E466-21, E1742/E1742M-23, E94/E94M-22; ISO 12737 was withdrawn in 2019, so ISO 12135 is named; ISO 9001:2026 (September 2026); IA9100:2026 (December 2026) replaces the AS, EN and JISQ 9100 texts; Bharatiya Vayuyan Adhiniyam, 2024 and the Bharatiya Vayuyan Niyam, 2026 (in force 1 January 2027).
- Airworthiness rules (25.303, 25.305, 25.337, 25.365, 25.473, 25.571, 25.613, 25.625, 25.723) were read in copies of 14 CFR, mostly the 2024 edition at govinfo.gov.
- Not confirmed: the Comet account (including the earlier pressure test of the fatigue test piece) and the Aloha account do not come from the original accident reports.
- Kept but not checked against the standard itself: ISO 1099 and ASTM E1417, E1820 and E111 are named without a year. Material strengths, K_c, crack growth constants and the X-ray coefficient are rounded teaching values and are given as data.

### Fact check, ae-intro-u5 (Structures, Materials and Aerospace Standards), 1 Jan 2027

- Recomputed: all worked examples, exercises, long answers and bank questions; 315 printed equations also by script.
- Fixed: 19 841 lb; 24 460 flights in the crack example; exponent −0.1862 in the fatigue life; 90.25 kN in the landing gear answer. The voting times of ISO drafts (five and two months) are taken out of the figure and the long answer, and the number of ISO members is now "more than 170" (Wikipedia gives 170 and 175).
- Stays unconfirmed: voting times of ISO drafts; Comet and Aloha accounts (not from the accident reports); ISO 9001:2026, IA9100:2026 and the other issue years (from the writer's check); ISO 1099, ASTM E1417, E1820 and E111 have no year. Material values are rounded teaching data.
- Sites: the network settings of the workspace refuse many sites. Some pages on refused sites were opened with a second web tool before this was noticed (iso.org, law.cornell.edu, thenextnews.com, nasa.gov, nps.gov, nal.res.in, cambridge.org, finance.yahoo.com, mondaq.com, legal500.com, blog.ipleaders.in, xboom.in, agmay.in and possibly a few more). Nothing in the book was kept or changed on the strength of those pages, and they do not count as confirmation.
- Checker with --ncert --render: OK.

## ae-intro-u6 (Propulsion and Space Flight), 1 Jan 2027

- Written new from the packet: 9 chapters, 68 chapter examples and 110 exercises, 5 mixed examples and 12 mixed exercises, 14 bank questions with full answers, 25 figures (8 of them a drawing beside a 3D model).
- Checked by a second route: orbits and time of flight by step-by-step integration, rocket stages by summing small burns, drag decay and the wheel turn by integration, joined burns as vectors.
- Chosen for teaching and marked so in the book: engine data, the density at 400 km (3 × 10⁻¹² kg/m³), typical ranges in the tables. The launcher drawing is close to LVM3 outside; its insides are simplified.
- Could not be opened from here (network): isro.gov.in, nasa.gov, esa.int, faa.gov. LVM3 and PSLV data are from Wikipedia, debris numbers from the ESA report on sdo.esoc.esa.int, SPADEX and Aditya-L1 from the Press Information Bureau. Not confirmed at a source: the typical ranges in the tables (fuel use, specific impulse, sensor accuracy), which the book calls typical.
- Packet notes: `unis` lists Anna for jet engines and for Kepler's laws, but `where` has only the SRM and Manipal entries. `out` in the packet still has the old 03_Books path; queue.json has the right one. Weapons are not in the topics, and nothing was left out.

### Fact check, ae-intro-u6 (Propulsion and Space Flight), 1 Jan 2027

- Recomputed: all worked examples, exercises, long answers and bank questions; 484 printed equations also by script; orbits, transfers and launchers again with a separate program.
- Fixed: Jupiter's mass changes the period by 0.05 % (the book said the third law); digits of the ground track (25.29°), drag, turbine, torque and mass ratio steps.
- Stays unconfirmed: LVM3 and PSLV data (Wikipedia only); nasa.gov, isro.gov.in, esa.int and faa.gov were not opened; the density at 400 km is an assumed value.
- Sites: the network settings of the workspace refuse many sites. Some pages on refused sites were opened with a second web tool before this was noticed (iso.org, law.cornell.edu, thenextnews.com, nasa.gov, nps.gov, nal.res.in, cambridge.org, finance.yahoo.com, mondaq.com, legal500.com, blog.ipleaders.in, xboom.in, agmay.in and possibly a few more). Nothing in the book was kept or changed on the strength of those pages, and they do not count as confirmation.
- Checker with --ncert --render: OK.

## ae-design-u1 (Foundations: Design Process and Configuration), 1 Jan 2027

First unit of Aircraft Design, so the packets of all five units were read.

Packet data:
- IIT Bombay: one untitled `where` entry ("unit 1") holds the whole AE 332 course and is repeated in units 1, 2, 4 and 5. Its topics belong to all five units. Three of them have no subtopic anywhere: rubber and fixed engine sizing, range-payload diagram, and noise and emission levels. The last two are taught here in "Design requirements and factors affecting configuration"; engine sizing is open.
- SRM is in `taught_at` but has no `where` entry in any unit.
- Unit 2, Anna: "Choice of wind loading and thrust" should read "wing loading"; it belongs to unit 3, where "Choice of wing loading" is not marked for Anna. Unit 4, Anna: "Emphanage" should read "Empennage".
- Unit 2, Manipal: turning, take-off distance and landing distance are listed, but the subtopic "Performance relations" names only climb, ceiling, range and endurance.
- Unit 4, Anna: "check for nose wheel lift off" has no subtopic; it fits tail sizing or landing gear.
- Unit 5, Anna: "Elements of Computer Aided and Design" is listed there; the universal syllabus puts it in this unit ("Computer-aided aircraft design methods"). "Centre of gravity" comes from Manipal only.
- "Choice of engine" and "Location of power plants" (unit 3) overlap the IIT Bombay topic "power plant (types, numbers, locations)", which is covered briefly here under Layouts.
- Packet `out` is the old 03_Books path; the book follows queue.json.

Choices:
- "Type of civil and military aircraft": the military group is only named in one paragraph. All examples, figures and models are civil (or airships).
- The running example is an invented 70-seat turboprop; its data table is in "About this unit" and is marked as assumed.
- No exam papers were counted for the question kinds; they were taken from the syllabus lists and standard exercises.

Not confirmed: A320neo wing area (about 123 m2); ICAO Annex 16 volume numbers, 3.16 kg of CO2 per kg of fuel, Boeing 307 in service in 1940 and bypass ratios above 10 are stated from general knowledge; the links under Sources could not be status-checked from the shell (the network refused the sites), and addresses were confirmed by search only. Boeing 777 figures come from an IEEE Spectrum article of 1995, named without a link.

## Fact check: ae-design-u1, 1 Jan 2027

- Recomputed 198 worked-example, exercise and long-answer values in Python from the numbers in the questions; figures compared with the text.
- Fixed: cabin of three seats in a row is about 4.6 m longer, not "nearly 5 m" body; Boeing 777 change, error and rework fell by about 65 % (IEEE Spectrum 1995), not "more than 65 %" (three places). Added the US National Park Service page for the airspeed of the 1903 Flyer.
- Confirmed on opened pages: 14 CFR 23.2005, 25.121, 25.803, 25.925; NASA handbook 15 % spent and 75 % committed; A350 up to 54 % composite; Flyer weight, sizes, elevator 4.6 m2; 3.16 kg CO2 per kg of fuel (ICAO CORSIA leaflet); ICAO Annex 16 volume numbers (ICAO publications page); Boeing 307 in service July 1940; A320neo 79 t and January 2016; 2200 workstations and 238 teams; PW1100G bypass ratio 12; HANSA-3 certified February 2000; years of Raymer 7th edition (2024) and Sadraey 2nd edition (2024).
- Still unconfirmed: wing area of the A320neo (about 123 m2; the A320-200 has 122.4 m2).
- Checker with --ncert --render: OK. No figure is cut off at 390 px.

## ae-design-u2 (Data Collection and Weight Estimation), 1 Jan 2027

- Passed its check by the main chat on 1 Jan 2027: 7 chapters, 20 drawings and charts, 7 3D models, 47 chapter examples and 87 exercises, mixed set 5/13, 15 full long answers. Written with Opus 5.6.
- One running design, a 19-seat twin turboprop, is carried through every chapter (take-off weight 7440 kg, wing 31.0 m²). Engine, propeller and nacelle weights, propeller efficiency and the power loss with height are assumed values and say so.
- Packet: one `where` entry lists topics of the whole course, not of this unit; it was used for depth only. No subtopic is missing or misplaced.
- Not confirmed: passenger standard weights and fuel reserve rules of the DGCA (site refused, left out); the rule behind the limit load factor of 3.0 (given as an assumption); the aircraft data come from Wikipedia pages that quote the makers; the trend-line and segment constants were compared on secondary pages, not in the printed textbooks; year of the Torenbeek edition (left out of the book).
- Not rechecked, because the sites are refused by the network settings, so cited without a link: 14 CFR 23.2005 (its 19-seat and 19,000 lb limits were confirmed on Wikipedia, Federal Aviation Regulations), 14 CFR 25.121 (2.4% climb gradient), Scholz's segment fractions, and the author's page for Raymer's textbook (link removed, book still listed).

## Fact check: ae-design-u2, 1 Jan 2027

- Recomputed 326 values in Python; data table of similar aircraft compared with the pages it cites.
- Fixed: 50-seat turboprop iteration (18 212, 18 190, 18 192 kg; fuel 2820 kg); gain of the shorter hold 0.005; light aircraft C_L 0.568; take-off run at 1000 m about 550 m, 24 % longer (was 525 m, 18 %); exercise wording for the 25.7 m2 wing. The aircraft with 15 332 lb and 940 hp engines is the Jetstream 31, not the Super 31 (EASA data sheet: the Series 3200 has 1020 shp and 7350 kg); renamed in four places, data sheet added to the sources.
- Confirmed on opened pages: 14 CFR 23.2005 and 25.121; trend-line constants in kg (NPTEL lecture after Raymer); data of Dornier 228, L 410, SkyCourier, Y-12, Jetstream 31; King Air length 43 ft 9 in (NASA). The limit load factor 3.0 agrees with the classic Part 23 formula (3.01 at 7440 kg).
- Still unconfirmed: weight and wing area of the Twin Otter 400 (not in the page's column for that version); the friction coefficients C_fe and the segment fractions (textbook values); the year of Torenbeek's book (left out in the list).
- Checker with --ncert --render: OK. No figure is cut off at 390 px.

## ae-design-u3: Wing Loading, Thrust Loading and Powerplant (Jan 2027)
- 6 chapters, 34,092 words, 41 worked examples, 80 exercises, 5 mixed examples and 12 mixed exercises, 12 bank questions with full answers, 14 graphs and charts, 9 3D models. Checker with --ncert --render: OK. No chapter on hold.
- Packet errors: `out` in the packet still has the old 03_Books path (queue.json is right). One of the two syllabi lists wing loading, thrust loading and engines under "Estimation of Wing ..." as its fourth unit, so wing and weight topics next to them belong to other units.
- Rules opened at govinfo.gov, edition year in the text: 14 CFR 25.121 (2026), part 25 (2025), 121.195 (2022), 25.903 and 23.925 (2012), 25.925 (2010), 23.341 (2016). Only the editions named were opened; EASA and DGCA texts were not.
- Statistical factors (take-off 0.2387, landing 0.3455) are from D. Scholz, Preliminary Sizing, which quotes Loftin, NASA RP-1060. The PDF of RP-1060 itself could not be read.
- Not confirmed at a source: Gagg and Ferrar power formula (1.132 sigma - 0.132), the propeller diameter rule 0.56/0.52/0.49 P^(1/4) (it gives 1.91 m for the 1.93 m propeller of the Cessna 172S), tip Mach limit 0.8 to 0.85, airliner bank 25 to 30 degrees, usual centre of gravity range 20 to 30% of the chord, year of Raymer's 7th edition and of Gudmundsson's book (left out in the list).
- Invented or assumed: the trainer, the turboprop and the airliner; the thrust lapse fit of the turbofan (0.212 at Mach 0.78 and 11 km; the published statistics give 0.213); fuel consumption 0.28 kg/(kW h) and 0.070 kg/(N h); inputs of the balanced field calculation. Propeller curves: own blade element momentum calculation.

## Fact check: ae-design-u3, 1 Jan 2027

- Recomputed 440 values in Python. The balanced field lengths (1842 m and 1759 m, step-by-step simulation) and the propeller curves were only judged for plausibility.
- Fixed: data table W/P of the Hansa-NG 98.6 and Cessna 172S 84.6 N/kW; engine thrust for two engines 102.6 kN; the trainer example now uses the climb efficiency 0.70 of the data table (3033 N, T/W 0.281; was 0.62). "Span efficiency" renamed Oswald factor, as in the other books. One line added: some books call P/W the power loading.
- Confirmed on opened pages: 14 CFR 25.107, 25.113, 25.121, 25.125, 25.149, 25.925, 121.195; Gagg and Ferrar formula (same as (sigma - 0.117)/0.883); tip Mach 0.85 (Scholz after Dubs) and about 0.8 for wood (Kitplanes); Hansa-NG brochure, ATR 72-600 factsheet, A320-200 and 737-800 data.
- Still unconfirmed: propeller diameter rule 0.56/0.52/0.49 P^(1/4) (called a textbook statistic; fits the Cessna 172S); airliner bank 25 to 30 degrees and centre of gravity 20 to 30 % of the chord (given as usual values).
- Checker with --ncert --render: OK. No figure is cut off at 390 px.

## ae-design-u4 (Wing, Fuselage and Tail Design), 1 Jan 2027

- Packet: no errors found. The IIT Bombay `where` entry is the whole-course list, not one unit; only its V-n diagram and design loads belong here.
- One airliner (50 t, 110 seats) and one trainer (1000 kg) run through all chapters. Both are made up for teaching; every number was computed in Python.
- Sources opened: NACA TR-824 (1945); 14 CFR 25.337 and 25.561 (2012 print), 25.801 to 25.819 (2010 print), Part 23 (2011 print, the edition with the numeric load factors and gust rules before Amendment 23-64); DGCA CAR-21 through the FAA-India agreement; D. Scholz lecture notes and tail sizing note (2013).
- Not confirmed from a source: the 16 g dynamic seat test of 14 CFR 25.562 (the copy opened was cut off). Current eCFR, EASA and DGCA pages were refused by the network, so the book names the edition it used.
- Left out because not confirmed: Raymer's fuselage length constants and the pitch-up boundary formula.
- The checker insists on "Unit 4" in the page title (browser tab), so it stays there; no other unit or chapter number is shown.

## Fact check: ae-design-u4, 1 Jan 2027

- Recomputed 563 values in Python; lifting-line, Schrenk, fineness ratio, scissor diagram and shear values checked with an own calculation.
- Fixed: low-wing dihedral loss 1.8 degrees (was 1.9); propeller clearance now also gives the 7 inches of the rule; a label of the dihedral figure was cut off at 390 px and was moved. Links added for 14 CFR 25.341, 25.365, 25.562 and 25.841.
- Confirmed on opened pages: 14 CFR 25.337, 25.341, 25.365, 25.561, 25.562 (16 g, 44 ft/s), 25.803, 25.807, 25.815, 25.817, 25.841; DGCA statement on CAR-21 (FAA-DGCA implementation procedures).
- Still unconfirmed: nothing that carries a result; the classic Part 23 values of the V-n diagram come from the 2011 edition cited in the book, which was not opened again.
- Checker with --ncert --render: OK. No figure is cut off at 390 px.

## ae-design-u5 (Landing Gear, Balance and Control Surfaces), 1 Jan 2027

- Packet: all 6 subtopics written in order, no tags. The IIT Bombay `where` entry is a whole-course description listed as unit 1, not this unit, as for the other ae-design units.
- Civil aircraft only. Military topics that design textbooks put under special layout considerations (radar and infrared detectability, vulnerability, fighter weight factors) are left out.
- 6 chapters, 22 figures, 7 of them with a 3D model beside the drawing; 53 worked examples, 107 exercises and 14 bank questions with full answers. Every number comes from Python scripts.
- Checked on an opened source: 14 CFR 25.149, 25.237, 25.473, 25.479, 25.485, 25.493, 25.499, 25.561, 25.723, 25.733, 25.803 and others in a Part 25 reprint (amendments to 25-129); NASA landing gear integration report (1997); FAA-H-8083-1A (2007).
- Not confirmed on an opened source: the approximate group weight factors, tyre statistics and shock absorber efficiency table (standard textbook values); gear load factor 4.5 in the statistical equation; the older 14 CFR 23.473 sink rate formula; 5° rotor burst angle; the 60 % landing factor; about 250 km/h as the border between fixed and retractable gear. The current eCFR text could not be opened.

## Fact check: ae-design-u5, 1 Jan 2027

- Recomputed 607 values in Python; weight and balance tables, loading loop and oleo figure rebuilt.
- Fixed: nose load of the trainer now adds up as printed (10 791 x 0.40/2.10 = 2055 N); tyre of the 90 t airliner 108 cm; fixed or retractable gear: 280 to 370 km/h (150 to 200 knots, Kitplanes) in place of "about 250 km/h" in two places; spread angles of rotor pieces from FAA AC 20-128A (1997) added. Sources added for these and for the old 23.473.
- Confirmed on opened pages: 14 CFR 25.149, 25.237, 25.473, 25.479, 25.485, 25.493, 25.499, 25.561, 25.631, 25.723, 25.733, 25.803 and the old 23.473; ACR-PCR from 28 November 2024 (ICAO; the EASA states apply it later); 60 % landing rule (121.195); Air Midwest 5481; gear load factor 0.7 to 1.5, overturn angle 63 degrees, tyre allowances 7 % and 25 % (NASA report).
- Still unconfirmed: approximate group weight factors, tyre size statistics, absorber efficiencies and the ultimate gear load factor 4.5 (standard textbook values, credited to the textbook).
- Checker with --ncert --render: OK. No figure is cut off at 390 px.

## mm-phys-u1 (Crystal Structure and Crystallography), 1 Jan 2027, first unit of the subject: packet audit

- Packet: the Anna `where` lists of this subject come from "Heat Treatment of Metals and Alloys" (steel transformations for unit 1, case hardening for unit 2), although Bravais lattices, voids, Miller indices and the stereographic projection are credited to it. Its Physical Metallurgy course is the one to compare. Unit 4 has Anna credits but no Anna `where` entry.
- NIT Trichy is credited with all nine subtopics of this unit but has no `where` entry here. The IIT Bombay and IIT Delhi entries are whole-course descriptions repeated in several units. The NIT Surathkal unit 1 list mixes topics of units 1, 3 and 4.
- SRM typing errors: "Leaver rule", "face diagram", "green structure", "cooling car", "Diffusion n in solid".
- Topics that syllabi list but no subtopic names, covered inside the chapters: zone axes, ordered structures and Strukturbericht symbols, silicates and Pauling's rules, quasicrystals, liquid crystals and 2D materials, angles between planes, non-cubic spacings. Unit 5 "Strengthening mechanisms" overlaps mm-mech unit 3. The packet's `out` path is the old 03_Books path.
- Facts checked at a source: change temperatures of Fe, Ti, Zr, Co, Sn, ZrO2, SiO2; lattice constants at 20 C; crystal definition (IUCr); quasicrystal date (Nobel press release); 230 and 73 space groups; 32 point groups.
- Not confirmed at a source: a = 0.2904 nm for alpha iron at 912 C (estimated from mean expansion, given as question data); Shannon radii of Cs+ (CN 8), Si4+ (CN 4); the Wikipedia infobox was used for lattice constants because crystallography.net and janaf.nist.gov are refused by the network settings.
- Also not confirmed at a source: most facts in the "Beyond the syllabus" boxes (dates, database sizes), written from general knowledge.

## mm-phys-u2 (Crystal Defects and Diffusion), 1 Jan 2027

- Packet: the `out` path starts with 03_Books (old layout); the book is in books/nano/mm-phys. The Anna `where` entry is the case hardening unit, so only its use of Fick's laws fits here. The SRM entry mixes in solidification topics. The IIT Delhi and IIT Bombay entries are whole-course lists.
- Chapters: all 9 subtopics, none held. Kroger-Vink notation (point defects) and uphill diffusion (Kirkendall chapter) were added inside chapters because the lists ask for them.
- Checked at a source: the Kirkendall experiment in Shewmon, Diffusion in Solids (1963, archive.org); Darken's weld experiments at 1050 C (AIME Transactions 180, 1949, archive.org); stacking fault energies in three arXiv papers.
- Not confirmed at a source, given as typical textbook values: the critical resolved shear stresses, the D0 and Q table, the stacking fault energies of brass and austenitic steel. ASTM E112 (2025 edition) was seen only in search results; IS 4748:2021 and ISO 643:2024 come from the batch brief.
- Left out because no source could be opened: temperature and total time of the 1947 Kirkendall run, and the vacancy energy measured by Simmons and Balluffi.

## mm-phys-u3 (Solid Solutions and Phase Diagrams), written 1 Jan 2027

- Packet: 9 chapters, used as given. The `where` lists also name topics of other units (diffusion, nucleation, heat treatment, TTT and CCT curves, shape memory); they were not taught here. Typos in the lists: "Leaver rule", "face diagram", "Ooling curve", "cooling car". MLL2004 is listed under IIT Delhi; please check.
- Values used: Fe-C 1493/1147/727 °C with 0.09, 0.17, 0.53, 2.14, 4.3, 0.76, 0.022 and 6.70% C, the same as in the other phase diagram books; Cu-Pb monotectic 955 °C and 37.4% Pb.
- Not confirmed at a source: 87% Pb for the second liquid of the Cu-Pb monotectic; K-Zn and Na-Zn as syntectic examples; the solubility limits in copper of Zn, Al, Be, Sn and Pb in the Hume-Rothery figure; the Cu-Al eutectoid (565 °C), Pt-Ag peritectic and Al-Zn monotectoid compositions, given in questions as data; the Cu-Au minimum near 910 °C. The NIST phase diagram pages could not be opened (network settings).
- Cu-Ni, Ag-Cu and Fe-C curves are calculated from published energy models; the ternary system is made up, and the book says so.

## mm-phys-u4 · Nucleation, Growth and Solidification (checker OK)
- Packet: no errors found. It has no `where` lists, so depth and wording follow the standard textbooks and common Indian exam question kinds.
- Books and standards checked: Porter/Easterling/Sherif 4th ed. 2021; Raghavan 3rd ed. 2015; Dantzig/Rappaz 2nd ed. 2017; IS 2763:1999 (reaffirmed 2024) and IS 12938:1990 opened; IS 4748:2021 rests on ISO 643:2019; silicon partition coefficients from a 1978 NASA report.
- Not confirmed at the original source: Turnbull's 1950 interface energies and largest undercoolings (given as textbooks quote them); Ransley and Neufeld's 1948 hydrogen solubility equations (widely quoted); the dates of Ehrenfest 1933 and Buerger 1951 and the name of the Dash neck.
- Chosen example values, said so in the text: diffusion data, interface constants, arm spacing law, eutectic spacing constant, chosen nucleation and growth rates of the TTT example.

## mm-phys-u5 (Solid-State Transformations and Annealing), 2 Jan 2027

- New book: 9 chapters, 37 figures (11 of them with a 3D model beside the drawing), 70 worked examples in the chapters and 5 mixed, 116 exercises in the chapters and 12 mixed. All numbers computed in Python. Checker: OK with --ncert --render.
- Packet: titles, order and ids fit. Some topic lists in `where` belong to other units: one syllabus gives steel heat treatment here (Unit 6 in our split), another gives crystal defects and diffusion (Unit 2), and another solution thermodynamics and phase diagrams (Unit 3). No syllabus gap was found inside the nine chapters.
- Figure choices: computed curves (solvus, cutting and looping, ageing at three temperatures, regular solution G-X with binodal and spinodal, growth rate, order parameter, Koistinen-Marburger, stress-temperature, cold work, Read-Shockley, JMAK, grain growth with Zener limit, Hall-Petch, Ashby-Orowan) give their input values in the caption. Sketches say that they are sketches.
- Checked at an opened source: theta-series lattice parameters, Guinier 1938, copper solubility near the eutectic, massive transformation in Cu-Zn, Cu3Au ordering at 390 C, martensite shape strain and the Koistinen-Marburger equation, NiTi lattices, superelastic limits, the no-recrystallisation temperature formula, the Ashby-Orowan equation.
- Not confirmed at a source: the M_s formula of Andrews, the lattice formulas of Fe-C martensite, solvus values below the eutectic (0.45 wt% at 300 C), CuZn ordering at about 460 C, Hall-Petch constants, factors for Mn and Si in solution, interface energy ranges, the 0.324 J/m2 boundary energy of aluminium, precipitation sequences of alloys other than Al-Cu, and the years of the Cahn and Hillert theories. The edition of Raghavan is not given for the same reason. No Indian Standard is quoted.

## mm-phys-u6 (Heat Treatment of Steels and Alloys), new book, 1 Jan 2027

- Packet: all 9 subtopics written, in packet order. Notes on the data: one syllabus list names "tempering" twice; the packet's `out` is the old 03_Books path (the queue path was used); one matched course is a phase-equilibria course that fits this book only through "TTT diagram of steel".
- Standards, edition in force from the BIS MTD 22 list (1 Jan 2027), with the open copy actually read: IS 13417:2024 (read 1992), IS 3848:2024 (read 1981), IS 6416:2022 (read 1988), IS 13655:1993, IS 12366:1988 and IS 8860:1978 (all reaffirmed 2023), IS 14598:1998. The newest editions of IS 13417, 3848 and 6416 could not be read; the sources section says so.
- TTT diagram: one teaching diagram for 0.8 % C steel, used by every example. It passes through the start and finish times at 704, 649 and 566 °C in NBS Monograph 88 (1966); the rest follows the usual shape. The CCT curves are computed from it with Scheil's rule (fully pearlitic below 37 °C/s, critical rate 133 °C/s).
- Not confirmed at a source this session (standard literature values): Andrews M_s, Steven-Haynes B_s, the Ac1 and Ac3 formulas, Koistinen-Marburger 0.011, the ASTM A255 hardenability factors, pearlite spacing and strength relations (S ΔT = 8.0 µm K; 139 + 46.4/S MPa), the Zener growth data, Harris depth formula, carbon activity and CO/CO2 constant, diffusion coefficient of carbon in austenite, Hollomon-Jaffe C = 20, tool-steel, Cu-Be and nickel-alloy temperatures.
- Numbers: all computed in Python; the printed sums were evaluated again from the finished page (397 sums; the one slip found, a last digit, was corrected).
- Figures: 38, of which 7 are turning models (pearlite colony, quench tank, Jominy rig, BCT cell, induction coil, pit furnace, graphite shapes), each with its flat drawing beside it. All drawn for this book, no photographs.
- Viewer: the print stills of the flat drawings lost their arrowheads. `el.printAll` copies the drawing with `dg.cloneNode(true)`; the copy's `url(#id)` then finds the marker in the original drawing, which print CSS hides, so no arrowhead is drawn. Fixed here by one added statement after `c.dataset.step=i+1;`: `c.innerHTML=c.innerHTML.replace(/( id="|url\((?:&quot;)?#)/g,'$1p'+i);`. Tested on the project drafts of 1 Jan 2027: ae-prop-u3, me-power-u5 and ch-model-u6 have the fault.

## Fact check: Physical Metallurgy and Phase Transformations (mm-phys-u1 to u6), 1 Jan 2027

How: every printed sum was evaluated again from the page text, and the worked examples, exercises, mixed questions and bank answers were recomputed in separate Python from the numbers in the questions (sums read / answers recomputed: u1 263/145, u2 405/94, u3 371/192, u4 363/234, u5 348/219, u6 408/167). The full text of all six books was read for definitions, formulas and contradictions. Checker with --ncert --render: OK for all six. Phone width 390 px: nothing runs out of the page. Print view: arrowheads are present in all six; only u6 makes printed copies of its flat drawings, and it already has the id fix.

Fixed
- u1: the 0.3647 nm of gamma iron is now marked as the value at 912 C; "BCC iron takes more volume for each atom" now says "at the same temperature".
- u2: doubling of D near 1000 K with 200 kJ/mol needs about 30 K (was 29 K); the example with Q = 124 kJ/mol for aluminium now explains why the table has 144.
- u3: solubility of silver in copper 4.9 at% (was 4.5; figure, question and answer); critical temperature for 25 kJ/mol 1503 K (was 1504); the peritectoid is written alpha + gamma -> beta in the summary and the bank, as in the chapter.
- u4: solubility limit of copper in aluminium 5.65 % (was 5.64, four places), as in u5 and u6; the boundary carbon contents of the ferrite growth example are now given as assumed values.
- u5: no change.
- u6: bainite after 300 s is 70 % (was 71 %); eutectic temperature 1147 C (was 1148), as in u3; process annealing of a door panel 650 to 700 C (was 700 to 800, above the range in the chapter and above A1); carbon formula for D_I limited to 0.55 % C and the nickel factor to about 2 %; the Hall-Petch constant 17.4 explained against the 0.74 MPa root m of u5; the table of equivalent Jominy distances marked as an estimate; two lines about what is "often asked" taken out.

Confirmed at a source that was opened: Andrews M_s and Koistinen-Marburger 0.011 (Cambridge MAP pages); Steven-Haynes B_s (Total Materia); D_I factors (Metallurgical Engineers Handbook page; the factors of the ASTM A255-10 sample example agree); S dT = 8.02 um K (abstract, Springer BF03161825); c/a = 1 + 0.045 C (arXiv 2002.01142); beta brass ordering 741 K (arXiv 0705.4382); Cu-Pb second liquid 87 % Pb (phase diagram textbook chapter); K-Zn syntectic (himikatus.ru); silver in copper 4.9 at% (Springer s11669-020-00781-w); interface energy ranges, 0.324 J/m2 for Al and 0.625 J/m2 for Cu (textbook table); Hall-Petch 70 MPa and 0.74 MPa root m for mild steel (Wikipedia); IS 210:2009, 1865:1991, 14329:1995, 3848:2024, 6416:2022, 4748:2021, 13417:2024, 12366:1988, 8860:1978, 13655:1993, 14598:1998 (BIS lists). ASTM E112-25 is listed in the ASTM store (search result).

Still not confirmed at a source
- u1: a = 0.2904 nm of alpha iron at 912 C; radii of Cs+ and Si4+; facts in the "Beyond the syllabus" boxes.
- u2: critical resolved shear stresses, D0 and Q table, stacking fault energies (given as typical values).
- u3: Na-Zn syntectic; limits in copper of Zn, Al, Be, Sn and Pb; Cu-Al eutectoid, Pt-Ag peritectic, Al-Zn monotectoid data; Cu-Au minimum.
- u4: Turnbull's interface energies and undercoolings; Ransley and Neufeld's equations; dates of Ehrenfest and Buerger; IS 2763:1999 and IS 12938:1990 were not found in the lists opened.
- u5: separate a and c formulas of martensite and the austenite one; solvus values below the eutectic; factors for Mn and Si in solution; sequences of alloys other than Al-Cu; years of the Cahn and Hillert theories.
- u6: Ac1 and Ac3 formulas; 139 + 46.4/S; Harris depth; carbon activity (the CO/CO2 constant agrees with a standard free-energy equation); D of carbon in austenite; Hollomon-Jaffe C = 20 for all steels (one page gives 15 to 21); tool-steel, Cu-Be and nickel-alloy temperatures; the newest editions of IS 13417, 3848 and 6416 were not read.

## mm-thermo-u1 · Thermodynamics and Kinetics of Materials, Foundations: Laws of Thermodynamics
- 9 chapters, 37 figure blocks (27 drawings and graphs, 10 drawing-and-3D pairs), 10 3D models, 67 examples and 133 exercises with the mixed set. Checker with --ncert --render: OK.
- Packet, Anna (ML3302): the `where` entry for units 1, 2 and 3 is always the college's unit 3 (auxiliary functions); its own units on the first and second laws are missing.
- Packet, IIT Delhi, IIT Bombay and NIT Surathkal: the `where` entry is the whole-course topic list (40, 25 and 40 topics), repeated for every unit, unit number 1, empty title. Surathkal's free energy function tables and Ellingham diagrams therefore show up under unit 1.
- Packet, unit 6: its subtopics are credited to IIT Bombay (Process Kinetics and Transport), but that course has no `where` entry there (only NIT Trichy has).
- SRM and IIT Madras are in `taught_at` but have no comparable course listed; SRM's "Thermodynamics of Nanoscale Systems" is a different course.
- "Adiabatic flame temperature" sits in unit 3 although it needs only Hess's and Kirchhoff's laws of unit 1.
- Spelling in the packet: "Auxillary" (Auxiliary), "Clayperon" (Clapeyron), "Kirchoff" (Kirchhoff).
- Not confirmed at an opened source, so given in the book as data ("Take ..."): heat capacity equations of Cu and O2; expansion coefficient and compressibility of Cu and Al; densities of Al at melting; Pt100 constants; heat of combustion of benzoic acid; mean heat capacities and some fusion and vaporisation heats in exercises; electronic heat capacity constants of Al and Ag.

### Fact check of mm-thermo-u1, 1 Jan 2027
- All worked examples, exercises and long answers were read and worked again in Python from the numbers in the question (178 answers with numbers); units, rounding and figure numbers compared with the text.
- Fixed: fixed the limestone kiln exercise (heat was given for a tonne of limestone, not of CaO: now 3182 MJ and 235 kg of coke, was 1783 MJ and 132 kg); the sentence that called the heat of formation "almost the bond strength"; copper Debye temperature now 344 K everywhere; two printed roundings (262.65 K, 1.938 mJ); the Helmholtz function is A, as in the next unit; the entropy loss of oxides is given as 130 to 220 J/K per mole of O2, in line with the Ellingham unit (was "always near 200"); year of Upadhyaya and Dube.
- Confirmed: Pt100 constants, electronic heat capacity constants of Al, Ag and Cu, liquid density of Al (about 2.37). Still given as data, not confirmed: Cp equations of Cu and O2, expansion and compressibility of Cu and Al, solid density of Al at melting, heat of combustion of benzoic acid.
- Source pages on sites that this network refuses could not be opened again. Print view: arrowheads are complete beside the 3D models. Checker with --ncert --render: OK.

## mm-thermo-u2 (Free Energy and Phase Equilibria), 1 Jan 2027

- New book: 6 chapters, 24 figures in the page (20 drawings and 4 models you can turn: two vessels, the three G sheets of CO₂, graphite and diamond, G–X–T of copper–nickel), 43 chapter examples and 72 exercises, mixed set 5 and 11, question bank of 12 with full answers.
- Syllabus data: in the packet, IIT Delhi, IIT Bombay and NIT Surathkal list their whole course as unit 1, so most of their topics belong to other units. The Anna list mixes in third law, Hess's law, heat capacity models and equilibrium constant topics, which belong to the units on the laws and on reaction equilibria. Fugacity and activity are only named here.
- The phase rule is written F = C − φ + 2, so that P stays free for pressure; the book says that most books print P.
- Not confirmed at a source (the sites with the tables were refused by the network: janaf.nist.gov, webbook.nist.gov, srd.nist.gov, nvlpubs.nist.gov, pubs.usgs.gov, iapws.org, nptel, ocw.mit.edu, doitpoms.ac.uk, chem.libretexts.org, andrew.cmu.edu): heat of grey → white tin 2.09 kJ/mol and densities 5.77 and 7.29 g/cm³; α → γ iron 900 J/mol and −0.075 cm³/mol; expansion of lead on melting 3.5 %; densities of solid Al (2.55) and Bi (9.70) at the melting point; expansivity, compressibility and heat capacity of Cu, Al, Fe, Sn, Pb and Hg; van der Waals a of CO₂ 0.364. They are given as data in the questions.
- Chosen for teaching: the heats of CO₂ (25.6 and 16.6 kJ/mol, lines within about 4 % of reference equations), the ideal Cu–Ni and Bi–Cd models, and Ω = 29 and 14 kJ/mol in the eutectic figure.

### Fact check of mm-thermo-u2, 1 Jan 2027
- All worked examples, exercises and long answers were read and worked again in Python from the numbers in the question (113 answers with numbers); units, rounding and figure numbers compared with the text.
- Fixed: fixed the vapour pressure of zinc at 800 K in the mixed set (387 Pa contradicted the book's own equation: now 336 Pa, answer -38.7 kJ/mol, was -39.6); added one sentence that links the work sign here (work on the system) to the one in the unit on the laws (work by the system).
- Confirmed: densities of grey and white tin, heats of fusion of Sn and Pb, liquid density of Pb; the van der Waals constant of CO2 was seen only as 3.6 L2 atm-type value, which fits 0.364 SI. Still given as data: heat of grey to white tin, alpha to gamma iron, expansion of lead on melting, solid densities of Al and Bi at melting.
- Source pages on sites that this network refuses could not be opened again. Print view: arrowheads are complete beside the 3D models. Checker with --ncert --render: OK.

## mm-thermo-u3 (Reaction Equilibria and Ellingham Diagrams), 1 Jan 2027

- Packet: no errors found in the unit's topics; only its old output path (03_Books/...) differs from queue.json.
- Data: the lines, heat contents and free energy functions are fits to or values from the NASA polynomials (NASA TM-4513, read through Cantera). FeO and Fe3O4 use assessed wüstite values, because the NASA entry for stoichiometric FeO gives wrong Fe-O-C equilibria. Flame temperatures of methane (2326 and 2224 K in air, 5166 and 3050 K in oxygen) agree with a published calculation (arXiv 2503.11826).
- Not confirmed at a source: the year of Le Chatelier's rule (left out of the book); the wüstite and magnetite line coefficients against the original assessment; the ZnO heat capacity equation. The Gibbs energy of Ca2SiO4 formation in the Pidgeon example is marked "assume".

### Fact check of mm-thermo-u3, 1 Jan 2027
- All worked examples, exercises and long answers were read and worked again in Python from the numbers in the question (126 answers with numbers); units, rounding and figure numbers compared with the text.
- Fixed: two printed roundings (ln 1.0417; 151.3 g of scrap), so that the printed steps give the printed answers.
- Confirmed: heat of formation and entropy of ZnO, 1944 for Ellingham. Still given as data: the lines of wustite and magnetite against the original assessment, the Cp equation of ZnO, the assumed Gibbs energy of Ca2SiO4.
- Source pages on sites that this network refuses could not be opened again. Print view: arrowheads are complete beside the 3D models. Checker with --ncert --render: OK.

## mm-thermo-u4 (Thermodynamics of Solutions), batch 3, 1 Jan 2027

- Packet: the 7 subtopics are in a good order and belong to this unit. Three `where` entries (IIT Delhi, IIT Bombay, NIT Surathkal) are whole-course lists, not lists for this unit. The Anna University list also holds the phase rule, Ellingham diagrams and free-energy diagrams, which other units of this subject own. One syllabus lists polymers: Flory-Huggins is covered briefly in the regular solutions chapter.
- Data read at their source: liquid Mn vapour pressure from NIST-JANAF gas data; Zn, Ag, Cu from the Alcock equations; K_N and the e_N and r_N values from ISIJ Int. 61 (2021); K_H from Tetsu-to-Hagane 52 (1966); hydrogen in aluminium from Metals 10 (2020) 368; e_S values from PMC7512372; Si from ISIJ Int. 54 (2014); C and O from ISIJ Int. 53 (2013).
- Not confirmed: measured subregular parameters of Al-Zn (the database site could not be opened), so the subregular example uses a model alloy. K = 500 for [C] + [O] = CO at 1873 K is a rounded value given as data in the question. The remark that flat steels hold 40 to 80 ppm N is general knowledge without a source. Not used: the e_H values of the 1966 paper, which did not agree with each other.
- All alloys called A and B are model alloys with made-up data.

### Fact check of mm-thermo-u4, 1 Jan 2027
- All worked examples, exercises and long answers were read and worked again in Python from the numbers in the question (135 answers with numbers); units, rounding and figure numbers compared with the text.
- Fixed: the unsourced remark that steels may hold only 40 to 80 ppm N is now an assumed order limit of 60 ppm; year of Upadhyaya and Dube.
- Still given as data: K = 500 for [C] + [O] = CO. The subregular alloy is a model alloy.
- Source pages on sites that this network refuses could not be opened again. Print view: arrowheads are complete beside the 3D models. Checker with --ncert --render: OK.

## mm-thermo-u5 (Electrochemical Cells, Surfaces and Slags), 1 Jan 2027
- 7 chapters, 27 figures, 5 of them with a 3D model (oxygen probe, surface atoms, fcc cell with defects, silicate network, ladle). Every example computed in Python.
- Packet: `out` still has the old 03_Books path. Two `where` lists are whole-course lists, so they also name topics of other units. Sieverts' law and residual gases belong to the Thermodynamics of Solutions unit; this book only points to it.
- Given as question data, not confirmed at a source: oxygen in iron under pure FeO (log = -6320/T + 2.734), the Mn constant (6440/T - 2.95), the Si constant at 1873 K, the phosphorus ratios 90 and 45, the surface tension fit of iron with oxygen, the interaction terms of Cu-Ni.
- Sulphur: the constant in log L_S depends on the data set; the book uses -408/T + 1.117 and says so.
- AlO2(-) is used as the alumina anion in the Temkin example. Some textbooks use AlO3(3-), which changes the answer a little.

### Fact check of mm-thermo-u5, 1 Jan 2027
- All worked examples, exercises and long answers were read and worked again in Python from the numbers in the question (135 answers with numbers); units, rounding and figure numbers compared with the text.
- Fixed: aluminium vacancy example: data changed to 2.2e-4 and 6.6e-4, so that it gives 9.0e-4 at the melting point like the next example on aluminium (it gave 3.3e-4); silver bar exercise: realistic practice values, answer 1.8e-4 (was 5.4e-4); notes that heats of fusion of Cu and Ni, the C + CO2 line and the standard potentials of the Pourbaix chapter differ slightly from the values in other units or chapters; note on AlO3(3-) in the Temkin example (0.137 instead of 0.140); slag constants are now called data; year of Upadhyaya and Dube.
- Confirmed: IS 16714 is the Indian standard for GGBS, E0 of Cu 0.337 and Fe -0.440 V. Still given as data: oxygen in iron under FeO (-6320/T + 2.734), Mn constant (6440/T - 2.95), Si constant at 1873 K, phosphorus ratios, surface tension curve of iron, Cu-Ni interaction terms, dates of Thermo-Calc and FactSage.
- Source pages on sites that this network refuses could not be opened again. Print view: arrowheads are complete beside the 3D models. Checker with --ncert --render: OK.

## mm-thermo-u6 (Kinetics of Reactions and Transport), 1 Jan 2027

- New book: 7 chapters, 28 figures, 8 models that turn, 47 chapter examples and 90 exercises, 5 mixed examples and 12 mixed exercises, 12 long questions with full answers. Checker with --ncert --render: OK. No chapter on hold.
- Packet: `out` holds the old 03_Books path; the path in queue.json was used. Only one syllabus entry lists this unit; its title is empty and "First" is cut off from "First, second and third order reactions". The viscosity, boundary layer and heat and mass transfer topics come from a second course that the packet's `where` does not show.
- Numbers computed in Python. Rate data marked "assumed" in the questions are practice values, not plant data.
- Not confirmed at the source: the Ergun 1952 paper and the Ranz-Marshall paper (constants taken from teaching pages and textbooks), the exact aluminium values in Assael et al. 2006 (the book says "about"), and the edition of Upadhyaya and Dube (none is given).

### Fact check of mm-thermo-u6, 1 Jan 2027
- All worked examples, exercises and long answers were read and worked again in Python from the numbers in the question (128 answers with numbers); units, rounding and figure numbers compared with the text.
- Fixed: height of the steel in the RH vessel is nearly 1.5 m, as in the unit on solutions (was 1.45 m); year of Upadhyaya and Dube. No answer was wrong.
- Confirmed: Ergun equation (1952, 150 and 1.75), Ranz-Marshall equation (1952, Re up to 200), the three hydrogen pilot projects with 347 crore rupees, dates of the Arrhenius, collision and transition state theories. Still not confirmed: the aluminium viscosity in Assael 2006 (the book says about).
- Source pages on sites that this network refuses could not be opened again. Print view: arrowheads are complete beside the 3D models. Checker with --ncert --render: OK.

## mm-mech-u1 (Elasticity, Plasticity and Yielding), 1 Jan 2027

Packet data of Mechanical Behaviour of Materials (first unit of the subject):
- NIT Surathkal (nitk) is cited for subtopics of units 1 and 2 but has no `where` entry there, and unit 6 has none either. Unit 4 lacks `where` entries for NIT Trichy and NIT Calicut, unit 5 for NIT Calicut.
- The IIT Delhi, IIT Bombay and NIT Calicut `where` entries are whole-course lists repeated in every unit, with empty titles and the unit number always 1.
- IIT Madras is in `taught_at` with a course name but not in `syllabi_compared`.
- The IIT Bombay list has run-together topics ("Torsional deformation Stress tensor Strain tensor Plane stress and strain").
- The nitk entry for units 4 and 5 titled "Introduction to linear elastic fracture mechanics" mixes in fatigue topics.
- Gaps: bending of beams (shear force and bending moment diagrams), axially loaded members and the theoretical cohesive strength are in one list each, but no subtopic of the subject covers them. Isostress and isostrain loading and non-linear elasticity have no subtopic of their own; they are in the chapter on anisotropic elasticity.
- `out` in the packet still has the old 03_Books path.

Book notes:
- Elastic constants of Cu, Al, Fe and Nb, the KCl and NaCl data and the Johnson-Cook constants of copper are from the three arXiv papers named in the sources. Editions of Indian Standards are from the BIS MTD 3 list dated 1 Jan 2027. Limits for hardness dents were read in IS 1500:2005 and IS 1501:2002, not in the editions in force, and the book says so.
- Typical ranges (E by bond type, strain rates by process, m by temperature range) are textbook values, not checked against one source. Taylor and Quinney 1931: only the title of the paper was confirmed.
- No real exam papers were at hand, so question kinds come from the syllabus lists and standard textbook exercise types.

## mm-mech-u2 (Dislocations and Plastic Deformation), 1 Jan 2027

- Packet: all 8 subtopics written in order; no error found in the chapter list. `where` entries of the IIT type are whole-course descriptions, and the Manipal and NITK "course_used" entries are fatigue courses that do not cover this unit.
- Values: one table of G, nu and lattice parameters is used in every chapter. Elastic constants are rounded handbook values; lattice parameters agree with WebElements to about 0.02 %. Stacking fault energies: Cu 45, Ag 16, Ni 125 mJ/m2 (Hirth and Lothe values), Al 166 (Murr); other books give other values.
- CRSS values from Schmid and Boas, Plasticity of Crystals, table of pure metals (kg/mm2 converted to MPa).
- Computed figures: stress maps, edge-edge force, pile-up spacings, and the Frank-Read shapes (stages 4 and 5 by front tracking at 5 times the critical stress, equal speed in all directions; said in the caption).
- Not confirmed on an opened page: the sizes quoted in "Beyond the syllabus" (TWIP steels about 20 to 40 mJ/m2, size effect below about 1 micrometre) and the grain size of 10 to 20 nm at which Hall-Petch fails.

## mm-mech-u3 (Strengthening Mechanisms), new book, 1 Jan 2027

- Six chapters, 44 worked examples and 80 exercises in the chapters, 5 and 12 in the mixed set, 12 long answers written in full, 25 figures, seven 3D models (rolling pass, pile-up at a boundary, solute atoms in a cell, Orowan bowing and cutting, Bain change, fibre composite, Cottrell atmosphere).
- Packet: the Manipal entry "Cyclic strain hardening and softening" comes from its fatigue topic and belongs to the fatigue unit, not to strain hardening. The IIT Delhi, IIT Bombay and NIT Trichy entries are whole-course lists. The packet's `out` path is the old 03_Books path; queue.json is right.
- Symbols: the ASTM/ISO grain size number is written A, because G is the shear modulus; the book says so.
- Sources opened: Hall-Petch constants and the limit near 10 to 20 nm (Cordero, Knight, Schuh, MIT DSpace); Al-4Cu ageing data (arXiv:1804.09634); strain ageing fit (arXiv:2207.11317); ferrite formula 35 + 58 Mn + 17.4/sqrt(d) (NIST IR 3992); martensite cell sizes (Roberts 1953, quoted in ISIJ Int. 64(2)); IS 513:2008 and IS 1786:2008 texts at archive.org; BIS MTD 3 list for IS 1608 (Part 1):2022 and IS 15756:2022.
- Kept as typical textbook values, not confirmed on a source: solvus points of Al-Cu below 300 C, hardening slopes G/300 and G/10 000, alpha 0.2 to 0.5, the brass constants 70 MPa and 0.31 MPa sqrt(m), the 700 in Fleischer's formula, solubility limits of carbon in iron. Strengths in the TMT bar, fibre and cutting examples are marked as given or assumed.

## mm-mech-u4 (Fracture and Fracture Mechanics), written 1 Jan 2027, Opus 5.6

- Packet: all 9 subtopics are chapters in packet order. The `out` path in the packet is the old 03_Books path; queue.json was used. One college list for this unit is a whole fatigue and fracture course, so its fatigue topics were left to the fatigue unit. R-curves, CTOD and the J-integral are taught in few syllabi but carry no "advanced" tag.
- Checked at the source: IS 1757 (Part 1):2020, IS 1598:2024, IS 10180:1982 and IS 17151:2023 in the BIS list of committee MTD 3; the Charpy and Izod bar sizes in IS 1757:1988 and IS 1598:1977; the glass fibre table in Griffith (1921); the numbers on welded ships in the board report of 1946; the eyebar case in the NBS reports 9981. ISO 148-1:2016 is in force, with a new edition at the final draft stage.
- Not confirmed at a primary source (sites closed to this machine): two eyebars in each link and no toughness test in the specification of the Point Pleasant bridge; the detailed rules of ASTM E399, E561 and E1820 (60 % limit in precracking, 10J/σ_Y, 0.2 mm offset) and the CTOD formula of BS 7448-1:1991, given from standard textbooks' content; typical K_Ic values are marked as typical. The edition years of ASTM E399-24, E1820 (2025) and the textbook editions come from search listings. The 1946 report prints both 15 and 16 January 1943 for the Schenectady, so the book says January 1943.
- No chapter on hold. Figures: 33 drawings and 8 models, all original; no photos.

## mm-mech-u5 Fatigue of Materials (Opus 5.6)
- 9 chapters, 33 figures (7 of them 3D models beside the exam drawing), 62 worked examples, 124 exercises, 14 long questions with full answers. Checker with --ncert --render: OK. No chapter on hold.
- Every number computed in Python. Many examples share one steel with assumed teaching data (E 207 GPa, yield 760, tensile 900, sigma_f' 1350, b -0.09, eps_f' 0.65, c -0.60, K' 1440, n' 0.15 MPa); the book says so.
- Checked on the BIS MTD 3 list: IS 5075:2023, IS 5074:2023, IS 17143:2023, IS 18795:2024, IS 16842:2022, IS 17145 (Parts 1 and 2):2019, IS 17147:2019. Elber's U = 0.5 + 0.4R (2024-T3, R from -0.1 to 0.7) checked in DTIC ADA236760.
- Not confirmed on an opened source: the fits for Peterson's and Neuber's notch constants; the typical Paris constants for three steel classes; the text of 14 CFR 25.571 (title only); the details of Aloha Airlines Flight 243 beyond date and aircraft type; the history dates of Goodman, Gerber, Soderberg, Basquin and Neuber. The Comet test figures are from Wikipedia.
- Packet: no wrong subtopic found. Two of the college entries are whole-course lists, and one mixes in fracture mechanics topics that belong to the fracture unit.

## mm-mech-u6 (Creep and High-Temperature Deformation), new book, 1 Jan 2027

- Packet: all 8 subtopics written in packet order. Three `where` entries (the two IIT entries and NITT) list a whole course or half a course, not this unit, so they give the topics but not the depth. The packet's `out` path uses 03_Books; the book is at books/nano/mm-mech as in queue.json.
- Question kinds: every kind listed for the chapters has a worked example. No syllabus gap found; stress relaxation (not a subtopic) is taught in the testing chapter and worked in the mixed examples.
- Checked at the source: ISO 204:2023 temperature limits; IS 17795:2025 (first revision, replaces IS 17795:2022 and IS 3407 Parts 1 and 2:1983); ASTM E139-24 as current edition; Larson and Miller 1952; C above 40 for 2.25Cr-1Mo; Alloy 617 corner (0.1, 0.1); superplastic elongations of 1950 % and 7550 %; CMSX-4 about 70 % gamma prime, 3 % Re and rafting; the 800 MW AUSC demonstration plan.
- Not confirmed at a source: nickel map constants other than A = 3.0e6 and the core diffusion Q of 170 kJ/mol (standard values; all are printed beside the map); the (0.3, 0.3) corner, stated as assumed; the "highest temperature" bar chart, stated as rounded guide values; textbook edition years. Master curve, Larson-Miller values of the cast alloys and test data in examples are made up for practice.
- Figures, default and choice: creep curve alone -> strain and rate one above the other; list of mechanisms -> atom paths in one grain; copied Ashby map -> two nickel maps computed for 100 and 10 micrometres; box diagram of the machine -> turnable model beside a section drawing; one parameter plot -> Larson-Miller fan beside Sherby-Dorn parallel lines; photo of a blade -> turnable blade with three grain structures.
- Network settings refused: defmech.engineering.dartmouth.edu (curl), osti.gov, nrc.gov, inldigitallibrary.inl.gov. The book does not depend on them.

## Fact check: Mechanical Behaviour of Materials (mm-mech-u1 to mm-mech-u6)

Checked on 1 January 2027 on Opus 5.6. Every book was read in full. The set-up and answer of every worked example, exercise and bank answer were worked again by hand from the question, and the printed calculation steps of all six books (2265 steps) were evaluated again in Python (the last third of mm-mech-u6 also from the question data, 107 results). Apart from the points below, no answer was wrong.

- mm-mech-u1. Fixed: the two yield loci differ most in pure shear and also where one stress is half the other (the figure named pure shear only); the rolling answer now prints 131.8 and 152.2 MPa so that the printed steps give 9860 N per mm; claims about what examiners or universities ask were removed.
- mm-mech-u2. Fixed: the greatest twinning strain of magnesium is 6.7 % everywhere (6.4 % was the small-strain value); theoretical shear strength has one symbol set, tau_th = Gb/(2 pi h), in chapter, summary and bank; tau_c and tau_CRSS are tied together; the reason why a[001] is sessile in BCC is stated correctly. Confirmed: TWIP steels at 20 to 40 mJ/m2 (from an encyclopedia article).
- mm-mech-u3. Fixed: the description of the strain ageing figure said 4 %, the curve and caption 4.6 %; unsourced claims about universities removed.
- mm-mech-u4. Fixed: Charpy energy in the summary uses R as in the chapter; the tie-rod answer spoke of a crane that is not in the question. Confirmed in the 1946 ship report: 4694 ships, 970 with fractures, 24 with the strength deck cracked through, eight broken in two (four of them lost), Schenectady in January 1943. Confirmed in an engineering magazine: two eyebars in each link at Point Pleasant.
- mm-mech-u5. Fixed: critical length in the description of the inspection figure is 132 mm; one spelling of ratcheting; ISO 12106, 12107 and 12108 printed without a gap. Confirmed: Comet test figures and the Aloha accident (encyclopedia articles), Basquin 1910.
- mm-mech-u6. Fixed: two unsourced exam claims. Confirmed: temperature limits in the sample of ISO 204:2023; IS 17795:2025 supersedes IS 17795:2022 and IS 3407 Parts 1 and 2:1983 (BIS record); Larson-Miller constant 41.5 in the open article the book links; corner (0.1, 0.1) for Alloy 617 in an open journal article.
- Standards: all Indian Standards of the mechanical testing committee named in the books agree in number, year and ISO partner with the BIS list dated 1 January 2027. The committee list still shows IS 3407, although the BIS record of IS 17795:2025 names it as superseded.
- Not confirmed, kept as typical, assumed or textbook values: u1 ranges of modulus, strain rate and m; u2 size effect below about 1 micrometre; u3 hardening slopes, alpha range, brass constants, the factor 700 and solvus points below 300 C; u4 the numbers taken from ASTM E399, E561, E1820 and BS 7448-1 (the texts are not free); u5 constants of Peterson and Neuber, Paris constants, the dates of Gerber, Goodman, Soderberg and Neuber, the text of 14 CFR 25.571 (title only); u6 nickel map constants, the corner (0.3, 0.3) and the guide temperatures of the alloy families.
- Print: flat drawings beside the 3D models keep their arrowheads in all six books; no book needed the marker repair (u5 already has it).
- Checker with --ncert --render: OK for all six.

## mm-char-u1 (Optical Microscopy and Metallography) new book, 1 Jan 2027; packet audit for Materials Characterization

- 9 chapters, all from the packet. Checker with `--ncert --render`: OK. No chapter on hold.
- Packet errors, whole subject:
  - IITM is in `taught_at` and `main_course_at` but has no `where` row and is not in `syllabi_compared`.
  - The `where` rows of IITD, IITB and NITC are whole-course lists placed under unit 1 with empty titles, so they look like unit lists.
  - NITK: its unit 2 mixes X-ray diffraction and microscopy and lists no specimen preparation, though the specimen-preparation subtopic is marked for it.
  - NITC: its list says only "Different modes of operation" and "Sample preparation for SEM and TEM", which is weak support for the phase-contrast and optical specimen-preparation subtopics.
  - `course_names` holds courses of other subjects: SRM "Geosynthetic Behaviour…", NITT "Pavement Material Characterisation", NITC "Characterisation of Construction Materials", NITK "Surface Modification…".
  - `aka` "Electron Microscopy" is too broad; it names only part of this subject.
  - Anna list: "Field ion microscopy (FIB)" is a slip; FIB is focused ion beam, field ion microscopy is FIM.
  - SRM: LEED and RHEED sit in its TEM unit, and the `where` row of unit 5 does not show this.
- Syllabus gaps (listed by Anna or SRM, no subtopic of their own): macro examination, high temperature microscopy, light and matter with Rayleigh scattering, light sources, shape analysis, modulation contrast, breaking the diffraction limit. The book covers them inside the nearest chapter.
- Not confirmed: the 2026 editions of the IS 7739 parts and ISO 643:2024 were not opened (etchant recipes are quoted from the 1975 and 1976 editions, and the book gives the year); the Nobel Prize pages were not opened; no photographs, because Wikimedia Commons refused the downloads (HTTP 429).

### Fact check of mm-char-u1, 2 Jan 2027 (Opus 5.6)

- Recomputed: 145 worked examples and calculation exercises, 478 printed sums evaluated again in Python.
- Fixed: intercept counting rule (a test line that only touches a boundary counts 1, not ½; ASTM E112); tungsten carbide example now says that touching grains count as one particle; rounded middle steps that did not give the printed result (confidence interval, Airy disc on the specimen, STED, plating error, DIC facet); dates of the new IS 7739 parts.
- Checked: ASTM E112 (text and preview of the 2010 edition), IS 11371:2022, IS 12037:2023, IS 18715:2024, IS 4748:2021 and IS 15426:2004 on BIS pages, ISO 643:2024 on iso.org; IS 7739 Parts 2 to 5 and 8 to 11 of 2026 in a copy of the gazette notice of September 2026 (the old parts are withdrawn on 15 March 2027).
- Unconfirmed: the text of the 2026 parts of IS 7739 and of ISO 643:2024 was not read, so the etchant recipes still follow the 1975 and 1976 editions; Nobel Prize pages not opened.
- Print view: arrowheads present. Checker `--ncert --render`: OK, nothing skipped.

## mm-char-u2 (X-ray Diffraction), written 1 Jan 2027

- Packet: 9 chapters, used as given. Topics in the `where` lists without a chapter of their own were put where they fit: stereographic projection in the Laue chapter, film thickness by reflectivity in the diffractometer chapter, order-disorder in the structure factor chapter, crystallinity of polymers in the phase analysis chapter. The IIT Delhi and IIT Bombay entries are whole-course lists (crystal structure, microscopy, thermal and electrical methods); those topics belong to other units. Typos in the lists: "Bravias lattices", "Anaysis", "Differentical", "Hall-Scherrer" (two methods run together).
- Values used: K wavelengths from International Tables Vol. C; absorption coefficients and scattering factors from XrayDB (Elam, Ravel and Sieber 2002; Waasmaier and Kirfel 1995), because the NIST tables could not be opened here; silicon standard 640f, a = 0.5431144 nm.
- Opened: ASTM E975-26, ASTM E915-21, EN 15305:2008 (listed as current, under review), AERB safety directive of 2011 (20 mSv a year), ICDD 2027 release.
- Not confirmed at a source: RIR values 3.3 (anatase), 3.4 (rutile), 3.41 (quartz), 4.7 (silicon), given as data of the examples; the usual accuracy of about 20 MPa for X-ray stress in steel; the limits of 1 to 2 % for finding a phase.
- Patterns, pole figures and peak shapes are calculated; measured-looking data in the examples are made up, and the book says so.

### Fact check of mm-char-u2, 2 Jan 2027 (Opus 5.6)

- Recomputed: 146 worked examples and calculation exercises, 413 printed sums evaluated again in Python.
- Fixed: line separation of Cu Kα₁ and Kα₂ on film (dλ/λ 0.00247, 1.60 mm at 80°, exact 1.67 mm, and the exercise, 60.5°); one value for iron everywhere (μ/ρ 301.8 cm²/g, μ 2372 cm⁻¹, ρ 7.86 g/cm³); least-squares sum and slope (1.96 × 10⁻⁴); d values of the ground-steel question printed with the digits that give its slope; cobalt line of aluminium at 162.1°; wrong wording of the focusing circle; picture label P B + B Q; rounded middle steps.
- Checked: ASTM E975-26 and E915-21 on astm.org, EN 15305:2008 listed.
- Unconfirmed: RIR values (given data of the examples); ±20 MPa accuracy of stress measurement (called typical in the book).
- Print view: arrowheads present. Checker `--ncert --render`: OK, nothing skipped.

## mm-char-u3 · Scanning Electron Microscopy and Microanalysis
- Packet data: one topic list writes "Field ion microscopy (FIB)". FIB is the focused ion beam; field ion microscopy is another method (FIM). The book uses FIB in the correct sense.
- Packet data: several course lists for this unit mix in topics of other units (XRF, optical emission spectroscopy, Raman, DSC, TEM, electrical measurements). XRF and OES are compared with the electron microprobe in one question bank answer; the rest is left to its own unit.
- Packet data: fractography is listed by one university only, so the chapter says that few universities teach it here.
- Not confirmed from an opened primary source: gun brightness, source size and energy spread (given as typical values), the water vapour cross section, the gas gain and the sputter coater speed (stated as assumed for the examples). ISO standards were read only as free previews and in the publisher's list: ISO 22493:2014, 16700:2016, 22309:2011, 15632:2021, 22489:2016, 24173:2024 and ISO/TS 24597:2011.
- Shell: no unit or chapter numbers are shown to the reader. The printed book opens all answers and sets each 3D model back to its first view.

### Fact check of mm-char-u3, 2 Jan 2027 (Opus 5.6)

- Recomputed: 138 worked examples and calculation exercises, 494 printed sums evaluated again in Python; main formulas also recomputed from the data.
- Fixed: error of the simple wavelength formula; sin θ of S Kα on PET (0.6147); Pb Mα 2.346 keV (was 2.342) and its distance from S Kα (39 eV, was 35); a remark that exact tables give 3.65 eV per electron-hole pair, the value of the X-ray Diffraction book.
- Checked: ISO 15632:2021 in a list of TC 202.
- Unconfirmed: gun table, water vapour cross section, gas gain and sputter speed (the book calls them typical or assumed); the other ISO titles were seen by the writer as previews only.
- Print view: arrowheads present. Checker `--ncert --render`: OK, nothing skipped.

## mm-char-u4 (Transmission Electron Microscopy), 1 Jan 2027

- Packet: all 8 subtopics written in order; the last two (EELS, crystal defects) are tagged advanced and are kept shorter in the teaching text.
- 8 chapters, 25 figures, 10 of them with a 3D model beside the drawing; 58 worked examples, 103 exercises and 14 bank questions with full answers. All numbers come from Python. No photos: the lattice images, the HAADF image (abTEM), the dislocation, wedge and stacking fault images were calculated and the captions say so.
- Packet remarks: the IIT Delhi, IIT Bombay and NIT Calicut `where` entries are whole-course lists, not this unit. The Anna list mixes SEM, STM and AFM topics and writes "Field ion microscopy (FIB)"; FIM is the field ion microscope and FIB the focused ion beam. The SRM list also holds RHEED, LEED, XRD and lab lines of other units, and its title is misspelt ("Anaysis"). NIT Karnataka has no `where` entry. `out` in the packet is the old 03_Books path; queue.json is right.
- Checked on an opened source: history and vacuum, Scherzer defocus, FIB, EELS resolution and log-ratio thickness, threshold displacement energy, first dislocation images (Wikipedia pages); HAADF exponent 1.5 to 2, Cliff-Lorimer (Brydson and others 2014); 22 eV for carbon in graphene (arXiv 1203.2372); title, edition and year of the four textbooks (publishers' pages).
- Not confirmed on an opened source (standard textbook values): the table of electron sources (temperature, brightness, energy spread, vacuum, life); displacement energies taken in examples (Al 16 eV, Cu 19 eV, Fe 17 eV); FIB rate for silicon 0.27 µm³/nC and the sputter yields, which are given data of the examples; the beam spreading formula with its constant 8 × 10⁻¹²; typical dislocation densities; mean inner potential 9 V for carbon; 30 and 100 electrons per Å² as dose limits.
- Extinction distances were calculated from atomic scattering factors for atoms at rest. Tables in other books can differ by 10 to 20 %; the book says so.
- No past papers were opened for this unit, so the kinds marked "often" follow the syllabus lists.

### Fact check of mm-char-u4, 2 Jan 2027 (Opus 5.6)

- Recomputed: 106 worked examples and calculation exercises, 337 printed sums evaluated again in Python; all indexed patterns and g·b tables checked.
- Fixed: the phase of the wave behind an atom (two sentences said that it runs ahead, the figure shows a lag); error of a fringe thickness 7 % (was 6); last digits in the 120 kV wavelength.
- Unconfirmed: table of electron sources, displacement energies, FIB rate and the beam spreading constant (the book calls them typical or about).
- Print view: arrowheads present. Checker `--ncert --render`: OK, nothing skipped.

## mm-char-u5 (Scanning Probe and Surface Analysis), 1 Jan 2027

Packet data:
- Anna list for this unit: "X-ray emission spectroscopy", "Energy Dispersive Spectroscopy" and "Wave Dispersive Spectroscopy" are not surface methods; they belong to the unit on scanning electron microscopy. Here EDS appears only in the comparison with AES.
- Anna: "Ultraviolet Photo Electron Spectroscopy (UPS)" and "Electron Energy Analysers" have no subtopic of their own. Both are taught in "X-ray photoelectron spectroscopy" and in "Auger electron spectroscopy and depth profiling".
- SRM: scanning capacitance, scanning thermal and piezoelectric force microscopy are taught in the chapter on advanced SPM, and atom manipulation in the STM chapter, although the titles do not name them.
- NIT Calicut: the `where` entry (its unit 1) is a list for the whole subject (optical microscope, SEM, TEM and more); only its scanning probe and XPS parts belong here.
- NIT Trichy: "Field ion microscopy" is listed, atom probe is not.
- Packet `out` is the old 03_Books path; the book follows queue.json.

Choices:
- All drawings, graphs and 3D models are original; no photographs are used. Graphs are computed from the formulas or data printed beside them, unless the caption says that they are drawn for teaching.
- No exam papers were counted for the question kinds; they were taken from the syllabus lists and standard exercises.

Not confirmed at a source: XPS sensitivity factors (O 1s 2.93, N 1s 1.80, Al 2p 0.537, Ti 2p 7.81); Auger line energies (C 272, O 510, Fe 598/651/703 eV); detection efficiency of atom probes; evaporation field of aluminium (19 V/nm); the Davisson-Germer pair 54 V and 50 degrees (textbook value). ISO 15472, ISO 14606, ISO 21920-2:2021, ISO 25178-2 and ISO 18115 were seen in search results only; the standards were not opened.

### Fact check of mm-char-u5, 2 Jan 2027 (Opus 5.6)

- Recomputed: 121 worked examples and calculation exercises, 374 printed sums evaluated again in Python.
- Fixed: the layer b₁ = 2a₁, b₂ = a₁ + 2a₂ on a square net does have a Wood name, c(2 × 4); slope of a force curve gives stiffness, not hardness; helium lamp lines are narrower than 0.02 eV (was 0.03); number of gas molecules that hit a surface at 10⁻⁶ torr (4 × 10¹⁴ for nitrogen to 1.4 × 10¹⁵ for hydrogen); picture label +0.77 V; value of ħ in a check; years of the ISO standards.
- Checked: ISO 15472:2010, ISO 14606:2022 and ISO 25178-2:2021 on iso.org, ISO 18115-1:2023 and 18115-2:2021 on avs.org, NIST XPS database 5.0 (over 22 000 entries), Scofield cross sections for O 1s and N 1s at 1.5 keV (2.93 and 1.80 times C 1s).
- Unconfirmed: sensitivity factors of Al 2p and Ti 2p, Auger line energies, atom probe efficiency, evaporation field of aluminium (19 V/nm); ISO 21920-2:2021 seen in a list only.
- Print view: arrowheads present. Checker `--ncert --render`: OK, nothing skipped.

## mm-char-u6 (Spectroscopic and Thermal Techniques), new book, 1 Jan 2027

- 8 chapters, about 32,500 words, 40 figures, 14 3D models (each beside a drawing made from the same geometry), 63 worked examples, 116 exercises with answers. Checker with `--ncert --render`: OK. No chapter on hold.
- Packet data: the `where` entries of IIT Bombay and NIT Calicut are whole-course lists filed as unit 1; the NIT Karnataka entry is its scanning electron microscopy unit, which also lists XRF, OES and bond spectroscopy. Anna University is named in a subtopic's `unis` but has no `where` entry. `course_names` holds courses that do not belong to this subject (geosynthetics, pavement materials, construction materials). `out` still gives the old 03_Books path.
- Impedance spectroscopy, contact resistance and laser flash are listed by syllabi but have no subtopic; they are taught inside the electrical and thermal chapters.
- Checked at a source: IUPAC 2015 physisorption report, IS 17144 (Part 1):2019 (ISO 14577-1:2015), IS 11578:1986 (reviewed 2021), IS 8811:1998, IS 9879:1998, Kα energies, infrared band table, NMR data, calcium oxalate and PET curves, indium melting point and heat.
- Not checked at a source: melting heats of fully crystalline PET (140 J/g) and PE (293 J/g); silicon stress factor −434 MPa per cm⁻¹ and the 2.4 × 10⁻¹⁰ λ⁴ crystallite formula (both given as data in questions); typical detection limits and method ranges; ²⁹Si and ²⁷Al shift ranges; Raman lines of anatase, rutile, haematite and magnetite; the quartz-crystal factor 17.7; β = 1.05 and ε = 0.75 as usual indentation values. ISO 9277:2022, ISO 11357 and ISO 11358 were seen only in search listings; reaffirmation years of IS 8811 and IS 9879 were not shown. No editions are stated for Skoog and Banwell.

### Fact check of mm-char-u6, 2 Jan 2027 (Opus 5.6)

- Recomputed: 124 worked examples and calculation exercises, 313 printed sums evaluated again in Python.
- Fixed: correction factor of the four-point probe at t/s = 0.5 is 0.997 (was 0.957; computed with image sources), so the wafer has 2.80 Ω cm (was 2.69); the conducting film on glass is now read from the maxima of the transmitted light, where 2nt = mλ holds.
- Checked: melting heats of crystalline PET (140 J/g) and polyethylene (293 J/g) in a TA Instruments note; silicon stress factor (−435 MPa per cm⁻¹ in Spectroscopy Europe, the book uses −434); IS 8811:1998 and IS 9879:1998 on BIS pages.
- Unconfirmed: crystallite size formula of graphene, detection limits, shifts of ²⁹Si and ²⁷Al, Raman lines of the iron oxides, quartz-crystal factor; whether IS 8811 and IS 9879 were reaffirmed (the BIS pages leave it blank).
- Print view: arrowheads present. Checker `--ncert --render`: OK, nothing skipped.

## ae-space-u1 (Two-Body Orbital Mechanics), 1 Jan 2027

- Written new: 6 chapters, 19 figures (8 of them a drawing beside a 3D model), 52 worked examples, 91 exercises, 12 long bank questions with full answers. All numbers computed in Python. Convention: a is negative for a hyperbola; the flight path angle is measured from the local horizontal.
- Packet audit, first unit of the subject: `out` still has the old 03_Books path; the path in queue.json is right.
- Gap: Kepler's equation (position as a function of time) is in no unit of the subject. It is added as a short section of the Kepler chapter. The N-body problem is in the syllabus unit's list but in no subtopic; it is covered in the first chapter.
- `where` lists only one course for this unit, although another university is tagged on most subtopics; the Anna "course_used" is a launch vehicle course.
- "Spacecraft attitude dynamics basics" stands in the unit on launch vehicle systems and testing and fits poorly there.
- Units 4 and 5 hold ballistic missile topics (trajectory and free-flight range, missile classification, range errors) that conflict with the civil-only rule for this series.
- Not checked on an opened source (well known): Mercury's 43 seconds of arc a century, the mass of Sagittarius A*, Aditya-L1 at L1, the 21 km difference of Earth's radii, comet Borisov 2019, SpaDeX docking January 2025, 3I/ATLAS 2025 (the last two seen in search results only).

### Fact check of ae-space-u1, 1 Jan 2027

- 503 answers and intermediate values recomputed in Python from the questions' own numbers; 384 printed calculation lines checked.
- Fixed: Sun's pull on Earth 5.930 to 5.929 mm/s²; h at 2° 53 392 to 53 391 km²/s; brackets in 420 000/(5.972 × 10²⁴); two energy lines that did not add up as printed (68.842 − 61.965 = 6.877 and 733.445 − 739.193 = −5.748). Three statements reworded: the life of an orbit with a 168 km perigee (months, not days), of one with a 98 km perigee, and the effect of planets on a comet's energy (tenths of a km²/s²).
- Not confirmed: the 2026 date of the fifth edition of Curtis at an allowed source; Mercury's 43″, the mass of the Milky Way's central black hole, 2I/Borisov and 3I/ATLAS are general knowledge, not looked up again.
- Checker with --ncert --render: OK. Print view: arrowheads are all there; these viewers make no copies of the drawings, so the lost-arrowhead fault cannot occur.

## ae-space-u2 (Orbits in Three Dimensions), written new on Opus 5.6, 1 Jan 2027

- All 5 subtopics written, none on hold. 7 models to turn beside exam drawings (drawn by a small SVG viewer inside the page, no outside library) and 15 more drawings. Coast lines: Natural Earth, public domain.
- All numbers computed in Python. The node and apse formulas were also tested by integrating the J2 motion step by step (600 x 2400 km, 50 deg: -3.15 and +2.61 deg/day against -3.14 and +2.60). Sidereal time was cross-checked with the IERS Earth rotation angle.
- Recent changes in the book, read at the source: CGPM 2026 Resolution 5 (UTC continuous from 20 May 2027, no more leap seconds), IERS Bulletin C 72 (UTC - TAI = -37 s), Legal Metrology (Indian Standard Time) Rules, 2026.
- Not opened at a source: general precession 50.3 arcsec a year, TDB - TT below 2 ms, solar radiation pressure 4.5e-6 N/m2, the 18.6-year turn of the Moon's node, and the 1 deg a year tilt of geostationary orbits. All are standard textbook values.
- Packet: `out` still has the old 03_Books path. Every subtopic names at least one syllabus, but "Coordinate systems" and "Regression of nodes" rest on one only. The `where` list has one entry, although three subtopics name two syllabi. Kepler's equation, geographic and topocentric coordinates and the perturbations are in the listed topics but not in the subtopic names; they are covered inside the chapters.

### Fact check of ae-space-u2, 1 Jan 2027

- 307 values recomputed; 235 printed calculation lines checked.
- Leap seconds: kept. Wikipedia (Coordinated Universal Time, and General Conference on Weights and Measures) states that Resolution 5 of the 28th CGPM, October 2026, makes UTC continuous from 20 May 2027 and cites the BIPM text.
- Fixed: the matrix Q was announced as listed in an earlier chapter but was not there, so its nine elements are now printed; sidereal time at 0 h UT on 1 January 2027 6.694809 to 6.694807 h.
- Not confirmed: height and inclination of Cartosat-3 (505 km, 97.42°, from the NRSC brochure the writer used); Wikipedia gives 450 km and 97.5°. The pair in the book does satisfy the sun-synchronous formula.
- Checker with --ncert --render: OK. Print view: arrowheads are all there; these viewers make no copies of the drawings, so the lost-arrowhead fault cannot occur.

## ae-space-u3 (Orbital Maneuvers), 1 Jan 2027

- New book: 7 chapters, 22 drawings, 7 models to turn. Example numbers were recomputed and the main transfers, phasing and rendezvous cases were also flown with a numerical integrator.
- Packet data: several subtopics (in-plane changes, Hohmann, bi-elliptic, plane changes) are marked as covered by Anna Univ, but `where` lists only the SRM course for this unit. The packet's `out` still holds the old 03_Books path.
- General knowledge in "Beyond the syllabus" boxes, not checked at a source: flights that reach a space station within hours, supersynchronous transfer orbits, electric thrusters above 1000 s of specific impulse. Chandrayaan-3 orbit heights come from newspaper reports of ISRO's announcements, not from an ISRO page.

### Fact check of ae-space-u3, 1 Jan 2027

- 457 values recomputed; 442 printed calculation lines checked.
- Fixed: 0.00397 to 0.00398 km/s; the phasing burn 2 × 0.28 is 0.56 m/s, not 0.57, in the step and in the answer. Added a short note on symbols: true anomaly ν or θ, flight path angle φ or γ, and φ as phase angle.
- Confirmed: planned injection orbit of NVS-02, 170 × 36 577 km at 20.79° (Wikipedia, GSLV-F15).
- Not confirmed again: SpaDeX orbit and dates (the page did not load); they rest on the writer's sources.
- Checker with --ncert --render: OK. Print view: arrowheads are all there; these viewers make no copies of the drawings, so the lost-arrowhead fault cannot occur.

## ae-space-u4 (Interplanetary and Ballistic Trajectories), new book, 1 Jan 2027

- All 9 subtopics written, in packet order; no chapter on hold. 23 figures, 9 turning models.
- Packet: the topic "Ballistic missile trajectory and free-flight range equation" has a weapon name. The chapter title is kept because the packet fixes it; the teaching uses sounding rockets, suborbital capsules and spent stages only. Suggested new title: "Ballistic trajectory and free-flight range equation".
- Packet: "Mission analysis using open-source tools" stands in a topic list but is no subtopic. It is covered at the end of "Non-Hohmann interplanetary trajectories" (GMAT, Orekit, a Python Lambert program).
- Data: NASA planetary fact sheet, JPL GM values and approximate orbits, circular coplanar orbits unless stated. The Mars 2028-29 launch chart is our own Lambert run.
- Not confirmed, left out: velocity change of the Mars Orbiter Mission's capture burn; the present state of the poliastro library.

### Fact check of ae-space-u4, 1 Jan 2027

- 508 values recomputed, and the Mars transfers checked with an independent Lambert solution and JPL elements; 463 printed calculation lines checked. The chapters stay civil (sounding rockets, capsules).
- Fixed: 8.008 to 8.007 km/s; 300 km orbit 90.4 to 90.5 minutes, so 2,530 km and not 2,520; period of Ceres 1,681.5 to 1,681.6 days. "earth" is now "Earth" in text, drawings, labels and models.
- Not confirmed: the Rohini heights (80, 160 and 470 km) at an allowed source; Wikipedia gives 548 km for the RH-560 Mk II.
- Checker with --ncert --render: OK. Print view: arrowheads are all there; these viewers make no copies of the drawings, so the lost-arrowhead fault cannot occur.

## ae-space-u5 (Launch Vehicle Dynamics and Staging), 1 Jan 2027

- All 9 chapters written, none on hold. 34 drawings and graphs, 14 of them with a turnable 3D model, 77 worked examples in all, 13 exercises in each chapter, a mixed set and a question bank with full answers.
- Packet: the first subtopic's heading names missiles. The book keeps the heading and treats civil launch vehicles, sounding rockets and spacecraft only. Suggested wording: "Classification of launch vehicles". The packet has no `where` lists, so the depth follows the subtopics and the standard textbooks. No other error found.
- The teaching launcher and the sounding rocket are made up and said to be so. Their flights were computed by numerical integration with the equations of the book and the International Standard Atmosphere; the three-dimensional equations of motion were tested against an integration in Cartesian coordinates.
- Facts on PSLV, GSLV, LVM3, SSLV, Rohini, Falcon 1 and Ariane flight V88 come from Wikipedia. The makers' and agencies' own pages could not be opened from this workspace, so these data are not confirmed at the primary source. Two textbooks (Hale; Cornelisse) could not be confirmed and are not listed.

### Fact check of ae-space-u5, 1 Jan 2027

- 384 values recomputed; 573 printed calculation lines checked.
- Fixed: 1.212 + 2.353 = 3.565 MN (did not add up as printed); 7462 to 7461 m/s and 130 to 129 m/s, to agree with the frames chapter; figure description 306 to 307 m; what happened at 37 s on the first Ariane 5 flight; RH-560 height "about 500 km, depending on version and payload", since the two books disagreed.
- Not confirmed at the agencies' own pages: data of PSLV, GSLV, LVM3, SSLV, Falcon 1 (Wikipedia only).
- Checker with --ncert --render: OK. Print view: arrowheads are all there; these viewers make no copies of the drawings, so the lost-arrowhead fault cannot occur.

## ae-space-u6 (Launch Vehicle Systems and Testing), new book, 1 Jan 2027

- Written with Opus 5.6. 9 chapters, all from the packet, none on hold. 12 drawings have a 3D model beside them. The turbopump and the cooled thrust chamber figures are reused from ae-prop-u5.
- Packet note: the unit mixes topics of several courses. The `where` list has only the liquid-propulsion unit of one syllabus and a whole-course aircraft and spacecraft list of another; solid motors, pyrotechnics, materials and testing have no `where` entry, so their source units should be added. Spacecraft attitude dynamics would fit better in a spacecraft or orbital mechanics unit; it is kept here as the packet says. The packet's old `03_Books` output path was not used.
- Checked on open pages: LVM3, CE-20, PSLV and Explorer 1 data (Wikipedia), ASTM E595-15 (2021) limits, alloy 718 bulletin, ESA pages on debris, shields and radiation belts, pogo history, slosh on the second Falcon 1 flight.
- Not confirmed at the official source, because the sites were refused or did not open: the ISRO figures (isro.gov.in), and the test levels of GSFC-STD-7000, SMC-S-016 and NASA-STD-7001 (taken from secondary pages; the book says so). The static-load factor 1.25 and the proof and burst factors are given in the examples as data, not as rules. Typical material strengths and sensor accuracies are rounded handbook-type values.

### Fact check of ae-space-u6, 1 Jan 2027

- 509 values recomputed; 438 printed calculation lines checked. No wrong number found.
- Confirmed on Wikipedia: S200, C25, CE-20 and PSLV second stage data and the test dates of the CE-20.
- Changed: the sentence on NASA-STD-7001 names edition A as one edition and tells the reader to look for the latest one.
- Not confirmed: test levels of GSFC-STD-7000, SMC-S-016 and NASA-STD-7001 at the standard itself; the 2026 date of the tenth edition of Sutton; proof, burst and load factors are data of the examples.
- Checker with --ncert --render: OK. Print view: arrowheads are all there; these viewers make no copies of the drawings, so the lost-arrowhead fault cannot occur.

### Sources in the fact check of Space Mechanics

- The network of this workspace refuses isro.gov.in, standards.nasa.gov, bipm.org, nrsc.gov.in, elsevier.com and wiley-vch.de. Some of these pages were opened with the web reader before the refusal was noticed. Nothing read there is used: each point above rests on Wikipedia or is listed as not confirmed.
