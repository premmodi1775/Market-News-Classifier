import sqlite3

connection = sqlite3.connect("market_news.db")
cursor = connection.cursor()

print("\n--- SAVED NEWS ---")

cursor.execute("SELECT * FROM news")
for row in cursor.fetchall():
    print(row)

print("\n--- AUDIT LOGS ---")

cursor.execute("SELECT * FROM audit_logs")
for row in cursor.fetchall():
    print(row)

connection.close()