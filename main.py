import flask
import sqlite3

from flask_limiter import Limiter
from flask_limiter.util import get_remote_address


app = flask.Flask(
    __name__,
    static_folder="static",
    static_url_path="/"
)

limiter = Limiter(
    get_remote_address,
    app=app,
    default_limits=["200 per day"],
    storage_uri="memory://",
)

conn = sqlite3.connect('gifts.db') 
cursor = conn.cursor()  
cursor.execute('''
    CREATE TABLE IF NOT EXISTS gifts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        gift TEXT NOT NULL,
        checked INTEGER NOT NULL DEFAULT 0)
''')
conn.commit()  
conn.close()

@app.get("/")
@limiter.limit("5 per second")
def index():
    return flask.send_from_directory("static", "index.html")

@app.post("/gifts")
def create_gift():
    data = flask.request.get_json()
    name = data.get('name')
    gift = data.get('gift')

    conn = sqlite3.connect('gifts.db')
    cursor = conn.cursor()
    cursor.execute('INSERT INTO gifts (name, gift) VALUES (?, ?)', (name, gift))
    conn.commit()
    conn.close()

    return '', 201
    
@app.get("/gifts")
def get_gifts():
    conn = sqlite3.connect('gifts.db')
    cursor = conn.cursor()
    cursor.execute('SELECT id, name, gift, checked FROM gifts')
    rows = cursor.fetchall()
    conn.close()
    
    gifts = [{'id': row[0], 'name': row[1], 'gift': row[2], 'checked': True if int(row[3]) == 1 else 0} for row in rows]
    return flask.jsonify(gifts)

@app.post("/checked")
def create_check():
    data = flask.request.get_json()
    check_bool = data.get('check_bool')
    check_id = int(data.get('check_id'))
    conn = sqlite3.connect('gifts.db')
    cursor = conn.cursor()
    check_bool = 1 if data.get('check_bool') else 0
    cursor.execute("UPDATE gifts SET checked = ? WHERE id = ?", (check_bool, check_id))
    # cursor.execute('INSERT INTO checked (check_bool, check_id) VALUES (?)', (check_bool, check_id))
    conn.commit()
    conn.close()

    return '', 201


if __name__ == "__main__":
    app.run()