"""Quant-Grade | What a pilot has to earn
Independent teaching example. Uses local sample values only.
"""

import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE drafts (invoice TEXT PRIMARY KEY, cents INTEGER)")
for _ in range(2):
    db.execute("INSERT OR IGNORE INTO drafts VALUES (?, ?)", ("sample-1", 7200))
rows = db.execute("SELECT * FROM drafts").fetchall()
assert rows == [("sample-1", 7200)]
print("Two attempts, one draft worth 7200 cents.")
