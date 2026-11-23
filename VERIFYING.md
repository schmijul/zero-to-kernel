# How solutions are checked

There are **no reference solutions** in this repo. The tests are the specification. Peeking at a finished compiler would defeat the point.

## 1. Compiler code: three layers of tests

| Layer | Folder | Who writes it | When |
| --- | --- | --- | --- |
| Syllabus examples | `compiler/tests/blockNN/test_syllabus.py` | Claude, from the 10-411 examples | at block start |
| My own tests (≥ 10 per block) | `compiler/tests/blockNN/test_mine.py` | me | **before** implementing |
| Adversarial tests | `compiler/tests/blockNN/test_adversarial.py` | Claude | **after** my tests exist — designed to break my compiler |

Plus **differential testing**: from B3 on, results are compared against NumPy as an oracle, also on random inputs.

## 2. Regression: nothing may break

`python check.py 5` runs the tests of blocks 1 to 5. A block only counts as done if **all earlier blocks still pass**.

When a block is done, raise the number in `PROGRESS`. CI runs every block up to that number on each push (`.github/workflows/tests.yml`), so it stays green while you work on the next block, and turns red if you break an old one.

## 3. Performance (B7 onward)

Benchmarks report a speed-up against a fixed baseline (the naive B3 kernel), never absolute numbers alone — shared and rented machines vary.

## 4. Understanding

- **Quiz:** at least 4/5 before building. Answers are in collapsed `<details>` blocks.
- **Three-sentence explanation:** written without notes, put in the lesson's `NOTES.md`, reviewed by Claude for gaps.

## 5. Code review

One branch and pull request per block. Claude reviews the diff for correctness and simplicity: *what can be removed?*
