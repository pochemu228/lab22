from fastapi import APIRouter

router = APIRouter(include_in_schema=False)

from . import main_views