import hashlib
import sqlite3

def login(username, password):
    # weak hashing
    hashed = hashlib.md5(password.encode()).hexdigest()
    
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    
    # SQL injection again
    cursor.execute("SELECT * FROM users WHERE username = '" + username + "'")
    
    return cursor.fetchone()

def reset_password(email):
    # hardcoded secret used for token
    secret = "reset123"
    token = email + secret
    return token