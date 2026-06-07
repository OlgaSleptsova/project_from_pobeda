import sqlite3
# Подключение к базе данных (если файла нет, он создастся автоматически)
with sqlite3.connect('database.db') as db:
 cursor = db.cursor()

 cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        e_mail TEXT
    )
''')
 users_data = [
  ('john_doe', 'john@example.com'),
  ('jane_smith', 'jane@example.com')
 ]
 cursor.executemany("""INSERT INTO users(name,e_mail) VALUES(?,?)""",users_data)
 db.commit()


