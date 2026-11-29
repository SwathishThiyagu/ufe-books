# e-prog-u5: free-model run

- Book: `books/common/e-prog/e-prog-u5.html`
- Status: ok
- Model calls so far: 17 (54,958 tokens in, 131,381 out), 3.6 minutes

## Checker

```
e-prog-u5.html: 6 chapters, 10365 words, 7 figures, 113 KB
OK
```

## For the reviewer

- nothing flagged

## Reviewer notes (after any revision)

- ch 1 [high] Section 2, second paragraph ("The same star has two roles"): It says "In int *p; the star is part of the type". In standard C the star is part of the declarator, not the type specifier: it binds to the name p, not to int. This is exactly the wrong mental model, and it lets a student wrongly believe that int *p, q; makes both p and q pointers. The chapter also contradicts itself, because Q2's answer correctly says the star is "part of the declarator".
- ch 1 [low] Section 2, last paragraph: "Passing &x and using *p inside the function is call by reference" is too strong. C always passes arguments by value; the called function receives a copy of the address, which simulates call by reference. Students who read this literally get the C argument-passing model wrong.
- ch 1 [low] Section 1, last paragraph: "Reading through NULL is an error" suggests a compile-time or run-time error the compiler will report. NULL is not caught at compile time; the result is undefined behaviour.
- ch 1 [low] Figure caption: The caption says "The blue block is the object x", but the figure spec only marks x with style 'accent' and the third block with 'live'; no colour is defined anywhere, so the sentence may point at the wrong block.
- ch 1 [low] Worked example 1, steps 1 to 5: Each step begins with a duplicated label: "step 1: Step 1: ...", "step 2: Step 2: ..." and so on. The doubled prefix reads as an error in the printed notes.
- ch 1 [low] Quiz Q7, answer: "p can be reassigned to another const int address" is unclear. An address is not const here; the object pointed to is read-only through p.
- ch 2 [low] section 2, first bullet list (comparison operators): The list reads "Comparisons , >=, ==, != are meaningful only..." — the less-than operator has been lost, so the sentence starts with a stray comma and a student cannot tell which operator is missing.
- ch 3 [high] Section 3, last bullet: "sizeof a pointer comes from the pointed-to type, not the array length; see 5.5.": This is wrong. The size of a pointer object is fixed by the machine's address size (for example 8 bytes on a 64-bit system) whatever type it points to. The pointed-to type sets sizeof(*p), not sizeof(p). As written it also contradicts the correct exam trap that sizeof of a parameter is just pointer size.
- ch 3 [low] Figure aria text: The aria says p "stops after the NUL", but the caption and the figure marks show p stopping on the NUL cell. A screen-reader user gets the wrong picture of the loop end.
- ch 3 [low] Section 1 and Section 3 cross-references ("as covered in 5.2 Pointer arithmetic", "see 5.5"): Chapter references are written as plain numbers, not as links, so on a phone the reader cannot jump to them. "see 5.5" also does not say what 5.5 covers.
- ch 3 [low] Lead, last sentence: "Some syllabi call this pointers and arrays and pointers and strings" reads badly with two "and"s in a row and is hard to parse.
- ch 4 [low] Lead and Section 1: The wording 'a function name is an address' / 'add without parentheses is that address' is a simplification. Strictly, a function designator converts to a pointer to the function in most expressions, but not under sizeof or unary &. A student may conclude that sizeof(add) gives the size of a pointer or of the code.
- ch 5 [low] Section 2 and Exam trap 3: The chapter states flatly that sizeof is fixed at compile time and the operand is never evaluated. That is true for ordinary fixed-size types, but not for variable length arrays (C99), where the operand is evaluated at run time and sizeof can produce a value that changes from call to call. A student who later meets int a[n] will be confused.
- ch 5 [low] Quiz Q3: The reason given for avoiding %d is only 'width varies, so %d may read the wrong number of bytes'. The core problem is a type mismatch: %d expects an int, but size_t is an unsigned type (unsigned int on 32-bit, unsigned long on 64-bit), and a mismatched conversion is undefined behaviour even when the widths happen to match.
- ch 5 [low] Beyond: 'qsort, bsearch and memcpy all take void * and cast back inside the callback or the copy loop' is inaccurate for memcpy, which copies raw bytes and never casts back to a type.
- ch 6 [low] Section 3, four bugs (last sentence): "setting the pointer to NULL after free helps avoid the second and third" is too strong for the third bug. Setting p = NULL stops a second free, but a later p[0] is then a null-pointer dereference, which is still undefined behaviour. It only turns a silent use-after-free into an obvious crash; it does not make the access safe, and a student can read this as "NULL makes later use safe".
- ch 6 [low] Quiz Q6, answer: "Each pass loses the previous block" is imprecise. Each pass leaks the block it has just allocated, because p = NULL drops the only pointer to that new block; the earlier blocks were already lost in earlier passes. The size figure is right (100 bytes per pass, about 100,000 bytes in total) but the sentence describes the wrong block.
- ch 6 [low] Beyond: "allocators such as arenas and reference counting" groups two different things. An arena is an allocation strategy; reference counting is a way of deciding when to release a block, not an allocator.
