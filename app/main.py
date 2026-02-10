from fastapi import FastAPI
from app.database import engine
from app import models
from app.events import router as events_router
from app.analytics import router as analytics_router

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Lightweight Analytics REST Service")

app.include_router(events_router)
app.include_router(analytics_router)
