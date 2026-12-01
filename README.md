# zero-to-kernel

**A self-teaching experiment: learning ML compilers and the hardware underneath from scratch, with an AI tutor.**

I'm building my own machine learning compiler — from adding two numbers to running neural networks on a GPU — following the structure of [CMU 10-411: Compilers for Machine Learning](https://10-411.com/). I can't attend the course, so Claude (Anthropic's AI) acts as my tutor: it writes the lessons, quizzes and tests. I write the compiler.

The experiment has two questions:

1. Can you really learn this material without lectures, from an AI tutor plus your own code?
2. What makes AI-written lessons actually *teach* — instead of sounding confident and generic?

## What's in here

| Folder / file | What it is |
| --- | --- |
| [`COURSE_PLAN.md`](COURSE_PLAN.md) | The blocks, hardware modules and exit criteria |
| [`lessons/`](lessons/) | The lessons: text, animations, interactive pages, quizzes, tasks |
| [`compiler/`](compiler/) | My compiler. Written by me, not by the AI |
| [`STYLE_GUIDE.md`](STYLE_GUIDE.md) | Rules every lesson must follow |
| [`VERIFYING.md`](VERIFYING.md) | How solutions and understanding are checked |
| [`CONTENT_PIPELINE.md`](CONTENT_PIPELINE.md) | How lessons get made and reviewed |
| [`GLOSSARY.md`](GLOSSARY.md) | Every term, explained once |
| [`DIARY.md`](DIARY.md) | Working log: what we tried, what failed, why |

## Rules of the experiment

- **The AI never writes compiler code.** It explains, reviews, debugs with me and writes tests.
- **A block is done when its tests pass and I can explain it in three sentences** — not when a week is over.
- **Every stumble gets logged.** Where I got confused, the lesson gets rewritten.

## Take the course yourself

**Setup** (once, Python 3.10+; on Ubuntu the command is `python3`):

```bash
python3 -m venv .venv
source .venv/bin/activate          # after this, `python` works too
pip install -e "compiler[dev]"
git config core.hooksPath tools/githooks   # blocks commits that contain keys or tokens
```

1. Fork this repo and delete everything in `compiler/src/z2k/` except `__init__.py`. Set `PROGRESS` to `0`.
2. Work through [`lessons/`](lessons/) in the order of the table. Each lesson ends with a task and tests.
3. Write your own tests before you implement. `python check.py N` checks blocks 1 to N.
4. When a block is green, raise `PROGRESS` to that block. CI keeps you from breaking it later.

No reference solutions here on purpose. The tests are the specification.

## Status

See [`lessons/README.md`](lessons/README.md).

## Credits

Course structure and topics follow CMU 10-411 (George Hotz, Spring 2027). This is an independent self-study project, not affiliated with CMU.
