revisions = []
with open("mailbox.txt", "r", encoding="utf-8", errors="ignore") as f:
    for line in f:
        if line.startswith("Details:") and "rev=" in line:
            rev = line.split("rev=")[1].split()[0]
            if rev not in revisions:
                revisions.append(rev)

with open("output.txt", "w", encoding="utf-8") as out:
    for r in sorted(revisions):
        out.write(r + "\n")
