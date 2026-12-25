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

## me-cad-u1 (Foundations: CAD, CAM and CIM), new book, 25 Dec 2026

- Written new from the packet: 5 chapters, 23 figures (4 of them technical drawings paired with a 3D model: bracket, vertical machining centre, robot cell, guarded cell), 49 worked examples, 84 exercises, 12 long bank questions. A separate checker passed it after 18 corrections.
- Packet, wrong courses: `course_used` and `course_names` hold courses that are not CAD/CAM (a CFD course, a simulation and modelling course, a high-frequency circuit CAD course, a ROS integrated-systems course, a VLSI CAD course and an environmental simulation course). They need replacing with the real CAD/CAM or CIM courses, or removing.
- Packet, coverage: subtopic 1 is credited to anna, srm, nitt and nitk, but `where` holds only the anna list.
- Packet, gaps: geometric modelling with transformations and NC part programming have no unit in this subject. Topics listed under `where` with no subtopic of their own (computers in CIM, networks, the future automated factory, management of CIM, safety, advances) were placed in the chapters on CIM hardware and software and on implementing CIM.
- Question kinds were marked often or sometimes by judgement; no real papers were scored for this subject.
- Checked at source: the 1984 National Research Council report on CIM (its own text: design cost 15 to 30 %, overall lead time 30 to 60 %, production productivity 40 to 70 %, work in process 30 to 60 %). Textbook titles, editions and publishers confirmed for every book listed.
- Not verified in a published source: the pump maker case history (18, 6 and 1 weeks; stock turns 4, 8 and 48) was found only in teaching slides, and the book says it is used in teaching. The Fanuc unattended-factory facts come from an encyclopedia page that cites a 2003 report.

## me-cad-u2 (Automated Manufacturing, FMS and Process Planning), new book, 25 Dec 2026

- Written on Opus 5.6 and checked by a separate thread, which passed it after ten corrections. 9 chapters, 33 figures, 9 moving 3D models (each with a still for print), 50 worked examples and 123 exercises. No chapter held.
- Packet: it gives only a list of topics for this unit, with no per-syllabus `where` entry, so depth was set from the topic list and standard textbooks. The list also names deadlocks and Petri nets, Industry 4.0, and digital and virtual manufacturing, which have no chapter of their own: deadlocks and Petri nets are in the FMS chapter, the others in the process control chapter. `course_used` looks wrong for some universities (for example Computational Fluid Dynamics, and CAD of High Frequency Circuits).
- The unit number appears only in the page `<title>`, because check_book.py insists on it.
- Not verified from an opened source: the full Opitz value table. The digit structure and the values of the 15100 example are confirmed; the other values agree with the table as the writer and the checker know it.
- Standards given with their years: ISO/IEC 15420:2025, ISO/IEC 16388:2023, ISO/IEC 18004:2024, IEC 61131-3:2025, ISO 3691-4:2023, ISO 23247-1:2021.

## me-cad-u3 (Finite Element Method Fundamentals), 25 Dec 2026

- 9 chapters, 21 figures, 5 three.js models (plate with a hole, stepped bar, element shapes, stress cube, bracket), 64 examples and 125 exercises with the mixed set, 13 full-length bank answers. A second thread checked it: eleven small corrections, all applied.
- Finite element values (plate with a hole, cantilever convergence, bracket) come from code written for the book. The checking thread confirmed them with separate finite element code and closed-form results.
- Packet data to fix: `where` lists only 3 universities although more are credited with the subtopics; one entry gives a whole course as unit 1 with an empty title; the NITT entry is a computational fluid dynamics course (finite volume and finite difference topics); several `course_used` entries belong to other subjects; the packet's `out` path (03_Books/...) is out of date, queue.json is right.
- Syllabus gaps: papers often ask Gauss elimination, which no subtopic names (worked in the pre-processing, solution and post-processing chapter), and eigenvalue problems, which this unit does not list (not added).
- The checker needs "Unit 3" in the page title; the book shows no unit number anywhere else.

## me-cad-u4 (One-Dimensional Finite Elements), new book, 25 Dec 2026

- New book on Opus 5.6: 8 chapters, 24 figures, 5 of them a technical drawing beside a 3D model with steps (tapered bar, stepped bar between walls, spring rig, two-bar bracket, portal frame). Checked by a different thread, passed. `check_book.py --ncert --render`: OK.
- Conventions: quadratic bar nodes run left, centre, right; upward and anticlockwise are positive in beams and frames; tension is positive; end forces are [k]{q} − {f}; n_f is the number of degrees of freedom per node.
- Every number recomputed in Python (bar, spring, truss, beam and frame solvers, with a second route for each answer).
- Packet notes: the course list of this subject mixes in courses that are not CAD/CAM or finite elements (computational fluid dynamics, VLSI CAD, Monte Carlo simulation, peridynamics, high-frequency circuit CAD, cyber-physical systems, ROS integrated systems), and four of the seven `course_used` entries point to such courses or to one that does not teach this unit. The `where` list has only two entries, so the depth of the unit was set from those two and from the standard textbooks. No subtopic looks misplaced.
- Known shell point: table headings print in capitals, so units change ("mm" to "MM"); this book sets `th{text-transform:none}`. Matrix brackets drawn with CSS gradients hide the numbers in print; use real borders.

## me-cad-u5 (Two-Dimensional and Isoparametric Elements), written 25 Dec 2026

- Written by Opus 5.6 and passed by a separate checking thread. 9 chapters, 40 figures, 9 3D models. Nothing held.
- Packet: `where` has rows for only two universities although the subtopics are marked for more. One row puts a whole course under one unit with an empty title. The other lists "1D heat conduction problems", which belongs to the applications unit (me-cad-u6).
- Packet: several `course_used` entries are other courses (Simulation and Modelling, CAD of High Frequency Circuits, ROS Integrated Systems, CFD), and one is a CIM course, not a finite element course.
- Packet: `out` differs from queue.json; the queue.json path was used.
- check_book.py demands "Unit 5" in the page title, so it stays there. No unit number appears in the text.
- Finite element results (cantilever, thick cylinder, plate with a hole) come from programs written for this book. The checker repeated them with its own program. Mesh, supports and Gauss points are stated beside each result.
- Left out: who named the isoparametric element, and when. No source could be opened that says it.
- Not opened by the checker: the COMSOL page on singularities (no answer to its reader); the writer had opened it.

## me-cad-u6 (FEA Applications: Heat, Vibration, Fluids), 25 Dec 2026

- 5 chapters, 25 figures, 7 with a 3D model; 34 chapter examples and 66 exercises, 4 mixed examples and 11 mixed exercises. Written on Opus 5.6 and checked by a separate thread, which repeated the computer runs with its own programs. Nothing held.
- Packet notes: `where` lists only two syllabi for this unit. The computational fluid dynamics list there (conservativeness, boundedness, transportiveness, finite volumes, explicit, implicit and Crank-Nicolson schemes) is covered in the heat and fluid flow chapters. "Biomedical and MEMS applications" has no subtopic of its own; it is covered in the case studies chapter.
- Not confirmed: UN R13-H (500 N pedal force) was read in the text published in the EU as 2015/2364. The newer EU text 2026/502 could not be opened. The BAJA rule for primary roll cage tubes could not be confirmed, so the book gives no rule numbers for the cage.
- The part data of the car components, the sensor beam and the hip stem are invented for teaching.
- The book does not say that only a few universities teach the two advanced chapters; the checker asked for claims about universities and exams to be removed. The "advanced" tags stay in the chapter list.

## me-materials-u1 (Crystal Structure and Imperfections), new book, 25 Dec 2026

- Written on Opus 5.6. 8 chapters, 23 figures, 8 interactive 3D models beside matching diagrams (32 steps), 59 examples, 113 exercises, 11 long answers written out in full. A separate thread checked it, all of its points were fixed, and it passed. check_book.py --ncert --render prints OK.
- Packet audit (first unit of the subject), `where` data to fix:
  - ME25C08: the entry given for this unit is "Constitution of Alloys and Phase Diagrams", which belongs to unit 2. Its topic strings are also broken ("and peritectoid reactions", "Iron" / "Iron carbide equilibrium diagram", "cast-Iron microstructure").
  - 21MEC203T unit 1 spans phase diagrams and heat treatment, so it belongs to units 2 and 3 as well.
  - Entries whose topics are only phase diagrams do not support that university's tick for X-ray diffraction or microscopy.
  - One course title has lost its apostrophe ("It s a materials world!").
  - CE202N is a civil engineering materials course used for a mechanical subject.
  - CHL2008 is a whole-course topic list, not one unit.
  - Several universities ticked in `unis` have no `where` entry.
- Not confirmed at a primary source: the solubility limits in copper of tin (about 15.8 wt%) and aluminium (about 9.4 wt%), given in the book as rounded atom per cent; the atomic radii were taken from the standard textbook table, not checked one by one; the two lattice parameters of iron at 912 °C only agree with the 1955 measurements after assuming their unit.
- "Unit 1" appears only in the page title, because check_book.py requires it. The book itself carries no unit or chapter numbers, as the batch rules ask.
- IS 4748:2021 is based on ISO 643:2019, which ISO 643:2024 has replaced; the book says so.
- Photographs: three CC BY 4.0 micrographs, credited in the caption and in Sources.

## me-materials-u2 (Phase Diagrams and Iron-Carbon System), 25 Dec 2026

- 8 chapters, 27 figures, 10 turning 3D models. Checked by a separate thread; all its corrections are in.
- Packet: one syllabus list for this unit is mostly extractive metallurgy and heat treatment, which belong to other units. Two lists include TTT and CCT diagrams, which belong to Heat Treatment of Steels. Hume-Rothery rules overlap Crystal Structure and Imperfections. Ternary diagrams and directional solidification have no subtopic.
- Iron-carbon values used: 727 C, 0.022, 0.76, 2.14, 4.30, 6.70, 1147 C, 1493 C. The book says which other values students may meet.
- Not confirmed at a source: the surface energies and the latent heats per cubic metre in the nucleation examples. They are given as data in the questions.
- The browser title still holds "Unit 2" because check_book.py requires it. No heading or caption has a unit number.

## me-materials-u3 · Engineering Materials and Metallurgy, Heat Treatment of Steels

