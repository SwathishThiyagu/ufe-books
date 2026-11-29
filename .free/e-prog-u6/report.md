# e-prog-u6: free-model run

- Book: `books/common/e-prog/e-prog-u6.html`
- Status: ok
- Model calls so far: 26 (85,336 tokens in, 188,405 out), 3.9 minutes

## Checker

```
e-prog-u6.html: 9 chapters, 13747 words, 10 figures, 159 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [high] Exam traps, fourth bullet: The bullet says you can use "a supported compound assignment form" after declaration. In C, "compound assignment" means operators like += and -=, which do not work on a whole structure. The construct meant here is a compound literal, so a student is taught the wrong name and will look for an operator that does not exist.
- ch 1 [low] Section 3, sentence on strcpy: The sentence reads "use strcpy(s1.name, "Asha"); from ." The header name has dropped out, leaving a broken sentence, most likely because <string.h> was written as plain text and taken for an HTML tag.
- ch 1 [low] Section 1, sentence beginning "This is why the same tag can be used in many functions": As written, a student may read this as permission to write the same struct definition again inside several functions. In one scope a tag can be defined only once; redefining struct Student in the same scope is an error.
- ch 2 [high] Section 3, traversal steps: The loop condition is missing in two places. The text reads "repeat while i , work on emp[i]" and the bullet reads "Test i ; stop when false." A student copying this gets an incomplete loop with no comparison against the array size.
- ch 2 [high] Quiz Q6: The answer is cut off: "Use for (i = 0; i  so i takes 0, 1 and 2." The condition of the for loop is missing, so the answer is not a valid loop.
- ch 2 [low] Exam traps, fourth bullet: "Go outward to inward: record, then date, then year" contradicts itself: the order given (record, then date, then year) is outside to inside, i.e. inward.
- ch 2 [low] Figure: The rows show three cells but only two fields exist (id, name) plus the inner Date. The third cell holds only the year (2019, 2021, 2022) with no heading, even though the member doj is a whole Date. A student may think Employee has a third plain field.
- ch 4 [low] Section 1, paragraph 3, and Exam traps, trap 1: It says 'The old int bytes were overwritten' and 'Writing one member overwrites the shared bytes'. This is too broad. Writing a smaller member overwrites only the bytes that member occupies; the remaining bytes keep their old contents. That is exactly why u.i can still read as 66 on a little-endian machine, which the chapter never explains, so a student may wrongly believe the whole 4 bytes are destroyed.
- ch 4 [low] Worked example 1, answer line: The example asks four parts (a) to (d), but the answer line answers only (a) and (b)/(c). Part (d), 'Why is reading u.i unsafe?', is left unanswered, so a student revising from the answer box misses the reasoning the examiner wants.
- ch 4 [low] Section 3, paragraph 2: 'A struct with int, float, and char needs at least 9 bytes plus padding' is confusing: 'at least' already allows padding, so 'plus padding' contradicts it. A student can read it as 9 + padding on top of a minimum that already includes padding.
- ch 4 [low] Section 3, paragraph 3: 'The compiler warns when a switch misses an enum case in some tools' is vague — 'some tools' is unclear (compilers? IDEs?) and it hides the useful, checkable fact that this warning is optional and must be enabled.
- ch 5 [low] Section 2, first paragraph: "fprintf turns an int such as 1000 into the four characters 1 0 0 0, then writes a newline" reads as if fprintf always appends a newline. It writes a newline only when the format string contains \n; without it, the digits are all that go to the file.
- ch 5 [low] Quiz Q6 answer: "an invalid mode" is listed as a cause of fopen returning NULL, but the C standard makes an invalid mode string undefined behaviour, not a defined failure return. A student could rely on NULL there.
- ch 6 [low] worked example 1, steps 1–2, and quiz Q3: The example says marks.txt 'initially contains one line: Ravi 87' but never says whether that line ends with a newline. The whole answer (2 records, sum 178) only holds if it does. If the file is the 8 bytes R-a-v-i-space-8-7 with no newline, appending 'Meera 91\n' gives one joined line 'Ravi 87Meera 91', i.e. one record and a corrupted first field.
- ch 6 [low] Section 1, update modes sentence: 'call fseek or fflush when switching from reading to writing and back' is imprecise. In an update stream, fflush is enough only for write→read. For read→write, standard C requires a positioning function (fseek, fsetpos or rewind) unless the read already hit end of file; fflush alone does not satisfy the rule.
- ch 6 [low] Section 2, fgets description: The text says fgets 'stops after a newline' but does not say the newline is stored in the buffer. Students then compare buf to "Ravi" and fail, or print lines with a blank line between them.
- ch 6 [low] Section 2, fscanf return value: Only two return cases are given: the count of items converted and EOF. The third case, 0 (input present but the very first item does not match the format), is missing, so a student seeing 0 does not know what it means.
- ch 6 [low] Section 2 last paragraph and exam trap 5: The non-standard integer functions found in older notes are getw and putw. Writing 'fputw and fgetw' names a pair that students will not find in any header and may confuse them about what to avoid.
- ch 6 [low] Section 2, fputc sentence: 'fputc(ch, fp) writes ch and returns it as unsigned char' hides the return type. The function returns int (the byte value converted to unsigned char, then widened), which is why it can also return EOF.
- ch 7 [low] Section 1: The statement 'fopen sets it to 0' is only true for read and write modes. In append mode the position starts at end-of-file, so a student may be surprised by ftell right after fopen.
- ch 7 [low] Section 1: rewind is described as clearing only the error indicator. It also clears the end-of-file indicator, which matters for the feof discussion in Section 3.
- ch 7 [low] Section 2 and Quiz Q7: fseek(fp, -sizeof(int), SEEK_END) negates a size_t value, which is unsigned; converting that to the long offset parameter is implementation-defined and some compilers warn. It works on common machines but is not clean C.
- ch 7 [low] Section 3: The sentence 'fprintf and fscanf use the same FILE pointer' has no clear meaning in this context and can confuse a reader about how streams are passed.
- ch 7 [low] Quiz Q6: The answer explains only why the loop body runs once more. It omits the key point that the failed read leaves the buffer unchanged, so process() repeats the last record's old data. As written, a student may not see how the double processing happens.
- ch 8 [high] Lead paragraph: The preprocessor is called "a text editor". A text editor is a program a person types into; the preprocessor is a translation phase that rewrites text. Students will repeat this wrong definition in exams and lose marks.
- ch 8 [low] Section 3, conditional compilation paragraph: "#else and #endif close the block" is imprecise. #else does not close the block; it starts the alternative branch. Only #endif closes it.
- ch 8 [low] Section 1 and Quiz Q1: "Every later occurrence of the token N is replaced by 5" is not precise enough. Replacement happens only where N is a separate identifier token; it does not happen inside string literals, character constants, or longer names such as NMAX or xN.
- ch 8 [low] Section 3, #if sentence: "#if tests a constant expression" leaves out that identifiers that are not macros evaluate to 0 in #if, which is why #if DEBUG is silently false when DEBUG is undefined rather than an error.
- ch 9 [high] Section 2: The chapter says argv strings are read-only and that writing argv[1][0] is undefined behaviour. The C standard says the opposite: the strings pointed to by argv, and argv itself, shall be modifiable by the program. A student who repeats this in an exam loses marks.
- ch 9 [high] Exam traps, and quiz Q5: The claim that argv[1] + argv[2] 'adds addresses, not numbers' is wrong. Adding two pointers is a constraint violation in C: the compiler rejects the line int sum = argv[1] + argv[2]; it never runs and never adds anything. As written, the trap and Q5 teach a behaviour the language does not have.
- ch 9 [low] Section 1: The chapter says the shell splits the line at spaces and tabs, but never says what happens when an argument contains a space or a wildcard. ./copy my file.txt and ./copy *.txt behave differently from what a beginner expects.
