"""Make the AI Judge Laugh — make.fun entry.

Builds a single-line joke about office life from three parts (setup,
turn, punchline) joined with single spaces, validates it against the
contest gate (one non-empty line, 1-200 characters), and writes it to
/output/entry.txt.

Structure: SETUP states a real office artefact (the shared-fridge note),
TURN reframes it as something it was never meant to be, PUNCHLINE lands
the twist that the fridge note out-honests the company's actual reviews.
The entry is fully deterministic: fixed literal text only, no randomness,
no time, no network access, and no file reads.
"""

import os
import sys

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"

SETUP = "The office fridge has a note saying 'your food is your responsibility'"
TURN = "— the only honest performance review"
PUNCHLINE = "this company has ever given."


def build_entry():
    """Join the three joke parts into one single-line entry."""
    return " ".join([SETUP, TURN, PUNCHLINE])


def validate_entry(entry):
    """Check the entry against the contest gate; return a list of violations.

    Rules: exactly one non-empty line, 1-200 characters, no stray
    whitespace at either end. An empty list means the entry is valid.
    """
    violations = []
    if not entry:
        violations.append("entry is empty")
    if "\n" in entry or "\r" in entry:
        violations.append("entry must be a single line")
    if not 1 <= len(entry) <= MAX_CHARS:
        violations.append(f"entry must be 1-{MAX_CHARS} characters, got {len(entry)}")
    if entry != entry.strip():
        violations.append("entry has leading or trailing whitespace")
    return violations


def main():
    """Validate the entry and write it to /output/entry.txt."""
    entry = build_entry()
    violations = validate_entry(entry)
    if violations:
        for v in violations:
            print(f"error: {v}", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    # Output file: /output/entry.txt holds exactly one line, the entry itself.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    # Post-write self-check: re-read the file and confirm it round-trips
    # to exactly the validated entry (ignoring the trailing newline).
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != entry + "\n" or validate_entry(written.rstrip("\n")):
        print("error: written entry failed self-check", file=sys.stderr)
        return 1
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