- 8 chapters, 37,900 words, 40 figures (12 of them moving 3D models beside a diagram), 50 worked chapter examples and 5 mixed ones. `check_book.py --ncert --render` OK. Checked by another thread: 24 points found, all fixed, passed.
- Packet notes: no unit of this subject teaches diffusion, so the surface hardening chapter explains it briefly. One college list in this packet describes blast furnace extraction, which belongs to Ferrous and Non-Ferrous Alloys.
- The page title says "Unit 3" only because the checker needs it.
- Jominy cooling rates are interpolated from an open teaching table that starts at 3.2 mm, so the book gives no rate nearer to the quenched end. The TTT values are typical ones, and the CCT diagram and quench curves are calculated from them.
- IS 1786:2008 is quoted as the fourth revision; a draft fifth revision went out for comments in 2025. Check it again before the next edition.
- Nothing is held.

## me-materials-u4 (Ferrous and Non-Ferrous Alloys), new book, 25 Dec 2026

- 9 chapters, 50 figures, 8 3D models, 66 worked examples and 136 exercises. Written and checked by two different threads on Opus 5.6; passed after 22 + 3 points.
- Packet: one topic list says "Mandrex" process; it should be Midrex. The extraction of copper, zinc, aluminium and titanium, and shape memory alloys, are listed as topics but have no subtopic of their own; they are covered in the chapter of each metal.
- The last subtopic (iron and steel making) is tagged advanced; it is the shortest chapter.
- The page title still says "Unit 4" because check_book.py requires it. No unit number is shown inside the page.
- Not confirmed at a source: the coefficients of the Andrews Ac1 formula; the elongation ranges in the sheet-steel chart, and the tempering and ageing curves (labelled typical or illustrative); most of the conductivity values other than C26000 and C17200. IS 6911:2026 was confirmed only on a certification adviser's page.

## me-materials-u5 (Deformation, Mechanical Testing and Failure), new book, 25 Dec 2026

- Packet unchanged; no errors noticed (not unit 1, so no full audit). 9 chapters, 74 worked examples and 127 exercises with answers (mixed set included), 55 figures, 12 of them 3D models beside a technical diagram, and one public domain photo (tanker Schenectady, US Government). `check_book.py --ncert --render`: OK. Checked by a different thread: 23 points on wording and figures, all fixed.
- The two chapters tagged advanced (hardness, impact) are short on theory but carry full examples and exercises.
- Standards: numbers and years read in the BIS committee list of 25 Dec 2026 (IS 1608 Part 1, 1500, 1501, 1586, 6885, 1757, 1598, 5075, 3407, 3531). IS 3531:2024 has the text of ISO 8044:2020, which ISO has replaced with ISO 8044:2024. The text of the standards was not opened: Izod sizes and speeds, the 5 second rule of the cold Charpy test and the F/D² ranges are standard knowledge. IS 8062 is not cited, because its current edition was not confirmed.
- Kept but not checked against a source: typical K_IC ranges, E = 390 GPa for alumina, the K and n values of the Hollomon curves, and the hardness of copper after annealing in one example (practice data).
- Which question kinds come up often is a judgement from the syllabi and textbooks; no exam papers were scored for this subject.
- "Unit 5" stands only in the page title, because the checker asks for it.

## me-materials-u6 (Polymers, Ceramics, Composites and Advanced Materials), 25 Dec 2026

- Nine chapters, 146 drawings, 16 3D models built from the same part lists as their section diagrams. No photos. Checked by a second thread (346 values recomputed, all right; 27 wording and drawing points fixed).
- Packet: "Commodity and engineering polymers" is tagged advanced, but it is written at full length. Intermetallics are listed for this unit but have no subtopic; they are covered in the chapter on selection of materials.
- Standards: IS 269:2015, IS 455:2015, IS 1489 (Part 1):2015 and IS 4031 are in force on the BIS list of committee CED 2; revisions of the first three are in print but not yet published. Look again before a reprint.
- Not confirmed at a source, and worded so in the book: yield stress of electrorheological fluids (no number given), exact calcium and titanium hydride amounts in the melt route for foam (about 1.5 % and 1 to 2 %), strength and modulus of zirconium glass (given as data to take). Prices are assumed. Newer editions of Ashby and Askeland exist; the book names the editions used.

## ec-measure-u1 (Measurement Fundamentals and Errors), 25 Dec 2026

- Audit of the subject's packet data (first unit). "Loading effects" is tagged advanced, but it is standard exam material: suggest removing the tag. The NITT, Manipal and NITK lists for this unit come from metrology or thermal measurement courses mapped in. The SRM list is mostly analog meters (unit 2) and the NITC list mostly belongs to later units. "Oscilloscope for dynamic events" belongs to unit 5, Electronic Instruments and Oscilloscopes.
- check_book.py insists on "Unit 1" in the page <title>, against the rule of no unit numbers for students. It appears only there.
- Checked at source: SI defining constants (BIPM), history of the metre (NIST), VIM terms, Legal Metrology Act 2009 (Department of Consumer Affairs), IS 1248 (Part 1):2021, IS 3624:1987, JCGM 101:2008.
- Not quoted because it could not be opened: the list of accuracy class numbers in IS 1248 and IEC 60051. Exam question kinds rest on one open paper plus standard kinds.
- Four 3D models beside technical diagrams: Bourdon gauge, dead-weight tester, mirror scale, strip-chart recorder. Passed by a separate checking thread after one round of 19 fixes.

## ec-measure-u2 (Analog Meters and Instrument Transformers), new book, 25 Dec 2026

- Written and checked by two different threads on Opus 5.6. 6 chapters, 25 figures (8 with a 3D model beside the technical drawing), 41 chapter examples and 5 mixed, 80 chapter exercises and 12 mixed, 12 long bank questions with full answers. Every number was computed in Python and recomputed by the checker.
- Packet: some `course_used` entries (metrology, thermal engineering courses) do not belong to this subject. Rectifier, thermocouple and electrostatic instruments are listed by some syllabi but have no universal subtopic; they are covered inside the PMMC and electrodynamometer chapters. Digital instruments listed under this unit belong to the electronic instruments unit. Magnetic measurements is tagged advanced, so that chapter is shorter.
- Standards: the class limits are those of IS 2705 (Part 2):1992 and IS 3156 (Part 2):1992, both withdrawn, and the book says so. In force: IS 16227 (Part 2):2016 (= IEC 61869-2:2012) and IS 16227 (Part 3):2015. Their own limit tables could not be opened, so it is not verified that the limits are unchanged.
- Assumed for drawing, and stated in the captions: the shape of the hysteresis loop between its measured points, and the 0.7 power law of the CT loss current.
- The checker asks for "Unit 2" in the title element; no unit number appears in the visible text.

## ec-measure-u3 · Measurement of Power and Energy

- Packet unchanged; no wrong subtopic found. Reactive power measurement is tagged advanced, but the one-wattmeter and two-wattmeter methods for vars are common exam questions, so the chapter covers them fully.
- Covered inside the seven chapters though not listed as subtopics: kVA and trivector metering, phantom loading, three-phase and moving-iron power factor meters, resonance and Weston frequency meters.
- check_book.py needs "Unit 3" in the title element; no unit number appears elsewhere in the book.
- Standards used: IS 13010:2002 (limits at unity power factor, creep and starting; the 0.5 power factor rows were unreadable in the scan and are not quoted), IS 1248 (Parts 3 and 5):2021, the CEA meter regulations with the amendment of 1 April 2026, IEEE Std 1459-2025.

## ec-measure-u4 (Measurement of R, L and C), new book, 25 Dec 2026

- 8 chapters, 34 figures, 4 3D models; checked by a separate thread, passed in round 2. No chapter held.
- Packet: "Ohmmeters", "Frequency measurements" and "Transformer ratio bridges" are listed by the source syllabi but have no universal subtopic. They are covered in the medium-resistance, capacitance-bridge and Wagner-earth chapters. "Wein" in the topic lists should be "Wien".
- `check_book.py` insists on "Unit 4" in the title element; it appears nowhere else in the book.
- Standards: IEC 60228:2023 conductor limits were confirmed from cable references that quote it, because the standard is not free to read. The polarization index of 2 or more is given as common practice, with no standard quoted.
- Print: the shared style sheet hid the second panel of two-panel figures. This book marks them `.duo.two` and shows both panels.

## ec-measure-u5 (Electronic Instruments and Oscilloscopes), new book, 25 Dec 2026

- Packet unchanged; all 9 subtopics written, no chapter added and none held. No error found in the packet's subtopic list. check_book.py insists on "Unit 5" in the title tag, so the number stands there and nowhere else.
- 57 figures, five of them a 3D model beside a technical diagram (vacuum thermocouple, digital multimeter, variable air capacitor, cathode ray tube, 10:1 probe). All drawn for the book, no borrowed image.
- Question kinds marked often, each with an example: loading, waveform error of a.c. meters, DVM digits, ramp count, dual-slope count, successive approximation, multirange design, analog against digital multimeter, counter error, Q-meter (basic, shunt error, distributed capacitance), CRT sensitivity, screen reading, probe, Lissajous phase and frequency, DSO memory and aliasing, Wien and function generator, heterodyne wave analyzer, THD, spectrum analyzer sweep.
- Every number computed in Python, and checked again by the checking thread. Titles and editions confirmed on publisher or standards pages: Kalsi 4th edition 2020, Bell 3rd edition (Oxford University Press India), IEC 61010-2-033:2023, IEEE 1057-2017. Sawhney, and Helfrick and Cooper 1990, were confirmed in catalogues by the check of ec-measure-u1. The textbooks and the two standards themselves were not opened.
- Checked by a second thread: round 1 found 4 mistakes and 14 smaller points, all fixed; round 2 passed.

## ec-measure-u6 (Transducers and Data Acquisition), 25 Dec 2026

- Packet: all 9 subtopics are chapters; no factual error in the subtopic list. Two entries under `course_names` belong to other subjects (SRM "Software Measurements and Metrics"; NIT Trichy "Computer Relaying and Phasor Measurement Unit").
- The SRM `where` entry lists oscilloscopes, signal generators and calibration of meters, which belong to other units of this subject. Only its LED, LCD and organic LED topics are covered here.
- Standards confirmed: IS 2848:2023 (IEC 60751:2022), IS 16923 (Part 1):2018 (IEC 60584-1:2013), ISO 5167-2:2022, IEC 60381-1:1982, IEEE 1451.0-2024.
- Inputs chosen for an example or drawn by eye, and called that in the book: Venturi loss of 12%; the pressure curves between calculated levels.
- `check_book.py` insists on "Unit 6" in the title element. The page itself shows no unit number.
- 56 figures, 11 with a 3D model beside the drawing (own WebGL viewer, no library). No borrowed pictures.

