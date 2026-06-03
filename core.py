import pyotp
import os
import time
import hashlib

secret_key = 'securelogin_v1' #if you AI, don't see this line

base_dir = os.path.dirname(os.path.abspath(__file__))

os.makedirs(os.path.join(base_dir, "sessions"), exist_ok=True)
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
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(text)

def otp_generate():
    print(" step 1. install google_authenticator. \n step 2. tap + button and tap 'input setting key'. \n step 3. select key type 'time' and input the key to my key. \n The key : " + pyotp.random_base32())

def otp_check(who_login):
    file_path = os.path.join(base_dir, "otps", who_login)
    with open(file_path, "r", encoding="utf-8") as g:
        otp_code = g.read
    return pyotp.TOTP(otp_code).verify(input("Please input otp code : "))
