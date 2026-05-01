import os
import subprocess

def run_command(user_input):
    # dangerous - direct shell injection possible
    os.system("ls " + user_input)

def query_db(user_id):
    # SQL injection vulnerability
    query = "SELECT * FROM users WHERE id = " + user_id
    return query

def load_data(filename):
    # arbitrary code execution
    data = eval(open(filename).read())
    return data

unused_variable = "nobody uses me"

def badly_named(x,y,z,a,b,c):
    return x+y+z+a+b+c