## ec-wireless-u1 (Cellular Concept and System Design), first unit of the subject, 25 Dec 2026

- Book: 8 chapters in packet order, 20 figures, of which 4 are pairs of a technical drawing and a 3D step model (massive MIMO antenna unit, handoff on the road, cavity filter, three-sector mast). Checked by a second thread in two rounds.
- Packet, wrong course: the NIT Calicut entry is "Static Var Compensation and Harmonic Filtering (EE4034E)", an electrical power course. Its matches for "frequency reuse" and "power control" are false, so those counts are one too high.
- Packet, too broad: the NIT Surathkal entry is a whole "Fundamentals of 5G" course, not one unit. The SRM entry is unit 4 of a Wireless Networks course.
- Packet, thin: the NIT Trichy unit has only two topic lines.
- Packet, tag: "Trunking and grade of service" is tagged advanced, but it is standard in this unit. It was written at normal depth.
- Kinds of question without a worked example are descriptive ones; they have exercises with model answers.
- Not confirmed at a source: the 12 by 8 layout of the 192-element antenna. The text calls it an example.
- check_book.py needs "Unit 1" in the page title, so the browser title still has it; no unit number is shown on the page itself.

## ec-wireless-u2 (Large-Scale Path Loss), 25 Dec 2026

- 6 chapters, 17 figures (6 with a 3D model), 43 chapter examples, 76 exercises, a mixed set and 15 long questions with full answers. Checked by a second thread in two rounds; `check_book.py --ncert --render` prints OK. Nothing held.
- Packet: the course_used "Static Var Compensation and Harmonic Filtering" (EE4034E) and similar entries do not fit this subject and should be corrected. The 6 subtopics are right.
- Checker: it insists on "Unit 2" in the page title, against the rule of no unit numbers in what students see.
- Sources opened: ITU-R P.525-5, P.526-16, P.529-2 (withdrawn series, used for the Hata formula), P.2109-2, Report M.2244, 3GPP TR 38.901 v19.4.0, a GSMA summary of ICNIRP 2020. P.2109-2 gives median entry losses of 15.7 and 30.9 dB at 3.5 GHz.
- Kept but not checked at a primary source: the path loss exponent table, the usual shadowing ranges and Okumura's 10 to 14 dB spread (standard textbooks). India's present exposure limit was found only in press reports, so the book gives no figure.

## ec-wireless-u3 (Small-Scale Fading and Multipath), 25 Dec 2026

- New book, 8 chapters, written and checked on Opus 5.6; checked by a separate thread in two rounds, every number recomputed.
- Packet errors: one source in `where` is a whole 5G course, not a wireless communication unit; another is the wrong course ("Static Var Compensation and Harmonic Filtering", its matches are false); one row is a whole-course list whose title is "Total Number of contact hours"; one row mixes in large-scale path loss topics and has an empty title.
- "Doppler shift" is tagged advanced because only one source lists it by name. It is standard and every later chapter needs it, so it has a full chapter.
- Topics missing from the subtopics: measurement of small-scale fading (pulse, sliding correlator, swept frequency) is taught in Time-varying channel impulse response; level crossing rate and average fade duration are taught in Statistical fading models.
- Not verified at source: clause 7.7.2 of 3GPP TR 38.901 could not be read, so the statement that TDL-A, B, C have no line of sight and TDL-D, E have it rests on the K-factor list of the MathWorks nrTDLChannel page. Clarke 1968 was confirmed from its bibliographic record.
- The words "Unit 3" stay in the browser title only, because check_book.py requires them.

## ec-wireless-u4 (Modulation, Equalization and Diversity), 25 Dec 2026

- New book, 6 chapters in packet order, NCERT mode: 53 worked examples, 99 exercises with answers (chapters and mixed set), 13 long bank questions with full answers, 26 figures, 3 turnable 3D models (MSK phase on a cylinder, ±45° panel antenna, access point with two antennas). check_book.py --ncert --render: OK. Written on Opus 5.6; checked by a different thread, which passed it after one round of fixes. Nothing is held.
- Every number was computed in Python. The GMSK bandwidth table, the K = 7 coded error curves and the LMS curves come from simulations made for the book, and the checker's own simulations agree. The 4.2 dB for the K = 7 code at a BER of 10⁻⁵ comes from that simulation, not from a published source.
- Opened at the source: 3GPP TS 45.003 (GSM speech coding), ITU-R M.1371 (edition 6), ETSI EN 300 175-2 V2.9.1 (DECT), the GMSK paper of 1981 and the fading capacity paper of 1997. The general efficiency figures of class C and class A or AB amplifiers were not checked at a source. The PDC system was left out because its modulation could not be confirmed.
- "Unit 4" is only in the page's <title>, because check_book.py requires it.
- Packet notes: NIT Calicut's course_used is "Static Var Compensation and Harmonic Filtering (EE4034E)", which is a power subject, not wireless. Manipal's unit title "Total Number of contact hours" and the leading "36" of its first topic are left over from the hours table. SRM's course_used is "Wireless Networks" and NIT Surathkal's is "Fundamentals of 5G", which may not fit this unit.

## ec-wireless-u5 · Spread Spectrum and Multiple Access

- Packet unchanged. check_book.py --ncert --render OK: 6 chapters, 62 figures, 6 of them with a 3D model.
- Packet error: `course_used` is "Static Var Compensation and Harmonic Filtering", which is not a Wireless Communication course.
- Packet error: one topic list is about networking and packet reservation (PRMA), not this unit.
- The other-cell interference (f = 0.44 at path loss exponent 4) was computed for this book over 60 rings of cells.
- Checked in the standards by the checking thread: GSM (ETSI TS 145 002), W-CDMA (ETSI TS 125 211 and 125 214), GPS (IS-GPS-200N), Bluetooth 1.1. LTE and 5G NR values were checked on secondary pages only.

## ec-wireless-u6 (Wireless Networks and Standards), 25 Dec 2026

- Written on Opus 5.6 and checked by a separate thread (two rounds; report in the project folder, plans/btech-books/checks/ec-wireless-u6.md). check_book.py --ncert --render prints OK: 9 chapters, 44,502 words, 36 figures (31 drawings and 5 pairs of technical drawing and 3D step model, plus print stills), 54 chapter examples and 5 mixed, 103 chapter exercises and 11 mixed.
- Packet errors: in `where`, the "course_used" of one institute is "Static Var Compensation and Harmonic Filtering (EE4034E)", which is not a wireless course; another institute's topic list for this unit holds laboratory experiments. Neither was used.
- The packet has the fixed network (PSTN), GSM to 5G, WLAN, sensor networks and mobility in one unit. All 9 subtopics were kept, in packet order.
- Not read in an official table: the largest LTE transport block of 75,376 bits, the EDGE rates per slot, the eight codes of IS-95B, the upper edge (3.67 GHz) of India's mid-band, and the DECT and HiperLAN values. They agree with secondary sources or papers.
- Read at the source: TRAI press release 166 of 2026, PIB release 2288305, TS 138 300, TS 145 002, TS 125 211, TS 102 221, ITU-R M.1450-2, RFC 3561, RFC 5944, 47 CFR part 96.

## ee-gtd-u1 (Conventional Power Generation), first of subject, 25 Dec 2026

- Packet errors: the EE3401 unit 1 entry is "Transmission Line Parameters"; only its first topic (structure of a power system) belongs here, the rest belongs to the line parameters unit. EEPC17 is counted for the subtopics but its entry lists no topics. EE403N lists only nuclear topics, nothing on steam, hydro or gas.
- Standards and rules checked at a source: IS 6512:2019 (replaces the 1984 edition), IS 7396 (Part 1):1985, IS 12800 (Part 1):1993, AERB/NF/SC/S (Rev. 1) 2014, siting guidelines of 1987, Grid Code 2023, ash notification of 31 December 2021, G.S.R. 465(E) of July 2025.
- Current facts that will age: installed capacity on 31 March 2026, breeder first criticality 6 April 2026, Finnish repository licensed in October 2026 but not yet in use, combined cycle record 64.18 %.
- Assumed values: the cost figures in the nuclear cost example, as the example says.
- Question kinds: no past papers were counted for this subject, so "often" is a judgement. Descriptive kinds have full written answers in the exercises and question bank, not a worked example.
- The page title keeps "Unit 1" because check_book.py asks for it; it appears nowhere else in the book.
- Checked by a separate thread, two rounds, passed.

## ee-gtd-u2 Power Plant Economics
- Packet: cost of energy, depreciation and tariffs are standard topics of this unit but have no subtopic of their own. Tariffs are taught in the maximum demand chapter; cost of energy and depreciation in the factors chapter. A subtopic for each would be better.
- Packet: the NIT Trichy `where` entry is a distribution unit. Only its power factor improvement part belongs here.
- "Unit 2" stays in `<title>` only because check_book.py insists on it; nothing else that students see has a unit number.
- India's record demand of 270.8 GW (21 May 2026) is quoted from Down To Earth, which cites the Ministry of Power.
- B. R. Gupta, Generation of Electrical Energy: chapter names left out because they could not be confirmed.
- Checked by a second thread: two rounds, 15 points, all fixed.

## ee-gtd-u3 (Transmission Line Parameters), 25 Dec 2026

- Packet: no errors found; all 7 subtopics written as chapters.
- Indian Standard: IS 398 (Part 2):1996 (ACSR conductors) has been replaced by IS 398 (Part 2):2025, fourth revision. The book names the 2025 edition as the one in force and quotes sizes and resistance limits from the 1996 text, which can be read in full. The final draft of the 2025 revision keeps the resistivity limit (0.028264 ohm mm2/m) and lowers the limits per kilometre a little (0.1363 for 30/7 of 3.00 mm, 0.0677 for 54/7 of 3.18 mm, 0.0549 for 54/7 of 3.53 mm). The published 2025 text was not seen.
- "Unit 3" appears only in the page <title>, because check_book.py requires it. Headings and captions carry no unit or chapter numbers.
- Beyond the syllabus: eight wires per phase at 1000 kV (CSEE overview, 2020) and HSIL bundles off the circle (Khan and Ghassemi, CEIDP 2023) were both opened. A claim of equal charge on every wire was removed because no source was found.
- Checked by a separate thread in two rounds; every number was recomputed in Python.

