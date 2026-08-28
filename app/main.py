from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.productos.router import router as productos_router

app = FastAPI(
    title="TP Productos (arquitectura de capas)",
    description="CRUD de Alumnos con router / schemas / repository / models — BD en memoria",
    version="1.0.0",
)

# CORS: para que un front en http://localhost:5173 (React) pueda consumir la API
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["http://localhost:5173"],
#     allow_methods=["*"],
#     allow_headers=["*"],
#     allow_credentials=True,
# )


@app.get("/")
def home():
    return {"message": "API de Alumnos — Clase 30 (capas + CORS)"}


# Se monta el router del recurso Alumnos (queda bajo /alumnos)
app.include_router(productos_router)