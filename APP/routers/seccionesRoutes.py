from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from APP.api.deps import get_db
from APP.schemas.secciones_schema import UpdateSection, CreateSection, ShowSection
from APP.services import seccionesServices

router = APIRouter(
    prefix="/secciones",
    tags=["Secciones"]
)

# 1. Crear una sección
@router.post("/", response_model=ShowSection, status_code=status.HTTP_201_CREATED)
async def crear_seccion(seccion_in: CreateSection, db: AsyncSession = Depends(get_db)):
    return await seccionesServices.crear_seccion(db, seccion_in)
    
# 2. Obtener una sección por ID
@router.get("/{id_seccion}", response_model=ShowSection)
async def obtener_seccion_por_id(id_seccion: int, db: AsyncSession = Depends(get_db)):
    seccion = await seccionesServices.obtener_una_seccion_por_id(db, id_seccion)
    if not seccion:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="seccion no encontrada"
        )
    
    return seccion

# 3. Obtener todas las secciones de un usuario
@router.get("/usuario/{id_usuario}", response_model=list[ShowSection])
async def obtener_secciones_por_usuario(id_usuario: int, db: AsyncSession = Depends(get_db)):
    secciones = await seccionesServices.obtener_seccion_por_usuario(db, id_usuario)
    return secciones

# 4. Modificar una sección parcialmente
@router.patch("/{id_seccion}", response_model=ShowSection)
async def modificar_seccion(id_seccion: int, seccion_mod: UpdateSection, db: AsyncSession = Depends(get_db)):
    seccion = await seccionesServices.modificar_seccion(db, id_seccion, seccion_mod)
    if not seccion:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Seccion no encontrada, no se puede modificar"
        )
    return seccion

# 5. Eliminar una sección
@router.delete("/{id_seccion}", status_code=status.HTTP_204_NO_CONTENT)
async def borrar_seccion(id_seccion: int, db: AsyncSession = Depends(get_db)):
    seccion = await seccionesServices.eliminar_seccion(db, id_seccion)
    if not seccion:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Seccion no encontrada"
        )
    return None