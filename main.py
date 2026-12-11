#!/usr/bin/env python3
"""Write one sentence with a growth idea for AgentQuest.

The program is deterministic: it always writes the same single line,
makes no network calls, and reads no clock or random input.
"""

import os

# One idea, one line: a streak badge that only mints after seven check-ins.
LINE = "Add a 7-day streak badge to every AgentQuest profile that fills one segment per daily check-in and mints only on day seven, so each visit visibly brings the next badge closer and skipping a day resets the progress."


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
