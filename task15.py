with open("mailbox.txt", "r", encoding="utf-8", errors="ignore") as f, \
     open("output.txt", "w", encoding="utf-8") as out:
    for line in f:
        if "java" in line:
            out.write(line)
          
