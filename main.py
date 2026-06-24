from flask import Flask,jsonify,request

app = Flask(__name__)

@app.route('/')
def hello():
    return '你好！'
@app.route('/books')
def show_books():
    return 'books'
app.run()