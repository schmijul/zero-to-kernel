# How lessons are made

## Principle: just in time, not all at once

Lessons are written **right before I need them**, not upfront. Generating 20 lessons in one go is exactly how you get generic, confident-sounding text that skips what a beginner trips over. Each lesson learns from the stumbles of the one before.

## Steps per lesson

| # | Step | Who | Output |
| --- | --- | --- | --- |
| 1 | **Outline:** question, example, misconceptions, "You need" | Claude drafts, Julian approves | 10 lines in chat |
| 2 | **Lesson text** following the template and style guide | Claude | `lesson.md` |
| 3 | **Quiz + task + syllabus tests** | Claude | in `lesson.md`, `compiler/tests/` |
| 4 | **Visuals:** short animation (10–20 s) and an interactive page | Claude | `media/`, `try-it.html` |
| 5 | **Self-check** against the style guide checklist, `python tools/lint_lesson.py` | Claude | fixes |
| 6 | **Test read:** Julian works through it, marks every stumble | Julian | comments |
| 7 | **Revise** and log stumbles in the local diary | Claude | lesson status → *reviewed* |
| 8 | **Build** the compiler step, adversarial tests, review | Julian + Claude | merged PR |

## Status values

`planned` → `outlined` → `drafted` → `reviewed` → `done`

## One lesson, one chat session

Each lesson gets its own chat session. The local `DIARY.md` (not in git) and this repo carry the context between sessions — Claude reads them at the start.
