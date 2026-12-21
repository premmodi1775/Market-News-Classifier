import sqlite3


def get_connection():
    return sqlite3.connect("market_news.db")


def create_table():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS news (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            news_text TEXT NOT NULL,
            category TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()

    print("Database table created successfully!")


def insert_news(news_text, category):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO news (news_text, category) VALUES (?, ?)",
        (news_text, category)
    )

    news_id = cursor.lastrowid

    connection.commit()
    connection.close()

    print("News saved successfully!")

    return news_id