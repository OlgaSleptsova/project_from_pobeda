
from flask import Flask, jsonify, request
import sqlite3
from flask_cors import CORS

app = Flask('app')
CORS(app)

@app.route('/users', methods=['GET'])
def get_db_data():
    # Подключаемся к базе данных
    conn = sqlite3.connect('database.db')

    # Настройка для получения данных в виде словарей, а не кортежей
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()


    # Выполняем SQL-запрос
    cursor.execute('SELECT * FROM users')
    rows = cursor.fetchall()


    # Превращаем строки базы данных в список словарей
    data = [dict(row) for row in rows]

    conn.close()
    return jsonify(data)

@app.route('/users/<int:user_id>', methods=['GET'])
def get_json_id(user_id):
    # Подключаемся к базе данных (замените 'database.db' на ваш файл)
    conn = sqlite3.connect('database.db')

    # Настройка для получения данных в виде словарей, а не кортежей
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    # Выполняем SQL-запрос
    cursor.execute('SELECT * FROM users WHERE id = ?',(user_id,))
    user = cursor.fetchone()

    if user:
        data = dict(user)
        cursor.close()
        conn.close()
        return jsonify(data)
    else:
        return jsonify({'error':'User not found'}),404
@app.route('/add', methods=['POST'])
def creat_user():
    data = request.get_json()
    name = data['name']
    email =data['e_mail']
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute("""INSERT INTO users(name,e_mail) VALUES(?,?)""",(name,email))
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({'message': 'User created successfully'})


if __name__ == '__main__':
    app.run()
