import sqlite3

conn = sqlite3.connect("ballar.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS results (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    baho_turi TEXT,
    kirilgan_ball INTEGER,
    taqsimlangan TEXT
)
""")
conn.commit()

def saqlash(user_id, baho_turi, kirilgan_ball, taqsimlangan):
    cursor.execute(
        "INSERT INTO results (user_id, baho_turi, kirilgan_ball, taqsimlangan) VALUES (?,?,?,?)",
        (user_id, baho_turi, kirilgan_ball, ",".join(map(str, taqsimlangan)))
    )
    conn.commit()
