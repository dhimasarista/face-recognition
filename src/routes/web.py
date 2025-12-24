from fastapi import APIRouter

from src.controllers import index_controller

web_router = APIRouter()
web_router.include_router(index_controller.router, prefix="", tags=["web"])
