import random
import string
import pyperclip

password_length = int(input("Password length: "))

digits = string.digits
letters = string.ascii_letters
symbols = string.punctuation

password = ""
for i in range(password_length):
    password += random.choice(digits + letters + symbols)

print(password)

print("Закрыть программу - 0\n")
print("Скопироовать пароль в буфер обмена - 1\n")


def copy_password(_password):
    pyperclip.copy(_password)

def stop():
    return None


vlaue = int(input())

if vlaue == 0:
    stop()

if vlaue == 1:
    copy_password(password)

else:
    stop()











