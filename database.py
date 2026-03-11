import sqlite3


def init_db():

    conn = sqlite3.connect("attacks.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS attacks(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        ip TEXT,
        command TEXT,
        intrusion BOOLEAN,
        time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()


def log_attack(ip, command, intrusion):

    conn = sqlite3.connect("attacks.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO attacks (ip, command, intrusion) VALUES (?, ?, ?)",
        (ip, command, intrusion)
    )

    conn.commit()
    conn.close()