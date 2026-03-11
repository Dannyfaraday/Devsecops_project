import os
from flask import Flask, request
import sqlite3
import subprocess
import bcrypt

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("APP_SECRET_KEY")

@app.route('/', methods=['GET'])
def index():
    return "Hello from DevSecOps Project by Daniel Eniojukan and Mgbemena Mmesomachukwu Chukwuemeka!"

@app.route('/user', methods=['GET'])
def get_user():
    username = request.args.get('username','')
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    query = "SELECT * FROM users WHERE username = ?"
    cursor.execute(query,(username,))
    results = cursor.fetchall()

    return str(results)

@app.route('/hash', methods=['GET'])
def hash_password():
    password = request.args.get('password','').encode()
    hashed = bcrypt.hashpw(password,bcrypt.gensalt())
    return hashed.decode()

if __name__ == '__main__':
    app.run(host='0.0.0.0',port=5000)
