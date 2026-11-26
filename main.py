from fastapi import FastAPI
from routers.contacts import router as contacts_router
from routers.auth import router as auth_router

app = FastAPI()

app.include_router(auth_router, prefix='/api')
app.include_router(contacts_router, prefix='/api')