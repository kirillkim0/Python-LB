recipients = []
with open("mailbox.txt", "r", encoding="utf-8", errors="ignore") as f:
    for line in f:
        if line.startswith("To: "):
            email = line.split()[1]
            account = email.split("@")[0]
            if account not in recipients:
                recipients.append(account)

with open("output.txt", "w", encoding="utf-8") as out:
    for name in sorted(recipients):
        out.write(name + "\n")
