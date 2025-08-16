from fastapi import APIRouter

from app import config
from app.routers.v1 import router as router_v1

router = APIRouter()

tags_metadata = [
    {"name": "v1", "description": "WEB-API ver.1"},
]


@router.get(
    "/", summary="health check", description="Health check endpoint", tags=["health"]
)
async def health_check():
    return {"status": "ok", "version": config.VERSION}


router.include_router(router_v1, prefix=f"{config.API_ROUTE}/v1", tags=["v1"])
