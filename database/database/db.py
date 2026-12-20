import sqlite3

def get_connection():

    connection = sqlite3.connect("market_news.db")

    return connection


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


def insert_news(news_text, category):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO news (news_text, category) VALUES (?, ?)",
        (news_text, category)
    )

    connection.commit()

    connection.close()

    print("News saved successfully!")


if __name__ == "__main__":
    create_table()
    print("Database and table created successfully!")
