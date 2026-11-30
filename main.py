# One Word for Monday (u-jackxyz72-one-word-for-monday-b652034d)
# Writes the one-word entry to /output/entry.txt (MAKEFUN_OUTPUT_DIR when set).
# Gate: 1 to 20 UTF-8 characters, not only whitespace.
import os

TEXT = "Kickoff"

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
