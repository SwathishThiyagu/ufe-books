# e-prog-u4: free-model run

- Book: `books/common/e-prog/e-prog-u4.html`
- Status: ok
- Model calls so far: 31 (105,095 tokens in, 194,420 out), 4.3 minutes

## Checker

```
e-prog-u4.html: 8 chapters, 14068 words, 9 figures, 155 KB
OK
```

## For the reviewer

- chapter 7: the figure cannot be drawn: note "sqrt, pow" runs off the right edge; shorten it

## Reviewer notes (after any revision)

- ch 1 [high] Section 2, paragraph on mismatch: The chapter says a prototype float add(int, int); with a definition int add(int a, int b) means 'the call is checked against float but the body returns int' and that the program 'may print a wrong value or fail to link'. This is wrong: when both appear in the same source file the compiler rejects the program with an error such as 'conflicting types for add'. Nothing runs, so no wrong value is printed.
- ch 1 [high] Exam traps, trap 2: Trap 2 repeats the same mistake, saying the mismatch 'makes the call check against the wrong return type'. The compiler does not silently check against the wrong type; it diagnoses the conflicting declarations and refuses to compile.
- ch 1 [high] Section 3, first bullet, and Worked example 1, step 1: The header name is missing: the text reads '#include  for printf' and '#include  so that printf is declared'. As printed, the line gives no header at all, and a student copying it gets a broken include.
- ch 1 [low] Section 1, paragraph on prototypes: Calling a prototype a 'function signature' is loose. A prototype also carries the return type, while a signature is normally the name plus parameter types only, without the return type. A student may repeat the wrong definition in an exam.
- ch 1 [low] Quiz Q4, answer: The answer names the disagreement correctly but leaves the impression that the program still compiles and the call is 'checked against int, int'. The compiler actually rejects the file.
- ch 1 [low] Exam traps, trap 1: 'the next line is read as part of it' is misleading. The compiler is waiting for a { to open the body; when the next declaration starts instead, you get a compile error, not a merged statement.
- ch 1 [low] Quiz Q6, answer: The answer says 'the prototype is known', but in the question the definition sits above main, so what the compiler knows is the definition acting as a declaration. The number 7 is right; the reason is stated loosely.
- ch 2 [low] Section 3, first paragraph: It says a call made with no visible prototype 'is not checked and the behaviour is undefined'. That is too strong. A call is undefined only when the arguments, after the default argument promotions, do not match the parameters of the definition. When they do match, the call is well defined even without a prototype; it just is not checked.
- ch 3 [high] Beyond section: The sentence 'Rust and modern C++ use borrow checking and references to prevent aliasing mistakes' gives C++ a feature it does not have. Borrow checking is a Rust mechanism; standard C++ has references but no borrow checker, so a student can carry away a wrong fact about C++.
- ch 3 [low] Figure (Swap: value copies vs pointer targets): The 'by value' row shows the copies only at entry (x=5, y=9). It never shows x=9, y=5 after the local swap inside swap, so the figure does not make visible that the copies did change while a and b did not. A reader can miss the whole point of the comparison.
- ch 4 [low] Section 3: "Writing int a[][] is wrong because the row length is unknown" uses "row length" for the number of columns, while the next sentence says the first dimension (the number of rows) may be left empty. A student can read "row length" as the row count and see a contradiction.
- ch 4 [low] Section 2: int n = sizeof(marks) / sizeof(marks[0]); stores a size_t result in an int. It works for a five-element array but is an implicit narrowing conversion and the usual textbook type is size_t.
- ch 4 [low] Beyond: "const on the pointer when the function only reads" describes the wrong const. const on the pointer (int * const a) means the pointer cannot change; what protects the data is const on the pointed-to type (const int *a).
- ch 5 [high] Figure (the stacked visibility figure): The figure lists 'Function scope — locals and parameters' as a separate level of visibility. In C, function scope belongs only to goto labels. Variables declared at the top of a function body and the parameters have block scope, exactly as Section 1 says. The figure therefore contradicts the text and teaches a wrong scope category. Its side note 'shorter life' also wrongly suggests parameters/locals live longer than block-scope variables, when their lifetime is the same (until the block exits).
- ch 5 [low] Worked example 1, step 3: 'First call: the initializer is skipped' can mislead. The initializer is not skipped on the first call; it has already run once before main started, so c is 0 when f is first entered.
- ch 5 [low] Section 1, block scope paragraph: A stray double semicolon in 'may each declare int sum;;' — a typo that could confuse a beginner reading the declaration.
- ch 6 [high] Section 1, example code: The example is truncated: 'int factorial(int n){ if(n .' The condition and the return are missing, so students see an incomplete function.
- ch 6 [high] Section 2, last paragraph: 'Use n  for factorials.' is missing the condition; it is unreadable.
- ch 6 [high] Worked example 1, prompt: The prompt is truncated: 'for int factorial(int n){ if(n .' The function is incomplete.
- ch 6 [high] Exam traps, second bullet: 'use n  for factorial' is missing the condition.
- ch 6 [high] Section 1, last paragraph: 'If it moves away, the program still runs forever' is wrong: infinite recursion stops by crashing with a stack overflow, not by running forever.
- ch 6 [low] Section 1, first sentence: 'Recursion is a function that calls itself' defines recursion as a function. Recursion is the technique; a function that uses it is a recursive function.
- ch 6 [low] Section 1, base-case definition: Saying the base case is 'the smallest input' is too narrow; a base case is any condition where no further recursive call is needed.
- ch 6 [low] Section 2, after the unwind sequence: 'This stack grows with call depth' has a wrong article; it refers to the call stack.
- ch 6 [low] Quiz Q3: The trace skips the step factorial(2)=2×factorial(1)=2×1=2, so it jumps from factorial(2) to 2.
- ch 7 [high] Section 2, last paragraph (strcmp sentence): The sentence is corrupted and unreadable: "strcmp("apple","banana") is negative because 'a' strcmp(a,b) == 0, not strcmp(a,b). The return value is not a boolean." The reason is cut off after 'a', and the equality rule is written as the meaningless "strcmp(a,b) == 0, not strcmp(a,b)". A student cannot tell what is being compared with what.
- ch 7 [low] Section 2, ctype.h sentence: "toupper and isdigit, which change or classify one character" suggests toupper changes its argument in place. toupper does not modify c; it returns the converted value.
- ch 7 [low] Section 3 and Exam trap 5: Passing a negative char (other than EOF) to toupper or isdigit is not merely "can be undefined"; it is undefined behaviour.
- ch 8 [high] Section 2, last paragraph: The sentence about angle brackets has lost its example: it reads "Angle brackets, as in , search the system include directories." The include directive was swallowed (probably treated as an HTML tag), so the sentence is broken and the reader never sees what an angle-bracket include looks like.
- ch 8 [high] Worked example 1, step 3: Step 3 shows "main.c: #include ; #include "util.h"; ...". The stdio include is empty, so the shown main.c would not compile (printf has no prototype) and the student cannot see which header supplies printf.
- ch 8 [low] Exam traps, fourth bullet: "Using  instead of "util.h" for a local header" has the same missing text; the recommended form is not shown.
- ch 8 [low] Worked example 1, code block: The single code block mixes main.c and util.c without labels, and it shows the prototype int add(int a, int b); inside main.c. That contradicts step 3, where the prototype comes only from util.h. A student may copy the prototype into main.c and think the header is optional.
- ch 8 [low] Section 3, gcc command block: The block ends with ./app but the shown output is empty, while the program prints the result of add(7, 8). The student is left without the expected result of the command sequence.
- ch 8 [low] Section 2, last paragraph: "Quotes search the current directory first" is not exact. GCC searches the directory of the including file first, then the -I directories, then the system directories. The current working directory is not searched in general.
- ch 8 [low] Section 2, first paragraph: "It does not hold function bodies" is too absolute. A short function marked static inline may be defined in a header so every including file gets its own copy; this is common and causes no multiple-definition error.
