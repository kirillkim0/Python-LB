longest_line = ""
with open("mailbox.txt", "r", encoding="utf-8", errors="ignore") as f:
    for line in f:
        if len(line) > len(longest_line):
            longest_line = line

with open("output.txt", "w", encoding="utf-8") as out:
    out.write(longest_line)
