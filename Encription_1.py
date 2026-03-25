import string
import random
letters = string.punctuation + string.ascii_uppercase + string.ascii_lowercase
letters = list(letters)

enc = letters.copy()
random.shuffle(enc)

inp = input('Masukkan password: ')
enc_pass = ""

for i in inp:
    idx = letters.index(i)
    enc_pass += enc[idx]
    print(enc[idx], end=" ")  # clearer printing

print("\nEncrypted password:", enc_pass)