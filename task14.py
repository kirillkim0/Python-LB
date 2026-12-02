domains = []
with open("mailbox.txt", "r", encoding="utf-8", errors="ignore") as f:
    for line in f:
        if line.startswith("To: "):
            email = line.split()[1]
            domain = email.split("@")[1]
            if domain not in domains:
                domains.append(domain)

with open("output.txt", "w", encoding="utf-8") as out:
    for d in sorted(domains):
        out.write(d + "\n")
