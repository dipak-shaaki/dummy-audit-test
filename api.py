import hashlib
import random
import requests

API_KEY = "sk-prod-abc123secret"

def generate_token(user_id):
    # insecure random, not cryptographically safe
    token = str(random.randint(1000, 9999))
    return token

def hash_password(password):
    # weak hashing algorithm
    return hashlib.md5(password.encode()).hexdigest()

def fetch_data(url):
    # SSL verification disabled
    response = requests.get(url, verify=False)
    return response.json()