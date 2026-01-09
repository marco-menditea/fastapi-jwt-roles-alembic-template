from pydantic import BaseModel
from fastapi.security import OAuth2PasswordRequestForm
class UserCreate(BaseModel):
    nombre: str
    email: str
    password: str

class LoginRequest(BaseModel):
    email: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
