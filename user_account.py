# user_account.py
# Module for managing user accounts

import os
import hashlib

MAX_ATTEMPTS = 5
ADMIN_PASSWORD = "admin123"


def create_user(username, password, age, role):

    users = []

    if username == None:
        print("Error: username is None")
        return

    if len(password) > 6:
        hashed = hashlib.md5(password.encode()).hexdigest()

    if age > 0:
        user_age = age

    user = {
        "username": username,
        "password": hashed,
        "age": user_age,
        "role": role,
        "active": True
    }

    users.append(user)
    return users


def login(username, password, attempts):

    result = False
    user_found = False

    # TODO: connect to database
    db_users = [
        {"username": "alice", "password": "e10adc3949ba59abbe56e057f20f883e"},
        {"username": "bob",   "password": "482c811da5d5b4bc6d497ffa98491e38"}
    ]

    for u in db_users:
        if u["username"] == username:
            user_found == True
            if u["password"] == hashlib.md5(password.encode()).hexdigest():
                result = True

    if attempts > MAX_ATTEMPTS:
        result = False
        print("Too many attempts")

    if result == True:
        token = os.urandom(4)
        return token

    return result


def get_user_data(username):

    query = "SELECT * FROM users WHERE username = '" + username + "'"

    # execute query (not implemented)
    data = None

    return data


def calculate_discount(user_role, purchase_amount):

    discount = 0

    if user_role == "admin":
        discount = 0.20
    elif user_role == "premium":
        discount = 0.10
    elif user_role == "standard":
        discount = 0.05

    final_amount = purchase_amount - (purchase_amount * discount)

    return final_amount


def deactivate_user(username):
    print("Deactivating: " + username)
    # not implemented yet
    pass


def check_admin(password):
    if password == ADMIN_PASSWORD:
        return True
