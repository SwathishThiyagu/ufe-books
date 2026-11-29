# e-prog-u3: free-model run

- Book: `books/common/e-prog/e-prog-u3.html`
- Status: ok
- Model calls so far: 22 (76,185 tokens in, 170,763 out), 4.0 minutes

## Checker

```
e-prog-u3.html: 7 chapters, 12734 words, 8 figures, 145 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [high] Beyond: NumPy arrays are grouped with the 'growable forms' that 'double their block when full and copy the old values across'. A NumPy array is fixed-size: it never grows in place, and resizing (np.resize, np.append) allocates a whole new array and copies. The growth factor of C++ vector is also implementation-defined, not always 2×.
- ch 1 [low] Section 1, 'An index picks out one cell': The paragraph has just declared int sales[5]; with no initialiser, and then states 'sales[0] is 40, sales[1] is 25'. That contradicts the later correct rule that an uninitialised array holds indeterminate values.
- ch 1 [low] Section 1, size rule: 'The size in the square brackets ... must be a constant expression' is not true for all of C: C99 allows a run-time size inside a function as a variable-length array, which the Beyond note itself mentions. As written, the two statements contradict each other.
- ch 1 [low] Section 3 average and Worked example 1: total and n are int, so total / n throws away the fraction. 170 ÷ 5 happens to be exact, so the example hides the problem; a student whose total is 171 rupees will print 34, not 34.2.
- ch 1 [low] Section 2 and Exam traps (excess initialisers): 'Give more values than the declared size ... the compiler reports an error and refuses to build' is too strong. It is a constraint violation that must be diagnosed, but GCC only warns by default ('excess elements in array initializer') and still builds the program; Clang does treat it as an error.
- ch 2 [high] Quiz Q5: The loop the question asks about is cut off: it reads "for(i=0;i" and nothing more. The student cannot see the buggy product term (B[j][k]) that the answer refers to, so the question is unanswerable as printed.
- ch 2 [low] Section 2: "Keep k innermost; swapping i and j changes the meaning" is misleading. Swapping the i and j loops only changes the order in which the same C cells are computed; it does not change the result. What actually changes the answer is indexing the result as C[j][i] or pairing A[i][k] with B[j][k].
- ch 3 [low] Section 1, linear search steps: The steps are given as unnumbered bullets, yet one bullet says "repeat step 3". A student cannot tell which bullet is step 3 and may restart the loop at the wrong place (for example, re-reading the array or resetting i).
- ch 3 [low] Section 2 and the comparison table: Writing the time as O(log₂ n) puts the logarithm base inside big-O. Big-O ignores constant factors, so changing the base does not change the class; the standard textbook form is O(log n).
- ch 4 [low] Lead: The lead says both sorts 'run in O(n²) time', but Section 1 later correctly says the flagged bubble sort is O(n) in the best case. A student may read the two statements as contradicting each other.
- ch 4 [low] Figure caption: The caption says 'Each row is one pass', but the first row is the starting array, not a pass. Only the Pass 1 and Pass 2 rows are passes.
- ch 4 [low] Beyond: The sentence lumps introsort and Timsort together as combining 'quicksort, merge sort and insertion sort'. Timsort does not use quicksort; introsort does not use merge sort.
- ch 5 [high] Quiz Q5: The letter count for Visakhapatnam is wrong. V-i-s-a-k-h-a-p-a-t-n-a-m is 13 characters, not 14, so scanf writes 14 bytes (13 characters plus the '\0'), not 15, into the 10-cell array.
- ch 5 [low] Section 1, second bullet of the list: "char city[8] = "Chennai"; — exactly fits, one spare cell not wasted" reads as if no extra cell is needed and can mislead a student into thinking an 8-cell array has a free cell left over. The eighth cell is used by the terminator; there is no spare.
- ch 5 [low] Section 3, fgets description: "always ends with '\0'" is too strong. If fgets hits end of input before reading any character it returns NULL and leaves the array unchanged, so the array may hold no terminator. Students should check the return value before printing.
- ch 5 [low] Worked example 1, step 5 and answer: The code declares the one-word array as char word[9] and reads into word, but step 5 and the answer call the same array name, so the reader has to guess that the two names are the same. The input lines that produce the shown output are also not stated.
- ch 6 [low] Lead and Section 1: The lead says each function receives 'the address of the first character' (singular). strcpy, strcat and strcmp each take two pointers, so a student may think they take one argument.
- ch 6 [low] Figure caption: 'with the source b copied after a's null' suggests a's null stays in place. In fact strcat overwrites the null at index 4 with b's first character, and the figure cells correctly show 'M' at index 4. The caption and the cells disagree.
- ch 6 [low] Exam traps, strncpy bullet: 'when n is not larger than the source length' is awkward and leaves the equality case unclear.
- ch 7 [low] Section 2, first sentence: The header name has dropped out: the text reads "Include  for character tests", so a student cannot tell which header the ctype functions come from (the code block includes it, the prose does not).
- ch 7 [low] Section 1 step list and figure spec: The step list and the flow figure test only c == EOF, but the chapter's own loop and the code also stop at the newline; the diagram has no exit for the '\n' case, so the picture contradicts the code.
- ch 7 [low] Quiz Q2 answer: The phrase "a char may hold the same bit pattern as a valid character" is muddy. The real failure differs by signedness: with signed char a genuine 0xFF character is stored as -1 and looks like EOF (loop stops early); with unsigned char EOF becomes 255 and the loop never stops.
