import os

# Entry for make.fun: Your Job in 2027: The Sharpest Line.
# Writes exactly one line — the entry — to /output/entry.txt.
LINE = "By 2027 my job is explaining to an AI why its code is wrong, while it explains to my boss why I'm slow."
# 103 characters — inside the 1–140 character gate.

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
