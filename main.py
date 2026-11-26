import os

OUT = "/output/entry.txt"

# One line, 200 characters at most, no trailing newline.
LINE = "My Slack status has said 'In a meeting' since 2023. Attending one now would blow my cover."

# The gate wants 1-200 characters of UTF-8 text that is not only white space.
assert "\n" not in LINE and LINE.strip() == LINE, "one clean line, no padding"
assert 1 <= len(LINE) <= 200, "excuse must be 1-200 characters"

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w", encoding="utf-8") as f:
    f.write(LINE)
