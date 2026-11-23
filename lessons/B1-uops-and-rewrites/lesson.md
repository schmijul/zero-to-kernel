# B1 · UOps and rewrites

> **You need:** [H0](../H0-what-a-compiler-does/lesson.md) (tokens, IR, constant folding, "a rule must hold for every input"). Python classes and dictionaries.
> **You'll learn:** how to store a program as a graph where every computation exists exactly once, and how to simplify it with rewrite rules.
> **Time:** ~25 min reading · 2–4 h building

## The question

Your compiler reads these two lines:

```
%a = add 2 3
%b = add 2 3
```

Should it keep two "add" objects in memory, or one?

Most people answer "two, there are two lines". By the end of this lesson you'll want one, and you'll know why that single decision makes the rest of the compiler simpler.

## A small example

**The input.** The course's IR is called **UIR**. Each line names a result and says how to compute it:

```
%sum = add 2 3
%test = assert %sum 5
```

Read it out: *"`sum` is 2 plus 3. Then check that `sum` is 5."* The `%` marks a name. Plain numbers like `2` are constants.

**One line, one object.** Your compiler turns each line into an object called a **UOp** (micro-operation). A UOp knows two things: its operation (`add`) and its inputs. The inputs are UOps too. So `2` becomes a UOp "constant 2", and `add 2 3` becomes a UOp "add" whose inputs are "constant 2" and "constant 3".

```
        add
       /   \
  const 2  const 3
```

**Same computation, same object.** Now the two-line example from the question. Both lines describe exactly the same thing: `add` of constant 2 and constant 3. If your compiler keeps a dictionary of every UOp it has created, keyed by *(operation, inputs)*, then the second line looks itself up and finds the first one. Both names point to the **same object**:

```
%a ──┐
     ├──> add
%b ──┘   /   \
   const 2  const 3
```

This technique is called **hash-consing**. The structure stops being a tree, because one node can have several parents. It is a **graph**.

**Simplify with rules.** Now the compiler simplifies the graph with **rewrite rules**. A rule has a pattern and a replacement:

```
pattern:      add(const x, const y)
replacement:  const(x + y)
```

Apply it to `%sum = add 2 3` and `sum` becomes `const 5`. Then `assert %sum 5` compares constant 5 with 5. They match, so the assertion passes.

A longer chain needs more than one rule application:

```
%a = add 1 2        →  const 3
%b = add %a 4       →  add(const 3, const 4)  →  const 7
```

The compiler keeps applying its rules until a full pass changes nothing. That end state is called a **fixpoint**.

## Watch it

Two identical lines arrive one after the other. The second one finds its twin in the dictionary, and both names attach to the same node. Legend: blue tiles are constants, black outlines are operations, the coral circle marks the lookup that found a match.

<!-- media/b1-hash-consing.mp4 (coming) -->

## Try it

Open the H0 lab ([`try-it.html`](../H0-what-a-compiler-does/try-it.html)) and type `(a + b) * (a + b)`. Turn **Reuse repeated work** on. That switch is hash-consing: the second `a + b` finds the first and disappears.

## The general rule

Two ideas carry this whole block:

1. **Every UOp exists once.** Before creating a UOp, look up *(operation, inputs)* in a dictionary. If it exists, return the existing one. Because inputs are already unique objects, two UOps are equal exactly when they are the same object. Comparing them is a fast `is`, not a slow walk through two trees. And repeated work disappears for free.
2. **Simplify with rules until nothing changes.** Each rule is a small pattern → replacement. A rule is only allowed if it is correct for every possible input (remember `x * 0` in H0).

One more consequence: **UOps never change after they are created.** A rewrite builds a *new* UOp and points the name at it. If you changed a UOp in place, every other place sharing it would change too, and the dictionary key would no longer match its contents.

## In your compiler

This is the first piece of your own compiler. It lives in `compiler/src/z2k/`. How you organize the inside is up to you. The tests only rely on two functions:

| Function | Takes | Returns |
| --- | --- | --- |
| `parse(text)` | UIR text, one statement per line | a dict from name (without `%`) to UOp |
| `run(text)` | UIR text | a dict from name to its final value; raises `AssertionError` if an `assert` fails |

