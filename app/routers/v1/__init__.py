from fastapi import APIRouter

from app import config

from . import index

router = APIRouter()


@router.get(
    "/",
    summary="ヘルスチェック",
    description="サーバの稼働確認用のエンドポイント",
    tags=["v1"],
)
async def health_check():
    return {"status": "ok", "version": config.VERSION, "api": "v1"}


router.include_router(index.router, prefix="/index", tags=["index"])
