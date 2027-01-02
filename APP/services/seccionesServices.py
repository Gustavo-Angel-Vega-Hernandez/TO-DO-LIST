from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from APP.models.secciones import Seccion
from APP.schemas.secciones_schema import CreateSection, UpdateSection

#Operaciones 
# 1. Crear una seccion
async def crear_seccion(db: AsyncSession, id_usuario: int, seccion_in: CreateSection) -> Seccion:
    seccion = seccion_in.model_dump()
    seccion["id_usuario"] = id_usuario
    nueva_seccion = Seccion(**seccion)
    db.add(nueva_seccion)
    await db.commit()
    await db.refresh(nueva_seccion)
    
    return nueva_seccion

# 2. Obtener una seccion
async def obtener_una_seccion_por_id (db: AsyncSession, id_seccion: int, id_usuario: int) -> Seccion | None:
    stmt = select(Seccion).where(Seccion.id_secciones == id_seccion, Seccion.id_usuario == id_usuario)
    resultado = await db.execute(stmt)
    return resultado.scalar_one_or_none()
    
# 3. Mostrar todas las secciones
async def obtener_seccion_por_usuario(db: AsyncSession, id_usuario: int) -> list[Seccion]:
    stmt = select(Seccion).where(Seccion.id_usuario == id_usuario)
    resultados = await db.execute(stmt)
    
    return resultados.scalars().all()
# 4. Modificar una seccion
async def modificar_seccion(db: AsyncSession, id_seccion: int, id_usuario: int, seccion_mod: UpdateSection) -> Seccion | None:
    seccion = await obtener_una_seccion_por_id(db, id_seccion, id_usuario)
    
    if not seccion:
        return None
    
    datos_modificados = seccion_mod.model_dump(exclude_unset=True)
    
    for campo, valor in datos_modificados.items():
        setattr(seccion, campo, valor)
        
    await db.commit()
    await db.refresh(seccion)
    
    return seccion    
    
# 5 Eliminar una seccion
async def eliminar_seccion(db: AsyncSession, id_seccion: int, id_usuario: int) -> bool:
    seccion = await obtener_una_seccion_por_id(db, id_seccion, id_usuario)
    
    if not seccion:
        return False
    
    await db.delete(seccion)
    await db.commit()
    
    return True