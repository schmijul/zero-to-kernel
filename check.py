"""Run the tests of blocks 1..N.

    python check.py 3   # blocks 1 to 3
    python check.py     # blocks marked done in PROGRESS (used by CI)
"""
import subprocess, sys
from pathlib import Path

here = Path(__file__).parent
n = int(sys.argv[1]) if len(sys.argv) > 1 else int((here / "PROGRESS").read_text().strip() or 0)
if n == 0:
    print("No block marked done yet (PROGRESS = 0).")
    sys.exit(0)
root = here / "compiler" / "tests"
dirs = [str(d) for i in range(1, n + 1) if (d := root / f"block{i:02d}").is_dir()]
code = subprocess.call([sys.executable, "-m", "pytest", "-q", *dirs]) if dirs else 5
if code == 5:
    print(f"No tests yet for blocks 1..{n}.")
    code = 0
sys.exit(code)