Steps, in order:

1. **1.1 Parse** lines like `%sum = add 2 3` into name, operation and inputs. Inputs are numbers or `%names` defined earlier.
2. **1.2 UOp with hash-consing.** A class plus a dictionary, so that `parse("%a = add 2 3\n%b = add 2 3")` gives `a is b`.
3. **1.3 Rewrite engine.** Rules as pattern → replacement, applied until a pass changes nothing. Start with constant folding for `add`.
4. **1.4 Asserts.** After rewriting, `assert %x v` passes if `x` became the constant `v`. Otherwise raise `AssertionError`.

The syntax here follows the examples on the [10-411 page](https://10-411.com/). The full spec, once it's in [`docs/spec/`](../../docs/spec/), wins over this lesson.

**Tests, in this order:**

```bash
pip install -e "compiler[dev]"
# 1. write at least 10 tests of your own first:
#    compiler/tests/block01/test_mine.py
# 2. then make everything pass:
python check.py 1
```

`test_syllabus.py` is provided. `test_adversarial.py` arrives after your own tests exist; it tries to break your compiler.

## Common mistakes

- **You might think** the dictionary key should be the printed text of a UOp, like `"add 2 3"`. **Actually** that is slow and fragile (is `2` the same as `2.0`?). Use the operation together with the input *objects*. Since inputs are unique, their identity is all the key needs.
- **You might think** a rewrite can update a UOp in place. **Actually** shared UOps make that dangerous: change one, and every name sharing it changes. Build a new UOp instead.
- **You might think** more rules are always better. **Actually** a rule whose result matches its own pattern loops forever. Example: `add(x, y) → add(y, x)`. Every rule must make the graph simpler, so the loop is guaranteed to end.
- **You might think** `assert` compares with `==` on any number. **Actually** for decimals, `0.1 + 0.2` is not exactly `0.3` on a computer. Block 1 uses whole numbers. Exact comparison of decimals comes back later.

## Quiz

1. `%a = add 4 5` and `%b = add 4 5`. After `parse`, what is `a is b`, and why?
2. Why is the structure a graph and not a tree once you use hash-consing?
3. `%a = add 1 1`, `%b = add %a %a`, `%c = add %b 10`. What does `c` become after rewriting to a fixpoint? How many passes does it take if you rewrite in line order?
4. Why must UOps never change after creation?
5. Is the rule `add(x, const 0) → x` safe? Is `mul(x, const 0) → const 0` safe? Explain the difference.

<details><summary>Answers</summary>

1. `True`. Both lines describe the same operation on the same inputs, so the second lookup returns the UOp created by the first.
2. One UOp can be the input of several others, or be named twice. A tree allows only one parent per node.
3. `a` = 2, `b` = 4, `c` = 14. In line order, each line's inputs are already simplified when you reach it, so one pass simplifies everything and a second pass confirms that nothing changes.
4. Because other UOps and names may share it. Changing it would silently change them too, and its dictionary key would no longer describe it.
5. `x + 0 → x` is safe for every number, including infinity and NaN. `x * 0 → 0` is not: infinity × 0 and NaN × 0 are NaN. (H0 again.)

</details>

## Task

Build steps 1.1 to 1.4 in `compiler/src/z2k/`.

1. **First** write `compiler/tests/block01/test_mine.py` with at least 10 tests. Ideas: chains, a name used twice, a failing assert, an undefined `%name`, a line with extra spaces.
2. Then implement until `python check.py 1` is green.
3. Write three sentences in `lessons/B1-uops-and-rewrites/NOTES.md` explaining hash-consing and rewriting without looking at this page.
4. Open a pull request. Claude reviews it: correct, and as simple as possible?

You're done when all tests are green, the three sentences are written, and you can answer quiz question 5 out loud.

## Summary

1. Every program becomes a graph of UOps, and with hash-consing each distinct computation exists exactly once, so equal means identical.
2. Rewrite rules (pattern → replacement) simplify the graph until nothing changes; each rule must hold for every input and make the graph smaller.
3. UOps are never changed; rewriting builds new ones.
