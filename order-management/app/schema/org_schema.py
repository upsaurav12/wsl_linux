from pydantic import BaseModel, EmailStr

class OrgSchema(BaseModel):
    organisation_name: str
    organisation_admin_email: EmailStr
    organisation_admin_password: str