from model import CryptoModel
from view import CryptoView

class CryptoController:
    def run(self):
        action = CryptoView.prompt_action()
        key = CryptoView.get_key()
        cm = CryptoModel(key)

        fname = CryptoView.get_filename()
        if action == 'e':
            cm.encrypt_file(fname)
            CryptoView.display_done(f"File encrypted. Key: {cm.key.decode()}")
        elif action == 'd':
            cm.decrypt_file(fname)
            CryptoView.display_done(f"File decrypted: {fname.replace('.enc', '.dec')}")
