from pydantic import BaseModel, EmailStr
import bcrypt

class User(BaseModel):
    username: str
    email: EmailStr
    hashed_password: str

def hash_password(plain_password: str) -> str:
    return bcrypt.hashpw(plain_password.encode(), bcrypt.gensalt()).decode()