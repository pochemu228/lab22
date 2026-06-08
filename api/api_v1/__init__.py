from fastapi import APIRouter
from .books import router as books_router

router = APIRouter(prefix="/books", tags=["books"])
router.include_router(books_router)