from pydantic import BaseModel

class UserLogin(BaseModel):
    username: str
    password: str

class TokenReponse(BaseModel):
    access_token: str
    token_type: str = "bearer"

class UserResponse(BaseModel):
    username: str
    role: str
    is_active: bool

    model_config = {"from_attributes": True}