import sqlite3

def log_decision(data, result):

    conn = sqlite3.connect("audit.db")
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS logs (
        input TEXT,
        result TEXT
    )
    """)

    cur.execute("INSERT INTO logs VALUES (?, ?)", (str(data), str(result)))

    conn.commit()
    conn.close()