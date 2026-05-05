import os
import subprocess
import pickle
import yaml
import hashlib
import logging
import sqlite3

# === HARD CODED SECRETS (Secret Scanning will catch these) ===
SECRET_KEY = "supersecret_hardcoded_key_12345"
DB_PASSWORD = "P@ssw0rd2026!"
AWS_ACCESS_KEY = "AKIAIOSFODNN7EXAMPLE"
API_TOKEN = "ghp_abcdefghijklmnopqrstuvwxyz123456"


def run_command(user_input):
    # Command Injection
    os.system("ls " + user_input)          # Dangerous
    subprocess.call("echo " + user_input, shell=True)


def query_db(user_id):
    # SQL Injection
    query = "SELECT * FROM users WHERE id = " + user_id
    return query


def load_data(filename):
    # Arbitrary code execution via eval
    data = eval(open(filename).read())
    return data


def load_pickle_unsafe(filename):
    # Insecure Deserialization (High severity)
    with open(filename, 'rb') as f:
        return pickle.loads(f.read())


def load_yaml_unsafe(data):
    # Unsafe YAML loading
    return yaml.load(data, Loader=yaml.FullLoader)


def hash_password(password):
    # Weak cryptography
    return hashlib.md5(password.encode()).hexdigest()


def read_file(user_path):
    # Path Traversal
    base_path = "/app/data/"
    return open(base_path + user_path).read()


def execute_dynamic_code(code_str):
    # Exec vulnerability
    exec(code_str)


def log_sensitive_data(username, password):
    # Logging secrets
    logging.info(f"User {username} logged in with password: {password}")


# Weak random / crypto
import random
def generate_token():
    return str(random.randint(100000, 999999))   # Predictable


# SQLite unsafe usage
def unsafe_sqlite_query(user_input):
    conn = sqlite3.connect(':memory:')
    conn.execute("SELECT * FROM users WHERE name = '" + user_input + "'")
    conn.close()


unused_variable = "nobody uses me"


def badly_named(x, y, z, a, b, c):
    return x + y + z + a + b + c