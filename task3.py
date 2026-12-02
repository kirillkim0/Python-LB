count = 0
with open("mailbox.txt", "r", encoding="utf-8", errors="ignore") as f:
    for line in f:
        if line.startswith("From "):
            count += 1

with open("output.txt", "w", encoding="utf-8") as out:
    out.write(str(count))
  
