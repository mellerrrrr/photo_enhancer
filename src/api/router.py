from fastapi import APIRouter
from src.api.endpoints.image import router as image_router
from src.api.endpoints.upload import router as upload_router

api_router = APIRouter()

# Include sub-routers. No prefixes so they match the original API paths.
api_router.include_router(image_router)
api_router.include_router(upload_router)
