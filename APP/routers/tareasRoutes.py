from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from APP.api.deps import get_db, get_current_user
from APP.models.usuarios import Usuario
from APP.schemas.tareas_schema import CreateTarea, UpdateTarea, ShowTarea
from APP.services import tareasServices

router = APIRouter(
    prefix="/tareas",
    tags=["Tareas"]
)

# 1. Crear una tarea
@router.post("/", response_model=ShowTarea, status_code=status.HTTP_201_CREATED)
async def crear_tarea(tarea_in: CreateTarea, current_user: Usuario = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    tarea = await tareasServices.crear_tarea(db, current_user.id_usuario, tarea_in)
    if not tarea:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Seccion no encontrada"
        )
    return tarea 

# 2. Obtener una tarea por ID
@router.get("/{id_tarea}", response_model=ShowTarea)
async def obtener_tarea_por_id(id_tarea: int, current_user: Usuario = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    tarea = await tareasServices.obtener_tarea_por_id(db, id_tarea, current_user.id_usuario)
    if not tarea:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No se encontro ninguna tarea con este id"
        )
    return tarea

# 3. Obtener todas las tareas de una sección
@router.get("/seccion/{id_seccion}", response_model=list[ShowTarea])
async def obtener_todas_las_tareas_de_seccion(id_seccion: int,  current_user: Usuario = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    tareas = await tareasServices.obtener_tareas(db, id_seccion, current_user.id_usuario)
    return tareas
    
# 4. Modificar una tarea parcialmente
@router.patch("/{id_tarea}", response_model=ShowTarea)
async def modificar_tarea(id_tarea: int, tarea_mod: UpdateTarea, current_user: Usuario = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    tarea = await tareasServices.modificar_tarea(db, id_tarea, current_user.id_usuario, tarea_mod)
    if not tarea:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tarea no encontrada"
        )
    return tarea
    
# 5. Eliminar una tarea
@router.delete("/{id_tarea}", status_code=status.HTTP_204_NO_CONTENT)
async def eliminar_tarea(id_tarea: int, current_user: Usuario = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    tarea = await tareasServices.eliminar_tarea(db, id_tarea, current_user.id_usuario)
    if not tarea:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tarea no encontrada"
        )
    return None