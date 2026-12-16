import os

LINE = "My smart lock chose 9 AM to update its firmware, with me on the wrong side of the door."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
