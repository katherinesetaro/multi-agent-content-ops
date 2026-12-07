"""Print rule files to stdout so a Claude Code hook injects them into context. usage: python print_files.py FILE..."""
import sys

for path in sys.argv[1:]:
    try:
        with open(path, encoding="utf-8") as f:
            sys.stdout.write(f.read().rstrip() + "\n\n")
    except FileNotFoundError:
        sys.stdout.write(f"(missing rule file: {path})\n")
