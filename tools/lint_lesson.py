"""Check a lesson against the style guide:  python tools/lint_lesson.py lessons/H3-strides/lesson.md"""
import re, sys

BANNED = ["simply", "just", "obviously", "trivially", "clearly", "of course"]
SECTIONS = ["The question", "A small example", "Watch it", "Try it", "The general rule",
            "In your compiler", "Common mistakes", "Quiz", "Task", "Summary"]

text = open(sys.argv[1], encoding="utf-8").read()
prose = re.sub(r"```.*?```", "", text, flags=re.S)  # ignore code blocks
problems = []
for w in BANNED:
    for m in re.finditer(rf"\b{re.escape(w)}\b", prose, flags=re.I):
        line = prose[: m.start()].count("\n") + 1
        problems.append(f"banned word '{w}' (prose line {line})")
for s in SECTIONS:
    if f"## {s}" not in text:
        problems.append(f"missing section: {s}")
if "**You need:**" not in text:
    problems.append("missing 'You need' line")
print("\n".join(problems) or "OK")
sys.exit(1 if problems else 0)
