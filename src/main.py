from fastapi import FastAPI
from fastapi_pagination import add_pagination

from src.incidents import router as incidents_router


app = FastAPI()
add_pagination(app)


app.include_router(incidents_router.router, tags=["incidents"])
