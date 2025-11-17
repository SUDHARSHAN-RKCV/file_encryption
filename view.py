class CryptoView:
    @staticmethod
    def prompt_action():
        return input("Encrypt or Decrypt a file? (e/d): ").lower()

    @staticmethod
    def get_filename():
        return input("Enter file name: ")

    @staticmethod
    def display_done(msg):
        print(msg)

    @staticmethod
    def get_key():
        k = input("Enter base64-encoded key or leave blank for new: ")
        return k.encode() if k else None
