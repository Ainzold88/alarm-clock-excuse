"""Entry for the make.fun bounty "The Funniest One-Line Excuse Your Alarm
Clock Gave for Not Waking You".

Writes the one-line excuse to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, defaulting to /output).
"""

import os

ENTRY = (
    "I rang at 7, you snoozed me nine times, so I assumed we were in a "
    "long-distance relationship and stopped calling."
)

# The runner may override the output directory via MAKEFUN_OUTPUT_DIR.
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
