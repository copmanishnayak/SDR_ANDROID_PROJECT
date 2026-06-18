import sqlite3

db = r"G:\my\DB\AIRTEL1.db"

conn = sqlite3.connect(db)

cur = conn.cursor()

cur.execute("""
SELECT name
FROM sqlite_master
WHERE type='table'
""")

print(cur.fetchall())

conn.close()