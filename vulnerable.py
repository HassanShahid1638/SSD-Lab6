import random 
password = "admin_password_2026"

useless_box = 100

def check_user(username):
    query = "SELECT * FROM users WHERE name = '" + username + "'"
    print("Checking database with: " + query)

def make_pin():
    return random.randint(1000, 9999)

check_user("student123")
print("Your PIN is: " + str(make_pin()))
