from flask import Flask, request
import sqlite3
import subprocess
import hashlib

app = Flask(__name__)

# Hardcoded credentials (security issue)
DB_PASSWORD = "supersecret123"
SECRET_KEY = "hardcoded-secret-key"

@app.route('/')
def index():
    return "Hello from DevSecOps Lab!"

# SQL Injection vulnerability
@app.route('/user')
def get_user():
    username = request.args.get('username', '')
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    # Vulnerable to SQL injection
    query = f"SELECT * FROM users WHERE username = '{username}'"
    cursor.execute(query)
    results = cursor.fetchall()
    return str(results)

# Command injection vulnerability
@app.route('/ping')
def ping():
    host = request.args.get('host', 'localhost')
    # Vulnerable to command injection
    result = subprocess.run(f"ping -c 1 {host}", shell=True, capture_output=True)
    return result.stdout.decode()

# Weak hashing
@app.route('/hash')
def hash_password():
    password = request.args.get('password', '')
    # MD5 is weak
    hashed = hashlib.md5(password.encode()).hexdigest()
    return hashed

if __name__ == '__main__':
    # Debug mode in production (security issue)
    app.run(host='0.0.0.0', port=5000, debug=True)
