# crypto_utils.py
# Handles encryption and decryption using Fernet (AES symmetric encryption)

from cryptography.fernet import Fernet

class CryptoManager:
    def __init__(self, key: bytes):
        # Initialize with a secret key
        self.cipher = Fernet(key)

    def encrypt(self, text: str) -> str:
        # Convert string to encrypted bytes
        return self.cipher.encrypt(text.encode()).decode()

    def decrypt(self, encrypted_text: str) -> str:
        # Convert encrypted text back to readable string
        return self.cipher.decrypt(encrypted_text.encode()).decode()