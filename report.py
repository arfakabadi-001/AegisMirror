import sqlite3

def generate_report():

    conn = sqlite3.connect("attacks.db")
    cursor = conn.cursor()

    cursor.execute("SELECT ip, COUNT(*) FROM attacks GROUP BY ip")
    data = cursor.fetchall()

    report = []

    for row in data:
        report.append({
            "ip": row[0],
            "attempts": row[1]
        })

    conn.close()

    return report