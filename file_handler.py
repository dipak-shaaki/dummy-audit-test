import os
import pickle

SECRET_KEY = "hardcoded_secret_key_123"

def load_config(filename):
    # arbitrary code execution via pickle
    with open(filename, "rb") as f:
        return pickle.load(f)

def read_file(base_dir, filename):
    # path traversal vulnerability
    filepath = base_dir + "/" + filename
    with open(filepath, "r") as f:
        return f.read()

def execute_command(cmd):
    # shell injection
    os.system(cmd)

unused_import = "this does nothing"
x=1
y=2