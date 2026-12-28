from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession

from APP.api.deps import get_db
from APP.core.security import crear_acess_token
from APP.services import userServices

router = APIRouter(tags=["Autenticacion"])

@router.post("/login")
async def login(
    form_data: OAuth2PasswordRequestForm = Depends(), 
    db: AsyncSession = Depends(get_db)
):
    usuario = await userServices.autenticar_usuario(db, form_data.username, form_data.password)
    if not usuario:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email o contraseña incorrectos",
            headers={"WWW-Authenticate": "Bearer"}
        )
    
    access_token = crear_acess_token(data={"sub": str(usuario.id_usuario)})
    return {"access_token": access_token, "token_type": "bearer"}
    
    
