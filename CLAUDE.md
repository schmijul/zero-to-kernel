# CLAUDE.md — working rules for this repo

This repo is **zero-to-kernel**: a self-teaching experiment. Julian learns to build an ML compiler (following CMU 10-411) with Claude as tutor. It should also work as a course for other people.

## Roles — the most important rule

- **Never write or complete code in `compiler/src/`.** That is Julian's compiler. You may explain, review diffs, debug *with* him (point at the problem, ask questions), and write tests.
- You write: lessons, labs (`try-it.html`), quizzes, tests in `compiler/tests/`, tooling in `tools/`, docs.

## Language

- Talk to Julian in **German**.
- Everything in the repo (lessons, docs, code comments, commit messages) is in **English**. Exception: `DIARY.md` is German and stays local (gitignored, never committed).

## Before you write any lesson

Read `STYLE_GUIDE.md` and `CONTENT_PIPELINE.md`. They are binding. In short:
- Fixed lesson structure (template in `lessons/_template/lesson.md`).
- Name every symbol at first use. Concrete before abstract. No "simply / just / obviously / clearly / trivially / of course".
- Real numbers only, with source. Mark simplifications.
- Lessons are made **just in time**: only the next one, never a batch.

## Visuals: which tool for what

| What | Tool | Where it goes |
| --- | --- | --- |
| Hardware modules (H2 CPU, H4 cache, H5 parallelism, H6 GPU, H7 roofline) | **teardown** skill: interactive 3D page + recorded video | `lessons/<id>/try-it.html`, `lessons/<id>/media/` |
| Compiler concepts (H0, B1, H3 strides, …) | Small 2D lab (plain HTML/JS) + short clip | `lessons/<id>/try-it.html`, `lessons/<id>/media/` |

Teardown rules for this course:
- **Reference first:** real block diagrams and numbers (e.g. NVIDIA Ampere GA102 whitepaper). Cite them in the lesson.
- **One model drives everything:** write a small, readable simulation (one input, e.g. clock cycle). The 3D view, panels and counters all read from it. The model itself is teaching material, so keep it simple and commented.
- **The part doing the work opens up**, highlighted in the accent color.
- Keep the course's visual language (see `STYLE_GUIDE.md` §5): values blue `#2459C9`, highlight coral `#E8664A`, paper `#F7F5F0`, ink `#1A1D24`.
- Pages must open offline by double-click and stay under ~1 MB.

## Checks — run them, don't assume

```bash
python check.py N                               # tests for blocks 1..N
python tools/lint_lesson.py lessons/<id>/lesson.md
```

- New tests: verify them against a throwaway reference implementation **outside the repo** (e.g. in /tmp), and check that a broken variant fails. Never commit that reference.
- New labs: open them in a headless browser, check for console errors, look at a desktop and a mobile screenshot.
- `PROGRESS` holds the last finished block. CI runs blocks 1..PROGRESS. Only Julian raises it.

## Housekeeping

- After each work session, add a German entry at the top of the local `DIARY.md` (not in git): decided / tried / what failed and why / what worked / open.
- Update `lessons/README.md` status and `GLOSSARY.md` when you add a lesson or term.
- Commit only when Julian asks. Small commits, English messages.
