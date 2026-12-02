"""Drama Queen Houseplant — make.fun bounty entry.

Writes one dramatic, funny line in the voice of a houseplant nobody
has watered, to /output/entry.txt. Deterministic: the same line,
byte for byte, on every run. Standard library only.
"""

import os

LINE = "I have fainted theatrically six times today alone, and you still walk past me like I'm furniture."

# Gate checks (task: 1-140 chars UTF-8, non-blank, <= 20 words).
# This line is 97 chars and 17 words, comfortably inside the gate.
assert LINE.strip(), "entry line must not be blank"
assert 1 <= len(LINE.encode("utf-8")) <= 140, "entry must be 1-140 chars"
assert len(LINE.split()) <= 20, "entry must be at most 20 words"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
