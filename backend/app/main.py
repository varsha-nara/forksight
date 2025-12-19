from fastapi import FastAPI
from app.api import routes

app = FastAPI(title="ForkSight")

app.include_router(router.routes)