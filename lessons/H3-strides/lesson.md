# H3 · How a tensor lies in memory

> **You need:** H1 (memory is a row of numbered slots: *addresses*)
> **You'll learn:** how one flat row of memory can be read as a table — and turned around — without copying anything.
> **Time:** ~20 min reading · 30 min task

## The question

You have a table with a billion numbers and want to swap its rows and columns. How long does that take?

If your answer is "a while — every number has to move", you're in good company. Most people think that. By the end of this lesson, the answer will be: **no time at all.**

## A small example

Take six values. We'll call them **A, B, C, D, E, F** — letters, so you never confuse them with the numbers below.

Memory is one long row of slots. Each slot has a number, its **address**. Our six values sit in addresses **0 to 5**:

```
value:    A  B  C  D  E  F
address:  0  1  2  3  4  5
```

Now we want to see this as a table with 2 rows and 3 columns. We'll call the row number **i** and the column number **j**, both starting at 0:

```
        j=0  j=1  j=2
i=0      A    B    C
i=1      D    E    F
```

Here's the trick: we never build this table. We only agree on a rule for *reading* memory as a table.

- To move one step **down** (i + 1), skip **3** slots. D is 3 slots after A.
- To move one step **right** (j + 1), skip **1** slot. B is 1 slot after A.

These two numbers, (3, 1), are called the **strides**. The table size, (2, 3), is the **shape**.

## Watch it

The blue tiles at the bottom are memory. They never move. The black tiles on top are only a way of reading them. The coral circle and arrow show which slot a table cell points to.

<!-- media/h3-strides.mp4 -->

## Try it

*(coming: try-it.html — change the shape and strides and watch which slots light up)*

## The general rule

To find the address of cell (i, j):

```
address = i · stride_i + j · stride_j
```

Read it out: *"go down i rows, skipping stride_i slots each time, then go right j columns, skipping stride_j each time."*

Check with F, at row 1, column 2: `1 · 3 + 2 · 1 = 5`. F is at address 5. ✓

Now **transpose** (swap rows and columns). The new table has shape (3, 2):

```
        j=0  j=1
i=0      A    D
i=1      B    E
i=2      C    F
```

Moving down now means going A → B: skip **1**. Moving right means A → D: skip **3**. So the new strides are **(1, 3)** — the old ones, swapped. Memory didn't change. Not one byte moved.

Check B, at row 1, column 0: `1 · 1 + 0 · 3 = 1`. B is at address 1. ✓

That's the answer to the question: swapping rows and columns of a billion numbers means swapping two strides.

## In your compiler

In block 5, your compiler turns every table access into exactly this kind of expression. After a transpose, the C code it generates will read something like:

```c
out[k] = buf[i*1 + j*3];
```

No copy loop. A different formula, nothing more.

## Common mistakes

- **You might think** transposing moves data. **Actually** it only swaps the strides. The data stays where it is.
- **You might think** "free" means "fast". **Actually** after a transpose, cells that sit next to each other in the table are no longer next to each other in memory. Reading them can be much slower. You'll see why in H4 (caches).

## Quiz

1. Shape (2, 3), strides (3, 1). Which address does cell (1, 1) point to?
2. What are the strides of a (4, 5) table stored row by row?
3. You transpose a (4, 5) table. What are the new shape and strides?
4. How many values move in memory when you transpose?
5. Why could reading a transposed table be slower, even though transposing itself was free?

<details><summary>Answers</summary>

1. `1·3 + 1·1 = 4` → E.
2. (5, 1): one row down skips a whole row of 5 slots.
3. Shape (5, 4), strides (1, 5).
4. None.
5. Neighbours in the new table are 5 slots apart in memory, so the CPU can't read them in one go. (Details in H4.)

</details>

## Task

Predict the strides, then check with NumPy:

```python
import numpy as np
a = np.arange(6, dtype=np.int8).reshape(2, 3)
print(a.strides, a.T.strides)   # in bytes; int8 = 1 byte per value
```

Repeat for shapes (4, 5) and (2, 3, 4). Write your predictions down **before** running the code.

## Summary

1. Memory is one flat row; a tensor is a rule for reading it, given by **shape** and **strides**.
2. Address = sum of index × stride over all axes.
3. Reshape and transpose change the rule, not the data — free to do, but not always free to read.
