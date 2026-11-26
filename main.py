import os

OUT = "/output/entry.txt"

# One line, 200 characters at most, no trailing newline.
LINE = "Per my last email, this meeting could have been an email. Per this email, so could my attendance."

assert 1 <= len(LINE) <= 200

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w", encoding="utf-8") as f:
    f.write(LINE)
