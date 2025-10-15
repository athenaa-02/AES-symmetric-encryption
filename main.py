from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
import os


key = os.urandom(32)
message = 'This is a secret message!'


def encrypt_message(key, plaintext):
    iv = os.urandom(16)
    cipher = Cipher(algorithms.AES(key), modes.CFB(iv), backend=default_backend())
    encryptor = cipher.encryptor()
    ciphertext = encryptor.update(plaintext.encode('utf-8'))+encryptor.finalize()

    return iv+ciphertext


def decrypt_message(key, ciphertext):
    iv = ciphertext[:16]
    ciphertext = ciphertext[16:]
    cipher = Cipher(algorithms.AES(key), modes.CFB(iv), backend=default_backend())
    decryptor = cipher.decryptor()
    plaintext = decryptor.update(ciphertext)+decryptor.finalize()

    return plaintext.decode('utf-8')


encrypted = encrypt_message(key, message)

decrypted = decrypt_message(key, encrypted)

print('plaintext:', message)
print('encrypted:', encrypted)

print('decript', decrypted)
