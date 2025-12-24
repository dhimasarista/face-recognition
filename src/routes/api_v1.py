from fastapi import APIRouter

from src.controllers import capture_controller

api_router = APIRouter()
api_router.include_router(capture_controller.router, prefix="", tags=["capture"])
