from fastapi import APIRouter, HTTPException
from app.services.admin_user_services import AdminUserService
from app.schema.admin_user_schema import AdminUserSchema



router = APIRouter(prefix="/user", tags=["AdminUser"])
service = AdminUserService()




@router.post("/create")
def create_user(payload: AdminUserSchema ):
    response = service.create_user(payload)
    if response is None:
        return HTTPException(status=400, detail="user already existed")


    return {
        "message": "user created successufull",
        "data": response
    }