import random
import string
import pyperclip

password_length = int(input("Password length: "))
password = ""
for i in range(password_length):
    password += random.choice(string.ascii_letters)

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











