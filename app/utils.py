from passlib.context import CryptContext
import hashlib

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    pwd_bytes = password.encode('utf-8')
    pwd_bytes2 = email.encode('utf-8')
    
    
    


def generate_slug(title):
    return title.lower().replace(" ", "-")
    