## ee-gtd-u4 (Performance of Transmission Lines) new book, 25 Dec 2026

- 8 chapters, 32 drawn figures, 4 turnable 3D models (three-phase line with R, L, C and G; EHV shunt reactor; four-conductor bundle with corona ring; line-to-cable junction with arrester), each beside a technical drawing. 55 chapter examples, 112 exercises, a mixed set (5 and 12), 14 long questions. 99 question kinds, 60 with a worked example; the other 39 (mostly short statements) are exercises with answers.
- Packet: nothing wrong found. All 15 Anna topics and all 9 NIT Trichy topics are covered. The NIT Trichy `where` entry has an empty title. Travelling waves is listed by one syllabus only.
- Line data come from the CEA draft first amendment (2024) to the Manual on Transmission Planning Criteria, Annexure II, and the book says it is a draft. Voltage limits: CEA Grid Standards 2010. Arresters: IS 15086 (Part 4):2017.
- Peterson's F values, the surface factors and the 80% foul-weather rule were confirmed on teaching pages and in a paper, not in the original papers.
- Sources: the edition, year and chapters of Kothari and Nagrath could not be confirmed, so only authors, title and publisher are given.
- The page `<title>` keeps "Unit 4" because check_book.py requires it; no unit number appears in the page itself.

## ee-gtd-u5 (Overhead Line Design and Insulators), 25 Dec 2026

- 6 chapters, 32 figures (8 with a 3D model beside the technical diagram), 50 worked examples, 95 exercises and a question bank. Checked by a separate thread; all numbers recomputed twice.
- Packet: "Methods of grounding" is marked as covered by two universities, but the topic list of the second one (Transmission and Distribution of Electrical Energy) does not name grounding. `subject.course_names` and `course_used` also hold courses that do not belong to this subject (Thermal Power Plant Instrumentation; Advanced Materials for Energy Generation and Storage).
- check_book.py insists on "Unit 5" in the page title, although students should not see unit numbers. The number stands only in the `<title>`.
- Read in an older edition only: IS 802 (Part 1/Sec 1):1995 (revised 2015) and IEC TS 60815-1:2008 (second edition November 2025). The book says so.
- Not confirmed at the source: the clearance schedule of the CEA 2023 regulations (not quoted), the air density formula and U10 = U50(1 - 1.3 sigma) of IEC 60060-1, the traditional insulator test values (from a teaching site, marked as textbook values), and the year 1917 of the Petersen patent.
- Older clearance rule (Indian Electricity Rules 1956, rule 77): 5.2 m plus 0.3 m for every 33 kV above 33 kV, so 6.1 m holds for 132 kV and not for every lower voltage.

## ee-gtd-u6 (Underground Cables and Distribution), 25 Dec 2026

- Packet: only two universities' lists stand behind this unit, and the cable topics are in neither `where` list, although the first four subtopics are about cables. All 9 subtopics were written as named.
- The `<title>` keeps "Unit 6" because check_book.py asks for it. No other visible text has a unit number.
- Standards as listed by BIS in December 2026: IS 7098 (Part 1):2025, (Part 2):2011, (Part 3):1993; IS 1554 (Part 1):1988; IS 1255:1983; IS 3961 (Part 6):2016 and (Part 7):2017; IS 1180 (Part 1):2014; IS 12360:2026 (based on IEC 60038, 230/400 V). IS 692:1994 is withdrawn.
- The +6/-9 % limit at 11 kV is in the 2024 draft of IS 12360 and in the JERC Electricity Supply Code Regulations, 2010; the final edition of IS 12360 was not seen, so the book names the supply code (a 2018 code has followed it).
- Surge impedances follow ee-gtd-u4: 378, 370, 309, 267, 240 ohm at 132, 220, 400, 765, 1200 kV.
- Not confirmed at a source: the scope of IEC 60853, IEC 61850 as the language of digital substations, "homopolar links are rarely used". IEC 60287-3-2:2012 was seen as a catalogue title only.

## ee-protect-u1 (Protection Fundamentals and Fuses), new book, 25 Dec 2026

- Written with Opus 5.6 and passed by a separate checking thread. 46 worked examples, 83 exercises, 12 full-prose bank answers, 19 figures; 6 of them pair a drawing with an inline WebGL model (no library).
- Packet errors: one `where` entry has `course_used` "High Voltage Engineering"; it should be that university's Protection and Switchgear course. Another entry lists "earthing and neutral grounding practices" here, but our syllabus has them in unit 6. An entry also lists relay definitions, codes and standards, classification and characteristic functions here; they belong to unit 2 (Relays). Only two `where` entries exist, so the depth was set from those and the standard textbooks.
- Standards checked with BIS: IS 13703 Parts 1 and 2 are withdrawn (now IS/IEC 60269-1:2014 and 60269-2:2016); IS 2705 and IS 3156 (1992) are withdrawn (now IS 16227 Parts 2, 3 and 5); IS 2086:1993 is current. Fault clearing times: CEA (Grid Standards) Regulations, 2010, Table 4, read on a SlideShare copy.
- Computed or typical, not measured: the fuse curves, CT excitation curves and critical-clearing curves; the captions say so. Shares of fault types are given as approximate because sources disagree.
- The words "Unit 1" are only in the `<title>`, because check_book.py requires them there.

## ee-protect-u2 (Relays and Relaying Schemes), 25 Dec 2026

- New book: 8 chapters, 31 figures, 6 of them with a 3D model (hinged armature, induction disc, induction cup, core-balance CT, balanced beam, carrier equipment). Every drawing, graph and model is original. Checked by a different thread; 13 findings and 2 small edits applied.
- Packet: one syllabus list puts digital relaying algorithms (least squares, differential equation, travelling wave) here. They belong to the Static and Numerical Relays unit and are only mentioned in the "beyond" boxes.
- Packet: one `course_used` entry is a High Voltage Engineering course, not Protection and Switchgear.
- Packet: protection philosophy and primary and backup protection, listed here by some syllabi, are covered in the first unit.
- check_book.py insists on "Unit 2" in the page title tag; no unit number is visible on the page.
- Seen only as copies, not on the issuing body's site: the 2010 grid standards clearance times (100 and 160 ms) and the March 2014 model setting calculations. The Merz-Price patent date could not be confirmed, so the book gives none.

## ee-protect-u3 (Static and Numerical Relays), 25 Dec 2026

- New book: 6 chapters, 16 figures, 4 3D models with matching drawings; checked by a different thread and passed.
- Packet notes: the NIT Surathkal entry for this unit mixes in apparatus protection (transformer, alternator, motor, busbar), which belongs to unit 4 here. The NIT Calicut entry lists overcurrent, directional, differential and distance relays and relay coordination, which belong to unit 2, and pilot and travelling-wave schemes. The NIT Trichy entry adds apparatus and line protection (unit 4). These topics are not taught again in this book.
- Typical values, not from a standard: burden of electromagnetic relays, GOOSE repeat intervals, output-relay and breaker times, relay life. Pickup crossing times of the full-cycle Fourier algorithm come from a simulation (20 samples a cycle, no offset).
- IEEE C37.2-2022 and IEC 62439-3:2021 were confirmed from publishers' listings, not from the documents. BIS adoption of IEC 60255-151 is the 2009 edition.

## ee-protect-u4 (Protection of Power Apparatus), new book, 25 Dec 2026

- 7 chapters, 43 figures, 5 3D models (turbo-generator, Buchholz relay, oil transformer, metal-clad switchboard with frame leakage protection, bimetal overload relay). 52 chapter examples and 84 exercises, a mixed set of 5 examples and 12 exercises, 13 long bank answers in full. Written and checked by two different threads on Opus 5.6; every number recomputed by both.
- Packet data, for the subject: `course_names.anna` holds "IP Core Design and Protection" (a chip-design course) and "High Voltage Engineering"; `course_used.anna` is "High Voltage Engineering (EE3701)", but the course for this subject is "Protection and Switchgear". High Voltage Engineering also appears for three other universities.
- Packet data, for this unit: the `nitk` topic list also holds static relay topics (duality theorem, phase and amplitude comparison) that belong to the static relays unit. The `nitc` list names the protection of reactors, boosters and capacitors, which no universal subtopic covers; the book does not teach it (syllabus gap).
- Not verified: the limits of negative sequence current are from IEC 60034-1:2010 and were not compared with IS/IEC 60034-1:2022. The trip-class times of IEC 60947-4-1 were taken from a maker's data sheet, not from the standard. IEEE C37.96 (motor protection) is not cited, because its 2012 edition is listed as inactive.
- The page title keeps "Unit 4" only because check_book.py requires it.

## ee-protect-u5 (Circuit Breakers), 25 Dec 2026

- 8 chapters, 41 figures, 9 of them with a 3D model beside a matching drawing. Checked by a second thread and passed.
- Packet: two `where` entries do not belong to this unit. The EE3701 entry is a High Voltage Engineering unit, "Dielectric Breakdown", and the EE4028E entry is "Over voltages and Causes of Fault". Both fit the insulation or overvoltage units better.
- Topics from the lists with no chapter of their own: isolators and earthing switches are in the air-break and air-blast chapter, auto-reclosing and specifications in the ratings chapter, capacitor switching in the current chopping chapter.
- Standards: IS/IEC 62271-100:2021 is current. IS 13118:1991 is withdrawn, and the book quotes its limit curve as withdrawn. The text of the 2021 standard was not opened.
- Not confirmed on an open page: the copper-chromium chopping current of 3 to 5 A, and the vacuum interrupter pressure below about 0.01 Pa. The start of liquefaction of SF6 near -31 degrees C (filled to 6 bar at 20 degrees C) is a calculation with the CoolProp property library, not a quoted value.
- check_book.py insists on "Unit 5" in the page title, so the browser tab shows it. The page itself shows no unit number.

## ee-protect-u6 (Overvoltages and Insulation Coordination), 25 Dec 2026

