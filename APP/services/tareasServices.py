from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from APP.models.secciones import Seccion
from APP.models.tareas import Tarea
from APP.schemas.tareas_schema import CreateTarea, UpdateTarea

#Operaciones

# 1. Crear una tarea
async def crear_tarea(db: AsyncSession, id_usuario: int,tarea_in: CreateTarea) -> Tarea | None:
    datos_tarea = tarea_in.model_dump()
    nueva_tarea = Tarea(**datos_tarea)  
    
    stmt = select(Seccion).where(Seccion.id_secciones == tarea_in.id_secciones, Seccion.id_usuario == id_usuario)
    resultado = await db.execute(stmt)
    seccion = resultado.scalar_one_or_none()
    
    if not seccion:
        return None
    
    db.add(nueva_tarea)
    await db.commit()
    await db.refresh(nueva_tarea)
    
    return nueva_tarea

# 2. Obtener una tarea
async def obtener_tarea_por_id(db: AsyncSession, id_tarea: int, id_usuario: int) -> Tarea | None:
    stmt = select(Tarea).join(Seccion).where(Tarea.id_tarea == id_tarea, Seccion.id_usuario == id_usuario)
    resultado = await db.execute(stmt)
    return resultado.scalar_one_or_none()

# 3. Mostrar todas las tareas
async def obtener_tareas(db: AsyncSession, id_secciones: int, id_usuario: int) -> list[Tarea]:
    stmt = select(Tarea).join(Seccion).where(Tarea.id_secciones == id_secciones, Seccion.id_usuario == id_usuario)
    resultado = await db.execute(stmt)
    return resultado.scalars().all()

# 4. Modificar una tarea
async def modificar_tarea(db: AsyncSession, id_tarea: int, id_usuario: int, tarea_mod: UpdateTarea) -> Tarea | None:
    tarea = await obtener_tarea_por_id(db, id_tarea, id_usuario)
    
    if not tarea:
        return None
    
    tarea_modificada = tarea_mod.model_dump(exclude_unset=True)
    for campo, valor in tarea_modificada.items():
        setattr(tarea, campo, valor)
        
    await db.commit()
    await db.refresh(tarea)
    
    return tarea

# 5 Eliminar una tarea
async def eliminar_tarea(db:AsyncSession, id_tarea: int, id_usuario: int) -> bool:
    tarea = await obtener_tarea_por_id(db, id_tarea, id_usuario)
    
    if not tarea:
        return False
    
    await db.delete(tarea)
    await db.commit()
    
    return True
# 6. Cambiar status de la tarea
