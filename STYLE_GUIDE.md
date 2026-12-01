# Style guide for lessons

Every lesson is checked against these rules before it is merged. **Target reader:** knows Python, has never programmed hardware or written a compiler.

## 1. Assume nothing

- Every lesson starts with **"You need"**: the earlier lessons and terms it builds on, with links. Everything else gets explained.
- **Every symbol is named at first use**: letters, numbers, variables, colors, arrows. *"A to F are the values. 0 to 5 are their addresses."*
- At most **one or two new terms per section**. Everyday description first, then the term in **bold**.
- Every new term goes into [`GLOSSARY.md`](GLOSSARY.md).

## 2. Fixed lesson structure

1. **Question** — one concrete question that makes you curious.
2. **Example** — small, real numbers, something you can work out by hand.
3. **Animation** — with one sentence of context before it.
4. **Try it** — an interactive page where you change things and watch.
5. **General rule** — only now the formula, read out in words and worked through with numbers.
6. **In your compiler** — where exactly this shows up in your code or the generated C/CUDA.
7. **Common mistakes** — wrong intuitions and why they're wrong.
8. **Quiz** — five questions, answers hidden.
9. **Task** — a mini task or a compiler step, with tests.
10. **Summary** — three sentences worth remembering.

## 3. Explaining

- **Why before how.** The problem first, then the solution.
- **Concrete before abstract.** Six boxes before Σ iₖ·sₖ.
- **One idea per section.**
- **Let the reader be the machine.** Where a lesson shows low-level instructions (bytecode, IR, C, assembly), the reader first writes them by hand and runs them in a tiny simulator in `tools/` (e.g. `tools/stack.py`), then compares with what the real tool produces. Predict → write → run → compare.
- **Show the wrong intuition** ("You might think…"), then resolve it.
- **Metaphors expire.** Every metaphor element carries its real name; where the metaphor breaks, say so.

## 4. Tone

- Second person, short sentences, active voice, friendly.
- **Banned words:** *simply, just, obviously, trivially, clearly, of course.* They blame the reader for not getting it instantly.
- Hard things may be called hard: *"This took me a while too."*
- Plain English for non-native readers: no idioms, no nested clauses.

## 5. Visual language

The same color and shape mean the same thing across the whole course.

| Element | Looks like | Means |
| --- | --- | --- |
| Values | letters (A, B, …) in blue | the data itself |
| Addresses | grey numbers under the memory strip | a place in memory |
| Indices | i (row), j (column) | a position in the grid |
| Memory strip | blue tiles at the bottom | real memory — never moves |
| Grid | black tiles on top | only a *view* of memory |
| Highlight | coral circle and arrow | what matters right now |

No animation without lesson context and a legend.

## 6. Correctness

- Every number comes from a datasheet, whitepaper or our own measurement — with the source.
- Every code snippet runs and is tested.
- Simplifications are marked: *"Simplified: real GPUs also…"*

## 7. Quality loop

- **Julian is the test reader.** Every stumble is marked, rewritten and logged in the local diary; lessons are fixed right away.
- **Read-aloud test:** does it sound like one person explaining something to another?
- **No-Google test:** can you follow without looking anything up?

## 8. Which visual tool for what

- **Hardware modules** (H2, H4, H5, H6, H7): an interactive 3D teardown page built with the *teardown* skill, plus a short recorded video of its tour. Start from a real reference (whitepaper block diagram), and let one small simulation model drive the 3D view and every counter.
- **Compiler concepts** (H0, B1, H3, …): a small 2D lab in plain HTML/JS, plus an optional short clip.
- Every visual keeps the visual language of §5 and gets a legend.
