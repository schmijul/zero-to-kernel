"""Scan files for things that look like secrets before they reach GitHub.

    python3 tools/check_secrets.py            # staged files (used by the pre-commit hook)
    python3 tools/check_secrets.py --all      # every tracked file (used by CI)

Exits 1 and prints file:line if something looks like a key, token or private key.
False alarm? Add `# secret-scan: ignore` to that line.
"""
import re, subprocess, sys

PATTERNS = {
    "private key": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    "AWS access key": r"\bAKIA[0-9A-Z]{16}\b",
    "GitHub token": r"\bgh[pousr]_[A-Za-z0-9]{36,}\b|\bgithub_pat_[A-Za-z0-9_]{40,}\b",
    "Anthropic key": r"\bsk-ant-[A-Za-z0-9_-]{20,}",
    "OpenAI-style key": r"\bsk-(proj-)?[A-Za-z0-9]{32,}\b",
    "Hugging Face token": r"\bhf_[A-Za-z0-9]{30,}\b",
    "Slack token": r"\bxox[abprs]-[A-Za-z0-9-]{10,}",
    "Google API key": r"\bAIza[0-9A-Za-z_-]{35}\b",
    "password/secret assignment": r"(?i)\b(password|passwd|secret|api[_-]?key|access[_-]?token)\b\s*[:=]\s*['\"][^'\"\s]{8,}['\"]",
}
BLOCKED_NAMES = re.compile(r"(^|/)(\.env(\.(?!example$)[^/]*)?|id_(rsa|ed25519)[^/]*|.*\.(pem|key|p12|pfx)|\.netrc|\.pypirc)$")

def files(all_files):
    cmd = ["git", "ls-files"] if all_files else ["git", "diff", "--cached", "--name-only", "--diff-filter=ACM"]
    return [f for f in subprocess.check_output(cmd, text=True).splitlines() if f]

def content(path, all_files):
    # Staged mode reads the staged version, so what is checked is what gets committed.
    cmd = ["git", "show", f":{path}"] if not all_files else ["cat", path]
    try:
        return subprocess.check_output(cmd, stderr=subprocess.DEVNULL).decode("utf-8", "replace")
    except subprocess.CalledProcessError:
        return ""

all_files = "--all" in sys.argv
problems = []
for path in files(all_files):
    if path == "tools/check_secrets.py":
        continue  # this file contains the patterns themselves
    if BLOCKED_NAMES.search(path):
        problems.append(f"{path}: file type that usually holds secrets")
        continue
    for n, line in enumerate(content(path, all_files).splitlines(), 1):
        if "secret-scan: ignore" in line:
            continue
        for name, pat in PATTERNS.items():
            if re.search(pat, line):
                problems.append(f"{path}:{n}: looks like a {name}")

if problems:
    print("Possible secrets found, nothing committed:\n  " + "\n  ".join(problems))
    sys.exit(1)
print("Secret scan: OK")
