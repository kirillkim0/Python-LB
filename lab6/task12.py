smtp_ids = []
with open("mailbox.txt", "r", encoding="utf-8", errors="ignore") as f:
    for line in f:
        if "with SMTP ID " in line:
            smtp_id = line.split("with SMTP ID ")[1].split()[0]
            if smtp_id not in smtp_ids:
                smtp_ids.append(smtp_id)

with open("output.txt", "w", encoding="utf-8") as out:
    for sid in sorted(smtp_ids):
        out.write(sid + "\n")
