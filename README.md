*COMAPANY*: CODETECH IT SOLUTIONS

*NAME*: CHIDIRI MEGHANA

*INTERN ID*: CITS3871

*DOMAIN*:PYTHON PROGRAMMING

*DURATION*:06 June 2026 - 04 July 2026

*MENTOR*: NEELA SANTOSH

#DESCRIPTION

 Project Description
The Password Manager is a secure Python-based desktop application designed to store and manage user credentials safely using encryption techniques. It allows users to save, retrieve, and delete passwords for different websites while ensuring that sensitive data is never stored in plain text.

The system uses a master password for authentication and encrypts all stored passwords using symmetric encryption (Fernet). This ensures that even if the data file is accessed directly, the information remains unreadable without the decryption key.

⚙️ Key Features

🔐 Master password authentication

🔒 AES-style encryption using Fernet

➕ Add new website credentials securely

👀 View saved passwords (decrypted at runtime)

❌ Delete stored credentials

📁 Persistent storage using JSON file

🧠 Secure password hashing for master password

🧠 Technologies Used
Python 3

Cryptography library (Fernet encryption)

JSON for data storage

Hashlib for password hashing

VS Code as development environment

🏗️ System Design
The project is modular and divided into:

main.py → Application entry point and user interface logic

crypto_utils.py → Handles encryption and decryption

auth.py → Manages master password security

password_store.py → Handles data storage and retrieval

data.json → Encrypted password database

🔐 Security Approach
Passwords are encrypted before storage using symmetric encryption

Master password is hashed using SHA-256 (not stored in plain text)

Encryption key is stored separately to improve security design

JSON storage ensures lightweight and portable database handling

🚀 Future Improvements
GUI-based interface using Tkinter or PyQt

Password strength checker

Automatic password generator

Search and tagging system

Database migration using SQLite

Clipboard copy feature

🎯 Outcome
This project demonstrates practical knowledge of:

Data encryption

File handling in Python

Modular programming

Basic cybersecurity principles

It serves as a strong foundation for real-world secure application development.

#OUTPUT


<img width="1920" height="1080" alt="Image" src="https://github.com/user-attachments/assets/29597dd3-40f2-49b5-bc8e-4a2d8845a639" />

<img width="1920" height="1080" alt="Image" src="https://github.com/user-attachments/assets/7f408866-67be-4fb9-9d33-29aeecbc9c82" />
