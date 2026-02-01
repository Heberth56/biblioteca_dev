from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import usuarios_routes, autores_router, libros_router, prestamos_router

app = FastAPI(
    title="BIBLIOTECA DEV",
    description="PROYECTO DE ADMINISTRACION DE BASE DE DATOS BIBLIOTECA DEV",
    version="0.1.0",    
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(usuarios_routes.router)
app.include_router(autores_router.router)
app.include_router(libros_router.router)
app.include_router(prestamos_router.router)