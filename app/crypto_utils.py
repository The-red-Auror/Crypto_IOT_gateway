import base64
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding

AES_KEY = b'1234567890123456'

def decrypt_data(iv_base64: str, encrypted_base64: str):
    iv = base64.b64decode(iv_base64)
    encrypted_bytes = base64.b64decode(encrypted_base64)

    cipher = Cipher(algorithms.AES(AES_KEY), modes.CBC(iv))
    decryptor = cipher.decryptor()

    decrypted = decryptor.update(encrypted_bytes) + decryptor.finalize()

    # Remove PKCS7 padding
    unpadder = padding.PKCS7(128).unpadder()
    unpadded_data = unpadder.update(decrypted) + unpadder.finalize()

    return unpadded_data.decode()