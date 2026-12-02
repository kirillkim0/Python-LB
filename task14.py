with open("mailbox.txt", "r", encoding="utf-8", errors="ignore") as f:
    line_count = sum(1 for _ in f)

with open("output.txt", "w", encoding="utf-8") as out:
    out.write(str(line_count))
