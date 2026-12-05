from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
import base64

# Kunci harus 16, 24, atau 32 byte
key = b'1234567890123456'

plaintext = "Selamat belajar kriptografi"

# Membuat objek AES
cipher = AES.new(key, AES.MODE_CBC)

# Enkripsi
ciphertext = cipher.encrypt(
    pad(plaintext.encode(), AES.block_size)
)

iv = cipher.iv

print("IV :", base64.b64encode(iv).decode())
print("Ciphertext :", base64.b64encode(ciphertext).decode())

# ----------------------
# Dekripsi
# ----------------------

decipher = AES.new(key, AES.MODE_CBC, iv)

decrypted = unpad(
    decipher.decrypt(ciphertext),
    AES.block_size
)

print("Plaintext :", decrypted.decode())