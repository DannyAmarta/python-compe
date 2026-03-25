import string
import random

words = string.punctuation + string.digits + string.ascii_letters
words = list(words)
enc = words.copy()

random.shuffle(enc)

password = input('Enter the password')
enc_pass = ''
for element in password:
    index = words.index(element)
    enc_pass += (enc[index])

print(words)
print(enc)
print(enc_pass)