import sqlite3

conn = sqlite3.connect(r"G:\my\DB\AIRTEL1.db")
cur = conn.cursor()

cur.execute("PRAGMA table_info(MobileData)")

for row in cur.fetchall():
    print(row)

conn.close()