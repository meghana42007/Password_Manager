# password_store.py
# Handles storing, retrieving, deleting encrypted passwords

import json
import os

DATA_FILE = "data.json"

class PasswordStore:
    def __init__(self):
        if not os.path.exists(DATA_FILE):
            with open(DATA_FILE, "w") as f:
                json.dump({}, f)

    def load_data(self):
        with open(DATA_FILE, "r") as f:
            return json.load(f)

    def save_data(self, data):
        with open(DATA_FILE, "w") as f:
            json.dump(data, f, indent=4)

    def add_password(self, site, username, password):
        data = self.load_data()
        data[site] = {
            "username": username,
            "password": password
        }
        self.save_data(data)

    def get_passwords(self):
        return self.load_data()

    def delete_password(self, site):
        data = self.load_data()
        if site in data:
            del data[site]
            self.save_data(data)
            return True
        return False