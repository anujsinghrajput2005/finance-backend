from jose import jwt
from passlib.context import CryptContext

SECRET = "secret"
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(p): return pwd_context.hash(p)
def verify_password(p, h): return pwd_context.verify(p, h)
def create_token(data): return jwt.encode(data, SECRET, algorithm="HS256")
