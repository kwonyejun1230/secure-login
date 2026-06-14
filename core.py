import pyotp
import os
import time
import hashlib
import re

secret_key = 'securelogin_v1'

base_dir = os.path.dirname(os.path.abspath(__file__))

os.makedirs(os.path.join(base_dir, "logs"), exist_ok=True)
os.makedirs(os.path.join(base_dir, "users"), exist_ok=True)
os.makedirs(os.path.join(base_dir, "otps"), exist_ok=True)

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def generate_token(username):
    return hashlib.sha256((secret_key + username).encode()).hexdigest()

def write_log(text):
    filename = time.strftime("%Y-%m-%d_%H-%M-%S") + ".log"
    file_path = os.path.join(base_dir, "logs", filename)
    try:
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(text)
        f.close()
    except:
        print("error, try later")

def otp_generate(id):
    otpkeytmp = pyotp.random_base32()
    k = open(os.path.join(base_dir, "otps", id), "w", encoding="utf-8")
    k.write(otpkeytmp)
    print(" step 1. install google_authenticator. \n step 2. tap + button and tap 'input setting key'. \n step 3. select key type 'time' and input the key to my key. \n The key : " + otpkeytmp)

def otp_check(who_login):
    file_path = os.path.join(base_dir, "otps", who_login)
    try:
        with open(file_path, "r", encoding="utf-8") as g:
            otp_code = g.read()
        g.close()
    except FileNotFoundError:
        print("invalid user")
        return False
    except:
        print("error, try later")
    return pyotp.TOTP(otp_code).verify(input("Please input otp code : "))

def sign_up(ID, Password):
    path = os.path.join("users", ID + ".user")
    if os.path.isfile(path):
        print("already some User use this ID. Use other ID.")
    else:
        has_letter = bool(re.search(r"[a-zA-Z]", Password))
        has_number = bool(re.search(r"\d", Password))
        has_special = bool(re.search(r"[^a-zA-Z0-9]", Password))
        if has_letter and has_number and has_special:
            try:
                with open(path, "w", encoding="utf-8") as I:
                    I.write(Password)
                I.close()
                otp_generate(ID)
                return True
            except:
                print("error, try again")
        else:
            print("password not strong!")
    return False

def sign_in(id, password):
    path = os.path.join("users", id + ".user")
    if os.path.isfile(path):
        with open(path, "r", encoding="utf-8") as I:
            if password == I.read():
                if otp_check():
                    return True
                else:
                    print("otp code is wrong!")
            else:
                print("password is wrong!")
    else:
        print("can't find ID")
    return False