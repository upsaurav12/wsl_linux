from fastapi import FastAPI
from app.handler.org_handler import router as order_router
from app.handler.admin_user_handler import router as admin_user

app = FastAPI()

# Register routes
app.include_router(order_router)
app.include_router(admin_user)

@app.get("/")
def root():
    return {"message": "Order Management API running!"}
