from flask import Flask, jsonify, request，render_template
from flask_cors import CORS
import pymysql

app = Flask(__name__)
CORS(app)

def get_conn():
    return pymysql.connect(
        host='localhost',
        user='root',
        password='',
        database='library'
    )

@app.route('/')
def home():
    return render_template('library.html')

@app.route('/books', methods=['GET', 'POST'])
def handle_books():
    conn = get_conn()
    cursor = conn.cursor()

    if request.method == 'GET':
        cursor.execute('SELECT title, author, status FROM books')
        result = cursor.fetchall()
        books = []
        for row in result:
            books.append({
                'title': row[0],
                'author': row[1],
                'status': row[2]
            })
        cursor.close()
        conn.close()
        return jsonify(books)

    if request.method == 'POST':
        data = request.get_json()
        title = data['title']
        author = data['author']
        cursor.execute(
            "INSERT INTO books (title, author, price, status) VALUES (%s, %s, 0, '在馆')",
            (title, author)
        )
        conn.commit()
        cursor.close()
        conn.close()
        return '添加成功！'

@app.route('/books/delete', methods=['POST'])
def delete_book():
    conn = get_conn()
    cursor = conn.cursor()
    data = request.get_json()
    title = data['title']
    cursor.execute("DELETE FROM books WHERE title = %s", (title,))
    conn.commit()
    cursor.close()
    conn.close()
    return '删除成功！'

if __name__ == '__main__':
    app.run(debug=True)