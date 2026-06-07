# auth.py
# Handles master password creation and verification using hashing

import os
import hashlib

MASTER_FILE = "master.key"

def create_master_password(password: str):
    # Hash the password before storing (security best practice)
    hashed = hashlib.sha256(password.encode()).hexdigest()

    with open(MASTER_FILE, "w") as f:
        f.write(hashed)


def verify_master_password(password: str) -> bool:
    if not os.path.exists(MASTER_FILE):
        return False

    hashed_input = hashlib.sha256(password.encode()).hexdigest()

    with open(MASTER_FILE, "r") as f:
        stored = f.read()

    return hashed_input == stored