# H0 · What a compiler does

> **You need:** basic Python (variables, functions, `print`). Nothing about hardware.
> **You'll learn:** the four steps every compiler takes, and why machine learning needs compilers of its own.
> **Time:** ~25 min reading · 30 min task

## The question

You type `y = (2 + 3) * x` and press Enter. Your CPU has never seen a bracket, a plus sign or the letter `y`. It only understands very small numbered instructions like "multiply these two slots".

So who turns your line into those instructions? And does it copy your line faithfully, or does it change things along the way?

## A small example

Let's follow `(2 + 3) * x` all the way down. A compiler does this in four steps.

**Step 1 · Cut the text into pieces.** The compiler reads characters and groups them into **tokens**: the smallest pieces that mean something.

```
(   2   +   3   )   *   x
```

Seven tokens. The spaces are gone; they never meant anything.

**Step 2 · Build a tree.** Brackets and "multiply before add" decide what belongs together. The result is a **tree** where every operation points to the things it works on:

```
        *
       / \
      +   x
     / \
    2   3
```

Read it from the bottom: first `2 + 3`, then that result times `x`.

**Step 3 · Write it as a list of tiny steps.** Trees are awkward to work with, so the compiler flattens it into a list where every line does exactly one thing. This list is called the **intermediate representation**, or **IR**. Names starting with `%` are labels for in-between results, nothing more:

```
%0 = const 2
%1 = const 3
%2 = add %0 %1
%3 = load x
%4 = mul %2 %3
```

Five steps. Each one is small enough that a machine instruction can do it.

**Step 4 · Improve, then translate.** Look at `%2 = add %0 %1`. Both inputs are fixed numbers, so the answer is always 5. Why add at runtime when you can add once, now? The compiler replaces it:

```
%3 = load x
%4 = mul 5 %3
```

Two steps instead of five. This trick is called **constant folding**. Finally, each step becomes a real machine instruction, something like:

```
mov  eax, [x]     ; load x into a register
imul eax, 5       ; multiply it by 5
```

Your line of Python became two instructions, and one of them disappeared because the compiler did the work in advance.

## Watch it

The animation follows the same expression through the four steps. Legend: blue tiles are values, black outlines are operations, a coral circle marks the step that is about to change.

<!-- media/h0-pipeline.mp4 (export pending) -->

## Try it

Open [`try-it.html`](try-it.html) in your browser (double-click works, no install needed). Type any expression and watch all four steps update as you type.

Things to try, in this order:

1. Type `(2 + 3) * x`. Turn **Fold constants** off and on. Count the steps.
2. Type `(a + b) * (a + b)`. Turn **Reuse repeated work** on. What happens to the second `a + b`?
3. Type `2 + x + 3`. Folding is on, so why do the 2 and the 3 not become a 5? Think about it before reading on. The answer is in *Common mistakes*.
4. Type `x * (4 - 4) + y`. The compiler turns `4 - 4` into 0, but it keeps `x * 0`. Why could removing it be wrong? Hint: what is infinity times 0 on a computer?

## The general rule

Every compiler, from the one inside Python to the one you'll build, has the same shape:

```
text  →  tokens  →  tree  →  IR  →  improved IR  →  machine code
        (front end: understand)   (middle: improve)   (back end: translate)
```

- The **front end** understands what you wrote.
- The **middle** improves it. This is where the interesting work happens, because the IR is so simple that improvements can be written as small rules: *"if you see `add` of two constants, replace it with one constant"*. A compiler applies rules like this again and again until none of them changes anything anymore.
- The **back end** translates the IR into instructions for one specific machine.

Because only the back end knows about the machine, the same front end and middle can serve many machines: a laptop CPU, a phone, a GPU.

**Why machine learning needs its own compilers.** A neural network is one huge expression, like `(2 + 3) * x`, except the values are tables with millions of numbers, called **tensors**. The four steps stay the same. What changes is where time goes: for tensors, the expensive part is rarely the math. It is *moving numbers* between memory and the chip. So an ML compiler's most important rules are about moving less data. You'll meet them from block 4 on.

## In your compiler

In this course, the IR is called **UIR**, and each line in it is a **UOp** (a "micro-operation"). It looks like the list in step 3:

```
%sum = add 2 3
%test = assert %sum 5
```

