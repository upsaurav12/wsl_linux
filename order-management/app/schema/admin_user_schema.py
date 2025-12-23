from pydantic import BaseModel, EmailStr

class AdminUserSchema(BaseModel):
    name : str
    orgID: str
    email: EmailStr
    password: str