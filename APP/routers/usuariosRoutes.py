from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from APP.api.deps import get_db
from APP.schemas.usuarios_schema import CreateUser, UpdateUser, ShowUser
from APP.services import userServices

router = APIRouter(
    prefix="/usuarios",
    tags=["Usuarios"]
)

