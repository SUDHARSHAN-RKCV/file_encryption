from cryptography.fernet import Fernet

class CryptoModel:
    def __init__(self, key=None):
        self.key = key or Fernet.generate_key()
        self.cipher = Fernet(self.key)

    def encrypt_file(self, filename):
        with open(filename, 'rb') as f:
            data = f.read()
        encrypted = self.cipher.encrypt(data)
        with open(filename + '.enc', 'wb') as f:
            f.write(encrypted)

    def decrypt_file(self, filename):
        with open(filename, 'rb') as f:
            data = f.read()
        decrypted = self.cipher.decrypt(data)
        outname = filename.replace('.enc', '.dec')
        with open(outname, 'wb') as f:
            f.write(decrypted)
