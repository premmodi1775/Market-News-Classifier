import sqlite3

def create_audit_table():
    connection = sqlite3.connect("market_news.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS audit_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            news_id INTEGER,
            action TEXT NOT NULL,
            category TEXT,
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()
    print("Audit table created successfully!")

def log_action(news_id, action, category):
    connection = sqlite3.connect("market_news.db")
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO audit_logs (news_id, action, category)
        VALUES (?, ?, ?)
    """, (news_id, action, category))

    connection.commit()
    connection.close()
    print("Audit log saved successfully!")