import sqlite3

DB_PASSWORD = "admin123"
DB_HOST = "localhost"

def get_user(user_id):
    conn = sqlite3.connect("app.db")
    cursor = conn.cursor()
    # SQL injection
    cursor.execute("SELECT * FROM users WHERE id = " + user_id)
    return cursor.fetchall()

def delete_user(username):
    conn = sqlite3.connect("app.db")
    cursor = conn.cursor()
    # SQL injection again
    query = "DELETE FROM users WHERE username = '" + username + "'"
    cursor.execute(query)
    conn.commit()