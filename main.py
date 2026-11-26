import os

OUT = "/output/entry.txt"

# One line, 200 characters at most, no trailing newline.
LINE = "My Slack status has said 'In a meeting' since 2023. Attending one now would blow my cover."

assert 1 <= len(LINE) <= 200

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w", encoding="utf-8") as f:
    f.write(LINE)
