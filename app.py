from flask import Flask, render_template, request
import sqlite3
from datetime import datetime

app = Flask(__name__)

# Function to save credentials to database
def log_credentials(email, password, ip):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO logs (email, password, ip, timestamp)
        VALUES (?, ?, ?, ?)
    ''', (email, password, ip, datetime.now()))
    conn.commit()
    conn.close()

@app.route('/')
def home():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    email = request.form.get('email')
    password = request.form.get('password')
    ip = request.remote_addr
    log_credentials(email, password, ip)
    return render_template('success.html')

if __name__ == '__main__':
    app.run(debug=True)
