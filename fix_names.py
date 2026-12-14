import sqlite3

db = str(__import__('pathlib').Path(__file__).resolve().parent / 'backend' / 'face_tracker.db')
conn = sqlite3.connect(db)
c = conn.cursor()
c.execute("UPDATE unique_visitors SET name = REPLACE(name, 'EMP-EMP-', 'EMP-') WHERE name LIKE '%EMP-EMP-%'")
conn.commit()
print(f"Cleaned up double EMP tags. Affected rows: {c.rowcount}")

c.execute("SELECT id, name, department, designation FROM unique_visitors LIMIT 5")
for row in c.fetchall():
    print(row)
conn.close()
