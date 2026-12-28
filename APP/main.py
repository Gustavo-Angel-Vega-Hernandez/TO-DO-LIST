from fastapi import FastAPI
from APP.routers import usuariosRoutes, seccionesRoutes, tareasRoutes, authRoutes

app = FastAPI(title="API de Tareas")

app.include_router(usuariosRoutes.router)
app.include_router(seccionesRoutes.router)
app.include_router(tareasRoutes.router)
app.include_router(authRoutes.router)

@app.get("/")
def mensajeBienvenida():
    return {"Mensaje": "Bienvenido a la API"}