In block 1 you build the middle part for this: read the lines, store them, and apply rewrite rules until `%sum` is known to be 5. Python already does the same thing internally, as you'll see in the task.

## Common mistakes

- **You might think** a compiler translates line by line, like a dictionary. **Actually** it first builds a structure (tree, then IR) and only translates once it understands the whole thing. That's what makes improvements possible.
- **You might think** optimizing means making code clever. **Actually** most of it is removing work: things that are already known (`2 + 3`) and things that are computed twice (`a + b`).
- **You might think** `2 + x + 3` should fold to `x + 5`. **Actually** Python reads it as `(2 + x) + 3`. Neither bracket contains two constants. Regrouping it into `x + (2 + 3)` is only correct if `x` is a number. If `x` were a string or some custom object, the result could differ. A compiler may only apply a rule when it is correct for *every* possible input.
- **You might think** `x * 0` is always 0. **Actually** on a computer, if `x` is infinity or "not a number" (NaN), `x * 0` is NaN. Same lesson: a rule must hold for every input.
- **You might think** the `dis` output is assembly. **Actually** it is bytecode: it looks similar, but your CPU never runs it directly. A program written in C, the Python interpreter, reads it one instruction at a time and carries it out.
- **You might think** the `5` in `BINARY_OP 5 (*)` is the constant 5. **Actually** it is the number of the operation: 5 means multiply, 0 means add. The text in brackets translates it. In `(2 + 3) * x` both numbers happen to be 5; try `(2 + 4) * x` and they separate.
- **You might think** Python isn't compiled. **Actually** Python compiles your code into **bytecode**, a simple IR for its own virtual machine. It stops there and does not go all the way to machine code.

## Quiz

1. What are the four steps of a compiler, in order?
2. `%0 = const 4`, `%1 = const 6`, `%2 = mul %0 %1`. What does constant folding turn `%2` into?
3. In `(a + b) * (a + b)`, how many additions does the IR need if the compiler reuses repeated work?
4. Why is the IR a list of tiny steps instead of the tree?
5. In machine learning, what is usually the most expensive part: the math or the moving of data?

<details><summary>Answers</summary>

1. Cut into tokens, build a tree, flatten into IR, improve and translate to machine code.
2. `%2 = const 24`. Both inputs are known, so the multiplication happens now, once.
3. One. The second `a + b` is the same computation with the same inputs, so its result can be reused.
4. A list of one-operation steps is easy to scan and easy to rewrite with small rules. A tree would need special handling for every shape.
5. Moving data. Chips can calculate far faster than memory can deliver the numbers. More on this in H4 and H7.

</details>

## Task

Python lets you look at its own steps 2 and 4. Before running each part, **write down your prediction**.

```python
import ast, dis

# Step 2: the tree
print(ast.dump(ast.parse("y = (2 + 3) * x").body[0].value, indent=2))

# Step 4: the bytecode Python actually runs
dis.dis("y = (2 + 3) * x")
dis.dis("y = 2 + x + 3")
```

Questions to answer for yourself:

1. Find the `BinOp` with `Add` inside the tree. Where does it sit relative to the `Mult`?
2. In the first `dis` output, do you find a `+` anywhere? Which constant appears instead?
3. In the second `dis` output, why are the 2 and the 3 still separate?

**Part 2 · Be the compiler.** Python's virtual machine keeps in-between values on a **stack**: a pile where every new value goes on top, and the value on top comes off first (Last In, First Out). `LOAD_CONST` and `LOAD_NAME` put a value on top. `BINARY_OP` takes the top two values off, computes, and puts the result back. `STORE_NAME` takes the top value off and saves it under a name.

Write the instructions yourself, one per line, in the small stack simulator that comes with this course:

```bash
python3 tools/stack.py x=10
```

4. Write instructions for `y = 2 + 3 * x` until the simulator reports `y = 32`. Work it out on paper first.
5. Now run `dis.dis("y = 2 + 3 * x")`. Python's order is different from yours. Replay Python's version in the simulator. Why does it also give 32? Watch where the 2 sits while the multiplication happens.

You're done when you can explain all five answers in your own words.

## Summary

1. A compiler understands your code (tokens, tree), rewrites it as a list of tiny steps (IR), improves that list and translates it into machine instructions.
2. Most improvements are small rules applied until nothing changes; a rule may only be used if it is correct for every input.
3. ML compilers do the same with tensors, and their biggest wins come from moving less data.
