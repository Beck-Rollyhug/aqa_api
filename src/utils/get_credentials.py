from dotenv import load_dotenv
import os


load_dotenv()

def get_credentials():
    user_login = os.getenv("USER_LOGIN")
    user_pass = os.getenv("USER_PASSWORD")
    creds = {
        'username': user_login,
        'password': user_pass,
    }
    return creds