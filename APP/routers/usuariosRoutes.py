from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from APP.api.deps import get_db, get_current_user
from APP.models.usuarios import Usuario
from APP.schemas.usuarios_schema import CreateUser, UpdateUser, ShowUser
from APP.services import userServices

router = APIRouter(
    prefix="/usuarios",
    tags=["Usuarios"]
)

# 1. Crear usuario
@router.post("/", response_model=ShowUser, status_code=status.HTTP_201_CREATED)
async def crear_usuario(usuario_in: CreateUser, db: AsyncSession = Depends(get_db)):
    return await userServices.crear_usuario(db, usuario_in)

# 2.Obtener un usuario por ID
@router.get("/me", response_model=ShowUser)
async def obtener_usuario(current_user: Usuario = Depends(get_current_user)):
    return current_user

# 3. Modoficar usuario parcialmente
@router.patch("/me", response_model=ShowUser)
async def actualizar_mi_usuario(usuario_mod: UpdateUser, current_user: Usuario = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    usuario = await userServices.modificar_usuario(db, current_user.id_usuario, usuario_mod)
    if not usuario:
        raise HTTPException(
          status_code=status.HTTP_404_NOT_FOUND,
          detail="Usuario no encontrado"  
        )
    return usuario

# 4. Eliminar usuario
@router.delete("/me", status_code=status.HTTP_204_NO_CONTENT)
async def eliminar_mi_usuario(current_user: Usuario = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    usuario = await userServices.eliminar_usuario(db, current_user.id_usuario)
    if not usuario:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuario no encontrado"
        )
    return None