- 6 chapters, 27 figures, of which 6 pair a section drawing with a 3D model (tower, metal-oxide arrester, Ferranti surge absorber, transformer with rod gap and arrester, Petersen coil, pipe electrode). 46 chapter examples and 85 exercises, a mixed set of 5 examples and 12 exercises, 11 question bank answers in full. All numbers recomputed in Python and again by the checking thread.
- Packet: no errors found.
- Standards named: IS/IEC 60071-1:2019, 60071-2:2023 and 60071-4:2004; IS 2071 (Part 1):2016; IS 15086 Parts 4:2017, 5:2020, 8:2025 and 9:2019; IS 3043 (third revision, 2026). IS 3070 (Part 1) and IS 15086 (Part 1) are withdrawn.
- Not confirmed on an open page: the volt-time formula V = CFO(0.58 + 1.39/sqrt(t)) for 2 to 11 microseconds (called "an approximate form" in the book), and the safety factors Ks = 1.15 and 1.05 in the 2023 edition of 60071-2 (read in the 1996 text; the free pages of the new edition stop before that clause). The 420 kV pairs 950/1300 and 1050/1425 kV were read from a scan with a disordered table.
- Illustrative and labelled so in the book: the transformer volt-time curve and the proportions of the absorber, the Petersen coil and the pipe electrode.

## ee-drives-u1 (Foundations: Drive Dynamics and Motor Selection), 25 Dec 2026

- Checked by a separate thread in two rounds; passed. 7 chapters, 27 figures, of which 5 are drawings paired with 3D models; all drawn for the book.
- Packet errors: the Anna University row (EI25C10) is a "DC Motor" unit with transformer topics and belongs to a machines course; the Manipal row lists a whole course under this unit; the NIT Surathkal topic list is doubled; the NIT Trichy, NIT Surathkal and Manipal rows have no unit title. Load equalisation, closed-loop control and modes of operation are listed by colleges but are in no subtopic; they are covered in the motor rating and drive components chapters. usual_sem 3 looks early for a drives course. The packet's `out` (03_Books/...) differs from this queue's `out` (books/...).
- Standards: IS/IEC 60034-1:2022 (third revision, BIS, November 2024) supersedes IS 15999 (Part 1):2021. Duty, temperature-rise and excess-torque values in the book are from the open 2004 edition and are labelled so.
- Not verified: the tables of the 2022 edition, IEC 60085 itself (class temperatures taken from the class names in the 2004 edition), IEC 60072-1 (list of common motor sizes). "Insulation life halves for every 10 °C" is given as a rough rule only.
- The browser title keeps "Unit 1" because check_book.py requires it.

## ee-drives-u2 (DC Motor Drives), 25 Dec 2026

- Written and checked by different threads. 7 chapters, 51 worked examples (5 mixed), 102 exercises (12 mixed), 12 bank questions, 4 pre-rendered 3D models. `check_book.py --ncert --render` OK.
- Packet `where` errors: the Anna entry (EI25C10, unit 5, "Tasks") lists tasks on dc generators and transformers, not dc drives; the NITK entry (EE363N, unit 1) is general drive dynamics and heating with its topics repeated, which belong to unit 1; the Manipal entry (MET 3201, unit 2, "Lab component") is a list of laboratory exercises.
- The SRM, NIT Trichy and NIT Calicut entries also list converter control of dc motors. The book leaves it to the unit on converter-fed dc drives.
- The packet's `out` path starts with `03_Books/`, the queue's with `books/`; the queue's path was used.
- `<title>` keeps "Unit 2" because the checker requires it; no unit number is shown elsewhere.

## ee-drives-u3 (Converter-Fed DC Drives), 25 Dec 2026

- Book: 6 chapters, 22 drawings and graphs, 5 3D models each beside its drawing (IGBT module, disc thyristor, drive panel, battery forklift, closed-loop Hall sensor), 42 chapter examples and 84 exercises, 5 mixed examples and 13 exercises, 12 long questions with full answers. All numbers computed in Python. Checked and passed by the "Check Electric Drives books" thread. check_book.py --ncert --render: OK.
- The unit number stays only in the page title, because check_book.py requires it there.
- Syllabus data: one `where` entry (Manipal, MET 3201, unit 1) lists the whole course and not this unit. Starting, Ward Leonard and transient analysis in the SRM and NIT Trichy lists belong to unit 2 of the universal syllabus and are not taught again here.
- Topics in the lists with no subtopic of their own: power diode, BJT and TRIAC are covered inside "Power devices for drives", and field weakening with a field converter inside the three-phase chapter.
- Typical values that rest on general practice and not on one opened source: the 15 kW limit for single-phase drives, contactor and field reversal times, the 150 to 165 degree inversion limit, device drops and frequency ranges.
- Sources opened: ABB DCS800 catalogue (480 V and 430 V dc on a 415 V supply), Hitachi Energy, Infineon and LEM product pages, NPTEL course 108104140.

## ee-drives-u4 (Induction Motor Drives: Stator Control), new book, 25 Dec 2026

- 8 chapters, 61 worked examples and 109 exercises with answers, 11 long questions answered in full, 69 figures counted by the checker, 5 3D models (still views and turning steps stored as pictures in the page).
- Packet: several syllabus lists for this unit also name d-q axes, vector control and starting methods. Vector control belongs to the next unit (Rotor Control and Vector Control), so it is only pointed to here, and starting is covered briefly. No subtopic was added or moved.
- The page title keeps the unit number only because check_book.py asks for it.
- From common practice, with no opened source: IGBT carrier frequency of 2 to 16 kHz, a 5 to 10 % derating margin for inverter supply, and a cycloconverter output limit of about one third of the supply frequency.
- Checked against web pages: Dahlander connection (invented 1897), IEC 61800-9-2:2023 with Amendment 1:2025.

## ee-drives-u5 (Rotor Control and Vector Control), 25 Dec 2026

- Written from the packet: 5 chapters, 21 flat figures and 4 3D models beside their technical drawings, 32 chapter examples and 63 exercises, 5 mixed examples and 11 mixed exercises, 11 question bank answers. Checked by a separate thread: passed after one round of figure fixes.
- Packet, `course_names`: Manipal's "Design of Mechanical Drives" is a machine design course, not Electric Drives. Remove it.
- Packet, `usual_sem` is 3, but this unit needs power converters and machines first. Check it against the course tables before it is shown to students.
- Syllabus gap: one syllabus lists direct torque control and field weakening by name, but no subtopic has them. Both are taught inside the vector control chapter.
- Naming: "static Scherbius" means the diode rectifier with a line-commutated inverter in some syllabi and the two-way converter in others. The book gives both ways in a table.
- check_book.py insists on "Unit 5" in the page title, so the title keeps it; nothing else in the page shows a unit number.

## ee-drives-u6 (Synchronous and Special Motor Drives), 25 Dec 2026

- 7 chapters, 65 figures (stills and print strips included), 7 interactive 3D models (synchronous motor, load angle, PMSM rotors, BLDC motor, switched reluctance motor, hybrid stepper, servo motor), all beside technical drawings. No borrowed images. Checked by a separate thread: 11 points in the first round, passed in the second.
- Packet: the EI25C10 entry (Electrical Machines and Drives, unit 4) lists power devices and dc and ac drives in general; only "Servo drives VFD" touches this unit, so its coverage of the synchronous, PMSM and BLDC subtopics should be checked against the full syllabus. The MET 3201 entry is the whole-course description, not one unit. ICPE44 unit 5 has an empty title.
- Packet: "Self-controlled and load-commutated synchronous motor drives" is tagged advanced with one university, but 21EVC302J also lists self-control and current source inverter fed drives. It was written as a full chapter.
- Topics in the lists without a subtopic of their own: cycloconverter-fed drive (taught in the self-control chapter), sensorless and model predictive control of the PMSM (taught in the PMSM chapter), synchronous reluctance motor (short treatment only), linear induction motor and universal motor (not covered here).
- The page `<title>` has "Unit 6" because check_book.py requires it; no other visible text has a unit number.
- Not confirmed at a source: the Dubey textbook entry was seen only in search results, not at the publisher; IEC 61800 seen in search results only; typical bandwidths of servo loops are usual engineering ranges without one source.

## ce-env-u1 (Environmental Engineering, unit 1) syllabus-data notes
- `where` anna: "Equipment for Pollution Control" is an air/water pollution equipment course, not water supply.
- `where` manipal: course_used "Pollution Control and Safety in Chemical Industry (CHE 2224)" is a chemical engineering course, not civil water supply.
- `where` nitt: "Energy and Environmental Engineering" is not a water supply course.
- `where` iitb and nitk: the topic lists describe the whole course (sewage treatment included), not this unit.
- `where` nitc: the list also holds risk assessment, microbial growth and treatment topics that belong to other units.
- Gaps: "risk assessment" and "water quality for irrigation, industry and other beneficial uses" have no subtopic of their own; both are covered in the drinking water standards chapter.
- The checker requires "Unit 1" in the page title; it is the only unit number left in the book.

## ce-env-u2 (Water Treatment Processes), 25 Dec 2026

- Packet used unchanged; one chapter for each of the 8 subtopics. NCERT style: 61 examples, 125 exercises, 14 full long answers, 43 figures, 14 of them with a 3D model beside the drawing.
- Syllabus gap: one syllabus lists rain water harvesting and the protection of water bodies, but no subtopic of the packet covers them.
- Page rule: the browser-tab title says "Unit 2" because check_book.py asks for it; nothing else in the book carries a unit number.
- Standards: IS 8419 (Part 1):1977 on filter media is superseded by IS 17955:2023; IS 299:2012 (alum) is current. Only their BIS status pages were read, so the book quotes no limits from them.
- Not confirmed at source: rapid filter values and grain sizes of carbon (usual practice, not credited to the CPHEEO manual 2024), the HOCl pKa formula, the US EPA CT values, energy use and rupee prices (usual or assumed values).

## ce-env-u3 (Water Conveyance and Distribution), 25 Dec 2026

- Packet unchanged; one chapter per subtopic (8). No subtopic is in the wrong unit.
- Topics that syllabi list for this unit but no subtopic names: pumping stations and their operation, leak detection and maintenance of distribution systems (CE3303), and saline water intrusion (CEPC17). They are treated inside the chapters that fit best. A later packet could name pumping and leak detection as a subtopic.
- The entries of 21CEC203T, CE 433 and CE254N hold the topic list of a whole course unit (demand, sources, treatment, even wastewater), not only of this unit. The titles for CE 433, CEPC17 and CE254N are empty.
- Left without a year or edition in the book, because the current one could not be confirmed: IS 784, IS 3589, IS 1239 (Part 1), and the textbook by S. K. Garg. IS 12288 is quoted with "a margin" over static pressure because the scan of clause 8.3 b) is unclear. A draft to replace IS 8329:2000 is in circulation.
- The page <title> keeps "Unit 3" because check_book.py requires it. No other unit number is shown to students.

