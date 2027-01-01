from fastapi import FastAPI

from app.api.v1.router import api_router
from app.core.config import settings
from app.exceptions import register_exception_handlers

app = FastAPI(title=settings.PROJECT_NAME)
register_exception_handlers(app)
app.include_router(api_router, prefix=settings.API_V1_PREFIX)


@app.get("/health")
async def health_check():
    return {"status": "ok"}