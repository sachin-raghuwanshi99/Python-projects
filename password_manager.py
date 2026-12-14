import base64
from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

'''
def write_key():
    key = Fernet.generate_key()
    with open("key.key", "wb") as key_file:
        key_file.write(key) '''

def load_key():
    with open("key.key", "rb") as f:
        return f.read()

master_pwd = input("what is the master password? ")

kdf = PBKDF2HMAC(
    algorithm=hashes.SHA256(),
    length=32,
    salt=load_key(),
    iterations=1_200_000,
)
key = base64.urlsafe_b64encode(kdf.derive(master_pwd.encode()))
fer = Fernet(key)



def view():
    with open('password.txt', 'r') as f:
        for line in f.readlines():
            data = line.rstrip()
            user, passw = line.rstrip().split("|")
            try:
                print("User:", user, ", passw:", fer.decrypt(passw.encode()).decode())
            except InvalidToken:
                print("Wrong master password or corrupted entry")
            

def add():
    name = input('Account name: ')
    pwd = input("password: ")

    with open('password.txt', 'a') as f:
        f.write(name + "|" + fer.encrypt(pwd.encode()).decode() + "\n")

while True:
    mode = input("Would you like to add a new password or view exisiting ones (view,add)? ")
    if mode == "q":
        break

    if mode == "view":
        view()
    elif mode == "add":
        add()
    else:
        print("invalid mode")
        continue