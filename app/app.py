from flask import Flask
import mysql.connector

app = Flask(__name__)

@app.route('/')
def index():
    db = mysql.connector.connect(
        host='db',
        user='user',
        password='password',
        database='mydb'
    )
    cursor = db.cursor()
    cursor.execute("SELECT 'Connected to MySQL!'")
    result = cursor.fetchone()
    return result[0]

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
