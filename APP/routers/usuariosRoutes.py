from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from APP.api.deps import get_db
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
@router.get("/{id_usuario}", response_model=ShowUser)
async def obtener_usuario(id_usuario: int, db: AsyncSession = Depends(get_db)):
    usuario = await userServices.obtener_usuario_por_id(db, id_usuario)
    if not usuario:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuario no encontrado"
        )
    return usuario

# 3. Modoficar usuario parcialmente
@router.patch("/{id_usuario}", response_model=ShowUser)
async def actualizar_usuario(usuario_mod: UpdateUser, id_usuario: int, db: AsyncSession = Depends(get_db)):
    usuario = await userServices.modificar_usuario(db, id_usuario, usuario_mod)
    if not usuario:
        raise HTTPException(
          status_code=status.HTTP_404_NOT_FOUND,
          detail="Usuario no encontrado"  
        )
    return usuario

# 4. Eliminar usuario
@router.delete("/{id_usuario}", status_code=status.HTTP_204_NO_CONTENT)
async def eliminar_usuario(id_usuario: int, db: AsyncSession = Depends(get_db)):
    usuario = await userServices.eliminar_usuario(db, id_usuario)
    if not usuario:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuario no encontrado"
        )
    return None