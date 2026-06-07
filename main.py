# main.py
# Entry point for Password Manager

import base64
import os
from crypto_utils import CryptoManager
from password_store import PasswordStore
from auth import create_master_password, verify_master_password
from cryptography.fernet import Fernet

store = PasswordStore()

# Generate or load encryption key
KEY_FILE = "secret.key"

def load_key():
    if not os.path.exists(KEY_FILE):
        key = Fernet.generate_key()
        with open(KEY_FILE, "wb") as f:
            f.write(key)
    else:
        with open(KEY_FILE, "rb") as f:
            key = f.read()
    return key


key = load_key()
crypto = CryptoManager(key)


def setup():
    print("\n--- First Time Setup ---")
    password = input("Create Master Password: ")
    create_master_password(password)
    print("Master password created!\n")


def login():
    print("\n--- Login ---")
    password = input("Enter Master Password: ")
    return verify_master_password(password)


def add_password():
    site = input("Site Name: ")
    username = input("Username: ")
    password = input("Password: ")

    encrypted_password = crypto.encrypt(password)
    store.add_password(site, username, encrypted_password)

    print("Password saved securely!\n")


def view_passwords():
    data = store.get_passwords()

    print("\n--- Stored Passwords ---")
    for site, creds in data.items():
        decrypted = crypto.decrypt(creds["password"])
        print(f"Site: {site}")
        print(f"Username: {creds['username']}")
        print(f"Password: {decrypted}")
        print("----------------------")


def delete_password():
    site = input("Enter site to delete: ")
    if store.delete_password(site):
        print("Deleted successfully!\n")
    else:
        print("Site not found!\n")


def menu():
    while True:
        print("\n===== PASSWORD MANAGER =====")
        print("1. Add Password")
        print("2. View Passwords")
        print("3. Delete Password")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_password()
        elif choice == "2":
            view_passwords()
        elif choice == "3":
            delete_password()
        elif choice == "4":
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    if not os.path.exists("master.key"):
        setup()

    if login():
        menu()
    else:
        print("Incorrect password. Access denied.")