from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import AsyncSession
import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer

from APP.db.database import AsyncSessionLocal
from APP.core.config import settings
from APP.models.usuarios import Usuario
from APP.services import userServices

#Le avisa a fastapi y a swagger que el token se obtiene en login
oauth2_schema = OAuth2PasswordBearer(tokenUrl="login")

async def get_db() -> AsyncGenerator[AsyncSession, None]:
    
    async with AsyncSessionLocal() as session:
        yield session

async def get_current_user(
    token: str = Depends(oauth2_schema), db: AsyncSession = Depends(get_db)) -> Usuario:
    credential_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="No se pudieron validar las credenciales",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        user_id_str = payload.get("sub")
        if user_id_str is None:
            raise credential_exception
        user_id = int(user_id_str)
    except(jwt.InvalidTokenError, ValueError):
        raise credential_exception
    
    usuario = await userServices.obtener_usuario_por_id(db, user_id)
    
    if usuario is None:
        raise credential_exception
    
    return usuario
