"""Run all three projects' tests without an API key or internet."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
PROJECTS = ["01-issue-triage", "02-document-qa", "03-prompt-eval"]

def main():
    failures = []
    for name in PROJECTS:
        print(f"\n=== {name} ===", flush=True)
        result = subprocess.run(
            [sys.executable, "-m", "unittest", "discover", "-v"],
            cwd=ROOT / name,
            check=False,
        )
        if result.returncode != 0:
            failures.append(name)
    if failures:
        print("\nTests failed:", ", ".join(failures))
        return 1
    print("\nAll project unit tests passed.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
