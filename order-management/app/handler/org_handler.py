from fastapi import APIRouter, HTTPException
from app.services.org_services import OrgService
from app.schema.org_schema import OrgSchema

router = APIRouter(prefix="/org" , tags=["Organisation"])
service = OrgService()

@router.get("/all")
def get_all_orgs():
    return service.get_all_orgs()

@router.get("/get")
def get_org(name: str):
    org = service.get_org(name)

    if not org:
        raise HTTPException(404, "org not found")
    
    return org


@router.post("/post")
def create_org(payload : OrgSchema):
    response = service.create_org(payload)

    if response is None:
        return HTTPException(status_code=400 ,detail= "Organisation already exists", )
    

    return {
        "message":"organisation created successfully",
        "data":response
    }

@router.delete("/delete")
def delete_org(name: str) :
    res = service.delete_org(name)

    if res is None:
        return HTTPException(status_code=404 , detail="not found")
    

    return {
        "message": "organisation deleted succesfully",
        "data": name
    }


@router.put("/put")
def update_org(name: str, payload: OrgSchema):
    res = service.update_org(name, payload)

    if res is None:
        raise HTTPException(status_code=404 , detail="not found")
    

    return {
        "message": "organisation details updated succesfully",
        "data": name
    }
