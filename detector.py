import sqlite3

THRESHOLD = 3  # itne failed login ke baad suspicious

conn = sqlite3.connect("logins.db")
cur = conn.cursor()
cur.execute("CREATE TABLE IF NOT EXISTS logins (time TEXT, ip TEXT, username TEXT, status TEXT)")
cur.execute("DELETE FROM logins")

with open("login_log.txt") as f:
    for line in f:
        parts = line.strip().split(",")
        if len(parts) == 4:
            cur.execute("INSERT INTO logins VALUES (?,?,?,?)", parts)
conn.commit()

cur.execute("""SELECT ip, COUNT(*) FROM logins
               WHERE status='FAILED'
               GROUP BY ip HAVING COUNT(*) >= ?
               ORDER BY COUNT(*) DESC""", (THRESHOLD,))

print("=== Suspicious IP Report ===")
for ip, count in cur.fetchall():
    print(f"{ip} -> {count} failed logins")
    print("   Recommended action: block IP / enable account lockout / alert admin")