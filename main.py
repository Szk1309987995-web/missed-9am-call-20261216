import os

LINE = "My smart lock chose 9 AM to update its firmware, with me on the wrong side of the door."

# The gate requires 1-120 characters of non-blank UTF-8 text; fail loudly
# locally rather than shipping an entry the judge never sees.
text = LINE.strip()
assert text and len(text) <= 120, f"entry must be 1-120 chars, got {len(text)}"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(text + "\n")
