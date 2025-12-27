from pydantic import BaseModel
class LoginRequest(BaseModel):
    username: str
    password: str

class RegisterRequest(BaseModel):
    username: str
    password: str
    name: str
    createdby: str
    user_indentity : dict

class ForgotPassword(BaseModel):
    username: str
    mobile_number: str
    new_password: str

class ChangePassword(BaseModel):
    old_password: str
    new_password: str