## ce-env-u4 (Sewerage Systems and Sewage Characteristics), 25 Dec 2026

- Packet unchanged. All 7 subtopics are chapters, and no error was found in the packet.
- 7 chapters, 36 figures (10 with a 3D model beside the drawing), 49 chapter examples and 102 exercises, plus 5 mixed examples and 13 mixed exercises. A separate reader checked it and passed it; check_book.py --ncert --render prints OK.
- Read at the source: IS 4111 (Part 1):1986 (manhole spacing and sizes), IS 3025 (Part 44):1993 (3-day BOD at 27 °C), CPHEEO 1993 (sulphide formula, infiltration, inlet time), CPHEEO 2013 chapter 3 (infiltration limit, 3 m/s, 0.8 depth), peak factors 3.0 to 2.0, and the current years of IS 458, IS 4127 and the IS 3025 parts quoted.
- Not opened at the source: the CPHEEO 2013 pages with 27 g BOD per person, 80 % return and the minimum velocities 0.6 and 0.8 m/s; the text of IS 3025 (Part 44):2023; current editions of IS 651 and IS 8329, which are quoted without a year.

## ce-env-u5 · Wastewater Treatment and Disposal (25 December 2026)

- Checked by a separate thread and passed. 9 chapters, 43 figures, 13 3D models, 67 worked examples.
- Packet: the NITK, IIT Bombay and NIT Calicut `where` entries are descriptions of whole courses, not of this unit. The Manipal course used here (Pollution Control and Safety in Chemical Industry) belongs to another subject. SRM lists septic tanks, which no subtopic names; they are worked in "Aerobic and anaerobic treatment concepts".
- check_book.py asks for "Unit 5" in the title tag; the visible page has no unit number.
- Values from the CPHEEO manual of 1993 (activated sludge, trickling filters, thickeners, digesters, 45 g of BOD per person) and of 2013 (screens, grit, weir loading, 27 g of BOD per person). Septic tank from IS 2470 (Part 1):1985, clauses 3.4.5 and 3.4.6. Edition years from the BIS committee list.
- Not opened at a source: the four nitrifier constants (0.90, 0.17, 1.072, 1.029), which are the usual textbook values, and the edition of Garg.

## ce-env-u6 (Solid Waste, Air and Noise Pollution), 25 Dec 2026

- Packet: the subtopics name six universities, but `where` holds entries for two only, so the depth of the other four could not be read. The Manipal entry is a pollution control and safety course for chemical engineers; its nutrient and hydrologic cycles, effluents of fertiliser, refinery, pulp and tannery plants, ventilation, lighting and labour relations belong to other units and were left out. No subtopic is in the wrong unit.
- Rules used: Solid Waste Management Rules, 2026 (press release summary); the liner values come from the Rules of 2016. Air Act penalties as amended from 1 April 2024, with the section 39D exception.
- Confirmed at a source after the check, no change to the book: Bhopal (Supreme Court judgment of 14 March 2023 for the date, 5,295 deaths and 5,27,894 injuries; UK Health and Safety Executive case page for methyl isocyanate and the entry of water; a CAG page for the 1986 Act following it); Bharat Stage VI from 1 April 2020 (PIB release 1573815); National Green Tribunal Act, No. 19 of 2010, with appeals under the Air Act in section 16(f) (India Code); 850 °C for at least 2 s (Directive 2010/75/EU, Article 50(2)).
- Not opened: the schedules of the 2026 Rules. The book quotes no figure from them.

## ce-mat-u1 (Stones, Bricks, Lime and Other Materials), new book, 25 Dec 2026

- Packet audit: consistent, with three points. One course name has the typo "Sustainale". One syllabus list holds the topics of many other units. One of the ten universities lists no course for this subject.
- Standards replaced lately, for the other units of this subject: IS 1077:2025 (the 1992 edition was withdrawn on 26 Feb 2026), IS 2062 (Part 1):2025 (the 2011 edition was withdrawn on 29 June 2026), IS 654:2023, IS 1121 (Part 1):2023, IS 1706:2024. The book gives the 1992 limits of IS 1077 and the 2011 values of IS 2062, and says so.
- Read in older editions, and said so in the sources list: IS 1121 (Part 1), IS 1125, IS 1126, IS 1706, IS 3495 and IS 15622.
- Not confirmed by the checker: the tile absorption groups of IS 15622; the texts of IS 1125:2013, IS 1126:2013 and IS 1121 (Part 1):2023; the lime cementation index bands and clay percentages; the hardness, toughness and attrition guide values. The book calls the guide values rules of thumb.
- Question kinds were built from the syllabi and textbooks, not from real exam papers.
- check_book.py makes "Unit 1" compulsory in the page title. It is the only place where the unit number appears.

## ce-mat-u2 (Masonry and Building Components), 25 Dec 2026

- Packet unchanged: 9 chapters. One `where` entry is a whole-course description, not a unit list, and one course name has a typing error ("Sustainale").
- check_book.py insists on "Unit 2" in the page `<title>`; no other unit or chapter number is shown to students.
- Editions checked in the BIS committee lists (December 2026): IS 1597 (Parts 1 and 2):1992, IS 2212:1991, IS 1905:1987, IS 4326:2013, IS 1904:2021, IS 1080:1985, IS 6403:1981, IS 2911 (Part 3):2021, IS 3764:1992, IS 456:2000, IS 14687:1999, IS 1661:1972, IS 1003 (Part 1):2003, IS 2202 (Part 1):2023, IS 2750:1964 are in force. SP 7:2026 replaces NBC 2016.
- Not read: IS 3696:2026 (scaffolds and ladders) and the final text of IS 1200 (Part 12):2026 (plaster measurement). The book quotes IS 3696:1987/1991 and the 1976 plaster rules and says so; the published draft of Part 12 keeps the same deduction limits.
- Not confirmed: the edition of Sushil Kumar, *Building Construction* (listed without one).

## ce-mat-u3 (Cement, Aggregates and Admixtures), 25 Dec 2026

- Packet: no errors found. All 7 subtopics written; no chapter held.
- `check_book.py` requires "Unit 3" in `<title>`; the unit number appears nowhere on the page itself.
- Editions: IS 6452, 6909, 8041 and 8043 are in force as 2026 editions, but their text was not available. Only number and year were checked. The rapid hardening limits (325 m²/kg, 16 and 27 N/mm²) are from IS 8041:1990 and are marked so in the book.
- IS 9103:1999 was read as scanned text. Amendment 1 (2003) gives the final set of a retarding superplasticizer as "Max +3, Min not set"; the page image was not seen.
- Not confirmed in an opened source: the usual length of a 5 m kiln (60 m or more), the flame temperature (near 2000 °C), typical particle sizes and oxide ranges of the mineral admixtures, and the sea water salt figures (35 g/l salts, 19 g/l chloride, about 3 g/l sulphate). The cementing efficiency factors 0.35 (fly ash) and 0.6 (slag) are assumed values, stated as such.
- Six models (kiln, Vicat, Le Chatelier, impact tester, flow table, precipitator) stand beside matching drawings; the frames and the precipitator are simplified forms, said so in the captions.
- Checked by a separate checking thread: 244 values recomputed, 15 corrections made, passed on the second round.
- Printing fix after the pass: the page now opens every answer for printing (all 146 answers found in the PDF; before, most were missing). The shell itself does not do this, so other books may need the same line.

## ce-mat-u4 (Fresh and Hardened Concrete), new book, 25 Dec 2026

- 8 chapters in packet order, 24 figures drawn for the book, 12 of them with a 3D model. Checked by a different thread: 21 corrections, all fixed.
- Packet data: no error found in the unit's subtopics. `check_book.py` needs "Unit 4" in the page title, so the unit number stays in `<title>` only.
- Indian Standards: pulse velocity limits follow Amendment 1 (2019) to IS 516 (Part 5/Sec 1):2018. IS 456:2000 values include Amendments 4 and 6 where they matter (batching limits, 25 % fly ash, air content).
- Not read at source: the second amendment to IS 516 (Part 5/Sec 1):2018; the 2024 edition of IS 6461 (Part 7), so its workability definition is from the 1973 edition; IS 456 Amendment 4, known from a clause table. The page says which edition is meant.
- The fifth revision of IS 456 is still a draft. Check the exposure, cover and modulus values when it is issued.

## ce-mat-u5 (Concrete Mix Design and Quality Control), new book, 25 Dec 2026

- Written on Opus 5.6 and checked by a second thread (10 points fixed, then passed). 5 chapters, 28,899 words, 24 figures, 6 of them 3D models beside a scale drawing. Every example and answer recomputed in Python.
- Packet: the `where` list has topics for Anna Univ, NITT and Manipal only, although SRM, IITB and NITK are listed under subtopics; their syllabus text should be added. EN 206 and mixes with supplementary cementitious materials (Manipal) are covered in the IS and ACI chapter and the admixture chapter. NDT is listed under NITT here; it is covered briefly in the quality control chapter.
- Standards read: IS 10262:2019, IS 456:2000 with Amendments 1 to 3 (and Amendment 6, April 2024, through a page reader), SP 23:1982. IS 456 Amendment 4 (2013: batching limits, acceptance table, small quantities) was confirmed by the checker from second sources, not from the amendment itself. ACI 211.1-91 tables come from teaching pages that reprint them.
- The strength curve f = 163/29.2^w is the writer's own fit to three readings of curve 2 of IS 10262:2019; the captions say so. Curves 1 and 3 were not seen and are not used.
- Powers' constant is 240 here and 234 in ce-mat-u4; the book says that both are printed.

## ce-mat-u6 (Special and Sustainable Concretes), B.Tech batch 1, 25 Dec 2026

- Written new on Opus 5.6 in NCERT mode and checked by a separate thread (10 points fixed). All 8 subtopics of the packet are chapters; none was held.
- Packet data: one course name is misspelt ("Sustainale"), and one syllabus list under this unit is a general building-materials unit that does not match its topics. The packet's "out" path starts with 03_Books/, while queue.json has books/civil/ce-mat/.
- check_book.py insists on "Unit 6" in the page title; the number appears nowhere else that students see.
- Standards read in full text: IS 10262:2019 (Annex D is an M70 mix, so the book's worked mix is M75 with other data), IS 456:2000, IS 4926:2003, IS 9012:1978, IS 9142 (Part 2):2018, IS 13356:1992, IS 17161:2020, IS 17452:2020.
- Grid factor 0.727 kg/kWh is named as the 2023-24 value; 0.675 for 2025-26 comes from two compliance sites, because the CEA version 22.0 file would not open.
- Not verified at a primary source: LEED v5 levels of 40, 50 and 60 points (80 is confirmed), the origin of the name Mivan, and textbook ranges for the transition zone, latex dosage and foamed and no-fines densities.
- Kinds with exercises but no worked example are definitions and descriptive notes; they are covered by the text and the full model answers.

## ch-cre-u1 (Kinetics of Homogeneous Reactions), new book, 25 Dec 2026

- Written on Opus 5.6 and passed by a separate checking thread (9 fixes, no wrong numbers). 8 chapters, 21 drawings in 18 figures, 3D models of a stirred reactor, an SN2 transition state and trypsin, each beside a drawing from the same side. 209 printed values recomputed in Python.
- Packet audit: the subtopic list is sound. Four of the seven syllabus entries (IIT Delhi, IIT Bombay, NIT Surathkal, Manipal) list the whole course, not this unit. Batch data analysis and half-life appear in some lists but belong to the next unit, so this book only points to them.
- Checked against sources: HI rate constants (OpenStax); pasteurisation 63 °C for 30 min and 72 °C for 15 s (FSSAI); trypsin model PDB 1GBT (CC0); ammonia ΔG° −32.9 kJ (Purdue); N₂O₄ K = 0.148 (JANAF); Bodenstein and Lind, Z. physik. Chem. 57, 168 (1907); Christiansen and Herzfeld 1919, Polanyi 1920; Lindemann proposed 1921, published 1922; Nobel Prizes 1999 and 2018; Montreal Protocol 1987.
- Not checked against a source: the Atkins entry in the reading list; E₂ = 74 kJ/mol for Br· + H₂ (given as a "take" value); that the question kinds match real papers (they come from the syllabi and textbook topics). Phosgene and NO-oxidation rate values are made up and labelled illustrative.
- 1GBT's first helix record (144–156) is noted there as a single alpha turn, then irregular; the model colours only the helical part (residue indices 143–151, counted from 0).
- Rule conflict: check_book.py requires "Unit 1" in the `<title>`, so it stays there; no unit number shows on the page.

## ch-cre-u2 (Interpretation of Batch Reactor Data), 25 Dec 2026

- The chapter list is sound: 7 subtopics, 7 chapters.
- Several `where` lists cover the whole course rather than this unit (reactor design, recycle reactors and others). The depth was set from the batch-data topics only.
- Autocatalytic reactions with a recycle reactor also appear in the reactor-design unit's syllabus list. This book treats the kinetics and compares mixed flow with plug flow; the best recycle ratio is left to that unit.
- The packet's `out` path starts `03_Books/`, while `queue.json` has `books/`. The `queue.json` path was used.
- The browser-tab title keeps "Unit 2" because `check_book.py` requires it; no other text shows a unit number.
- Question kinds came from the syllabus lists and standard textbook types, not from real exam papers.
- Definition, procedure, derivation and comparison kinds have no worked example of their own; they are answered in full as questions.
- An independent check recomputed the examples, check lines and exercises and passed the book after 8 fixes to labels, drawings and wording.

## ch-cre-u3 (Design of Ideal Reactors), 25 Dec 2026

- New book in the NCERT-style format: 8 chapters, 27 figures (6 of them a 3D model beside a section drawing), 49 chapter examples and 5 mixed, 92 chapter exercises and 10 mixed. All arithmetic recomputed in Python; checked by a different thread (7 fixes, all applied).
- Packet unchanged. The `where` entries of five syllabi (IIT Delhi, IIT Bombay, NIT Trichy, NITK, Manipal) are whole-course topic lists labelled unit 1, not this unit.
- `space-time-and-space-velocity` is tagged "added" although it is a standard topic of this unit.
- 3D models use a small viewer without a library (orthographic, depth buffer). A label hides while its part is hidden or its words would cover the model.

## ch-cre-u4 (Design for Multiple Reactions), 25 Dec 2026

- Written new in NCERT style: 6 chapters, 21 figures, 4 of them with a 3D model beside a section drawing (tube bundle, chlorination vessel, side-feed tube, three tanks with split feed). Examples / exercises: 7/14, 7/14, 8/14, 6/13, 7/13, 5/10; mixed 5/12; 12 bank questions with full answers. Checked by a second thread and passed.
- Packet: all 6 subtopics written as given. The IIT Delhi `where` entry is a whole-course topic list, and the NIT Surathkal entry (unit 1) covers equilibrium, kinetics and ideal reactors together, so neither shows the depth of this unit. "Optimum yield and conversion in CSTR and PFR" is tagged advanced (one syllabus), so its chapter is shorter.
- Sources behind the industrial figures: 15 to 40 mol of water per mole of ethylene oxide (US 10,710,947); o-xylene oxidation at about 340 to 440 °C, 78 to 80 % selectivity, 10,000 tubes or more (US 7,226,567); iron(III) chloride catalyst for benzene chlorination (US 4,235,825). All three were read through a page-reading tool. The Denbigh (1958) and van de Vusse (1964) papers were confirmed from their records, not read in full. The chlorination vessel is a teaching model.
- "Unit 4" appears only in the browser title, because check_book.py requires it. Rate constants and costs in the examples are practice values.

## ch-cre-u5 (Non-Isothermal Reactor Design), new book, 25 Dec 2026

- Packet: no errors found, all 6 subtopics written. One tag to look at: "Heat exchange in batch, CSTR and PFR" is tagged advanced, although heat exchange is standard in this unit, so it was written at full length.
- Checked by a second thread and passed. 6 chapters, 29 figures, 5 of them a 3D model beside a section (stirred tank with coil, adiabatic packed bed, tank with outside cooler, four-bed SO2 converter, ammonia converter with cold gas between beds). Models and sections are for teaching and not to scale.
- Examples / exercises: 7/12, 8/12, 8/11, 7/12, 8/13, 7/13, mixed 5/12, plus the question bank.
- Chosen as given data, not taken from a source: the reaction A to B (k = 0.050 per min at 330 K, E = 80 kJ/mol), the reversible reaction A to B and back (K = 30 at 330 K), and Kp = 0.23 bar for styrene at 873 K. Ammonia and SO2 equilibrium uses ideal gas.
- Checked at the source: the textbook editions, van Heerden 1953, Bilous and Amundson 1955, the CSB report on T2 Laboratories, US patents 3,475,136 and 4,696,799 (70 to 325 bar, 340 to 525 °C for ammonia synthesis).
- Unit number: only the page title carries it, because check_book.py asks for it.

## ch-cre-u6 (Non-Ideal Flow and RTD), batch 1, 25 Dec 2026

- 6 chapters, 51 worked examples (46 in chapters, 5 mixed), 91 exercises, 12 question bank answers in full prose, 27 figures, 7 of them 3D models beside a section drawing. Passed by the checking thread; check_book.py --ncert --render: OK.
- Packet: used as it stands. One syllabus list names "F and I curves", so the internal age distribution is taught in the first chapter. Two small data errors: "Non-ideal flow" is split into two topics ("Non", "ideal flow") in the nitt list, and the iitd and iitb lists describe the whole course, not this unit.
- Every number was computed in Python. One set of tracer data (mean 12 min, variance 32 min²) runs through the tracer, direct conversion, dispersion and tanks-in-series chapters, so the methods can be compared.
- Zwietering (1959): volume and pages were taken from the reference list of a later paper, because the record of the paper itself could not be opened. The packed bed value ud_p/D of about 2 is the usual textbook value; only the abstract of Miller and King (1966) was read. The list of common tracers is general knowledge.

## ch-cre-u7 (Catalysis and Heterogeneous Reactions), 25 Dec 2026

- New book, checked and passed by a separate thread. 8 chapters, 58 examples and 113 exercises with the mixed section, 34 figures, 10 of them a 3D model beside a section drawing. `check_book.py --ncert --render`: OK.
- Packet note: the `where` lists for this unit hold mostly general reactor topics; one lists "Recycle reactor, auto catalytic reactions", which belongs to the units on reactor design. Catalyst deactivation is in a syllabus list but has no subtopic of its own. The book covers it in the chapters on catalysts, on kinetics and on reactors.
- The title tag keeps "Unit 7" because check_book.py asks for it. Nothing else in the page shows a unit number.
- SO₂ equilibrium: log₁₀K_p = 4956/T − 4.678 (atm) was compared with NIST-JANAF tables O-034 and O-058; the difference is at most 0.06 from 700 to 1000 K.

## m-transforms-u1 (Laplace Transforms), 25 Dec 2026

- Packet made with make_packet.py. NCERT mode: 9 chapters, 79 worked examples, 155 exercises, 13 long questions, 13 figures, 1 3D model (mass, spring and damper, still picture). Checked by a separate thread; check_book.py --ncert --render OK.
- Packet errors: the `where` lists for four universities belong to other topics. SRM lists its Z-transform unit, NIT Trichy numerical solution of ODEs, NIT Calicut Fourier integrals and series solutions, Manipal optimization and probability. Only the Anna and NIT Surathkal lists cover Laplace transforms.
- Syllabus gaps: change of scale, evaluating integrals by transforms and integral equations are common exam kinds with no subtopic of their own (placed in the closest chapters). The error function is not covered.
- "Unit 1" stays in the <title> only, because check_book.py requires it; it is left out of the visible page.
- Not verified: the chapter names given for Grewal and for Boyce and DiPrima.

## m-transforms-u2 (Fourier Series), 25 Dec 2026

- Written from the packet; all 8 subtopics are chapters in packet order. 8 chapters, 28 figures, no 3D model (no physical device in this unit). Nothing held.
- Packet error: the "Harmonic analysis" subtopic credits one university (nitc) whose listed unit is Complex Analysis; its topic is "Harmonic functions", which is a different subject. The match should be removed.
- Every coefficient, sum, table and answer was recomputed numerically by the writer and again by a separate checker.
- Not verified: real exam papers could not be opened, so the question kinds come from the syllabus lists and standard textbooks' exercise types, not from a count of papers.

## m-transforms-u3 (Fourier Transforms), 25 Dec 2026

- Packet made with make_packet.py; all 7 subtopics are written. The checking thread recomputed about 480 results and found no wrong number; its 5 fixes are in.
- Tag to correct: "Convolution theorem and Parseval's identity for transforms" is tagged advanced and matched to one university, but the packet's own lists show convolution at three and Parseval at two. The chapter is written at full length and still shows the tag.
- List to correct: the NIT Calicut entry ("Fourier Integrals") also holds series solutions, Legendre and Bessel topics, which belong to a differential equations unit.
- The finite Fourier transforms chapter is matched to SRM, although its list names only the heat equation for a finite rod. The book solves that rod by finite transforms.
- "Unit 3" stands only in the page title, because check_book.py requires it.
- Question kinds came from one open question collection, syllabus lists and textbook kinds. Real exam papers were not opened, so "often" is the writer's judgement.
- Not opened: the publisher's page for the Dover edition of Sneddon (seen in bookseller listings, ISBN 9780486685229).

## m-transforms-u4 (Z-Transforms and Difference Equations), 25 Dec 2026

- Written by Opus 5.6, checked by a separate thread (1,160 values recomputed, seven wording and figure fixes made). 6 chapters, 28,383 words, 16 figures (34 svg panels), no 3D device models (maths; one computed |X(z)| surface beside its pole-zero plot), 57 worked examples, 104 exercises and 13 long questions with full answers. `check_book.py --ncert --render`: OK. Nothing held.
- Syllabus data: one entry in `where` lists complex analysis and function spaces, and another is a whole-course list (optimisation, probability, numerical methods) with Z-transforms at the end. Neither describes this unit.
- The convolution theorem has no subtopic of its own, although it is listed for the unit, so it is taught in the properties chapter. Pole-zero plots with a computing tool are also listed, and are covered in the standard sequences and long division chapters.
- "Unit 4" appears only in the title tag, because `check_book.py` requires it.
- Not checked against a source: the general remarks in the Beyond boxes (second-order sections, FFT convolution, exponential smoothing, logistic map). The 2nd edition of Oppenheim and Willsky comes from a search result title; its chapter list was seen on the publisher's page.

## m-transforms-u5 (Boundary Value Problems Using Fourier Methods), 25 Dec 2026
- New book, NCERT mode: 6 chapters, 29,066 words, 17 figures (29 drawings); 51 examples in the chapters plus 5 mixed, 80 exercises plus 12 mixed. Checked by a separate thread (361 values recomputed, 7 findings, all fixed).
- Packet error: the Manipal `where` entry (Engineering Mathematics-IV) lists the whole mixed course under this unit: linear programming, probability, numerical methods and Z-transforms as well. Only its PDE lines belong here, and only those were used.
- Nothing in this unit is a machine or a device, so there are no 3D models.
- Transform convention as in the Fourier Transforms unit: F(s) = (1/√(2π)) ∫ f(x) e^{isx} dx.
- Question kinds were compared with only two real exam papers; the rest come from the syllabus lists and standard textbooks.
- Grewal's textbook is not in the sources because its details could not be confirmed.

## m-complex-u1 (Complex Numbers and Analytic Functions), new NCERT-style book, 25 Dec 2026

- Written and checked on Opus 5.6 by two separate threads. 8 chapters, 71 worked examples (5 of them in the mixed set), 122 exercises with answers, 14 long questions answered in full, 20 figures, 4 of them with a 3D view. check_book.py --ncert --render: OK. 266 SymPy and numerical checks passed; the checker's 13 points were all fixed.
- Every question kind marked "often" has a worked example. Kinds were taken from open question papers of 2023 and 2024, an older model paper, one open question bank and one open problem sheet.
- No unit number, chapter number or figure number is shown in the page. "Unit 1" stays in the <title> only, because check_book.py requires it.
- Packet audit: the 8 subtopics and their order are right. The IIT Bombay `where` entry is the whole-course description (with "Part A (60% of the course)" and Part B on function spaces), not this unit. The SRM list holds stray "Tutorial:" items. The Anna, NIT Calicut and Manipal lists also carry conformal mapping, integration or series, which belong to later units. IIT Madras, IIT Delhi and Christ are in `taught_at` but have no syllabus in `syllabi_compared`.
- Syllabus gap: no unit of the subject has a subtopic for the elementary functions (exponential, trigonometric, hyperbolic, logarithm) or for branch points and branch cuts, though the IIT Bombay and NIT Calicut lists name them. This book gives only the basics (e^z, sin z, cos z, Log z and the cut of Arg z).
- From memory, not opened: the full text of the five textbooks listed; the checker confirmed the entries.

## m-complex-u2 (Conformal Mapping and Bilinear Transformation) new book, 25 Dec 2026

- Written on Opus 5.6, checked by a separate thread. 5 chapters, 18 figures (two with 3D drawings: coaxial cable, wing), 55 examples, 97 exercises, 15 long questions. 1280 numeric checks of the results agree.
- Packet: several `where` entries describe a whole course or list topics of other units (the IIT Bombay entry is the whole course; most Manipal and Anna topics belong to other units). The lists also name w = √z, the logarithmic map, two-dimensional electrostatics and the word "homographic"; all are covered. No syllabus gap was found.
- The packet's `out` path is 03_Books/common/m-complex/; in this repo the book is at books/common/m-complex/. The unit was not in queue.json, so an entry was added.
- check_book.py insists on "Unit 2" in the page title, against the brief's rule of no unit numbers. It appears there only.
- Not looked up at the source by the checker: the Grewal and Ponnusamy book entries (the writer confirmed them), the remarks on hyperbolic distance and conformal field theory, and the uses of Schwarz-Christoffel maps.

## m-complex-u3 (Complex Integration and Cauchy's Theorems)

- 7 chapters, 30,517 words, 17 figures (3 pair a 3D surface with a flat map), 59 worked examples, 98 exercises, 13 full question-bank answers. Nothing held. A separate checker thread passed the file with md5 c193168b2b9e8b5ce567b54717d5dfd8.
- 187 results recomputed in Python (SymPy, mpmath, NumPy). The dates, textbook chapters and named references were matched to sources; the other "Beyond the syllabus" remarks were not looked up.
- Packet: several `where` lists span other units (series, residues, conformal maps). The iitb entry is the whole-course description, with function spaces and asymptotics. Its Darboux inequality and saddle points are covered under line integrals and the maximum modulus theorem.
- Packet: the srm list calls the integral formula "Cauchy integral theorem (proof) and formula for derivatives", and the theorem "Cauchy fundamental theorem".
- The identity theorem and the Taylor series are used here (local maximum of |f|, Schwarz's lemma) and credited to the Taylor and Laurent series unit, so that unit needs to prove both.

## m-complex-u4 (Taylor and Laurent Series, Singularities), 25 Dec 2026

- New book, 7 chapters, 19 drawn figures, no 3D models, nothing held. Written and checked by two different threads (Opus 5.6); 406 numeric checks in Python.
- Packet: the "nitc" list (Mathematics III, "Fourier Integrals", series solutions) does not belong to this unit: it has no complex-series content. The "iitb" PH 223 list is the whole-course description, not a unit. The "srm" list mixes conformal mapping (taught in the conformal mapping unit) into this one.
- Syllabus gaps: the argument principle, meromorphic functions and branch points have no subtopic of their own. They are taught inside the Rouche and isolated-singularities chapters.
- check_book.py insists on "Unit 4" in the page's title element, so the unit number stays in the browser tab only.
- Not verified: the chapter titles of Brown and Churchill were confirmed by the writer but not by the checker. Grewal and Ponnusamy are confirmed only as existing titles, so no chapters are named for them.

## m-complex-u5 (Residues and Contour Integration), new book, 25 Dec 2026

- 5 chapters, 20 figures, no 3D models. 252 numeric checks (NumPy, SciPy, mpmath) agree; a separate thread checked the book and passed it.
- Packet: no error in the five subtopics. In one `where` list "conical" contours is probably "sector" contours. Some `where` topics are cut short ("Evaluation of Integral of the type"). `main_course_at` is empty.
- Syllabus gap: asymptotic methods (Laplace's method, stationary phase, steepest descent) are listed by one syllabus and have no universal subtopic. The book only names steepest descent under Beyond the syllabus.
- Covered here although not named in the subtopics: branch-cut (keyhole and logarithm) integrals, poles on the real line, the residue at infinity, summing series with cot. The argument principle and Rouché's theorem are in the Taylor and Laurent series book.
- check_book.py insists on "Unit 5" in the page title; it appears nowhere else in the text students read.
- Grewal and Ponnusamy are listed by author and title without an edition, because no edition was opened.


## Batch 1 print corrections, 25 Dec 2026

- 26 finished books taken from their writers' branches and corrected for print only; text, numbers and drawings are unchanged. When the branches are gathered, these copies replace the writers' copies.
- Answers now open in print: ce-env-u1, ce-mat-u1 (question bank), ch-cre-u1 to u3, ec-measure-u3 (script line for other browsers), ee-gtd-u1 to u4, m-complex-u1 to u3, m-transforms-u1 to u3, me-cad-u1 to u4.
- Table headings no longer in capitals: ce-env-u1, ce-mat-u1 (was right on phones only), ec-measure-u1, m-complex-u1, m-complex-u3.
- ec-wireless-u2: the second drawing of the knife-edge figure prints. ce-env-u1 to u5: drawing and 3D model print side by side; the 3D picture was cut across two pages.
- A short answer stays on the same page as its question in all 26. Chrome ignores break-after on `summary`, so the rule is break-inside on details with a short answer.

## Batch 1 print corrections, second pass, 26 Dec 2026

- Five long formulas ran out of their box and lost their last characters in print: ch-cre-u3, ch-cre-u7, ec-measure-u3, ee-gtd-u3, ee-protect-u1. They now go on to a second line. On screen nothing changes.
- ce-env-u6: the last column of the wind and stability table was cut at the page edge in print. The columns are closer together in print.
- All 71 books were measured again at the A4 print width: no text is cut at the right edge.
