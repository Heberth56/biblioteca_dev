from fastapi import APIRouter
from datetime import date
from models.biblioteca_models import Prestamo
from controllers.prestamos_controllers import crear_prestamo, listar_prestamos, devolver_libro

router = APIRouter(
    prefix='/prestamo',
    tags=['Préstamos CRUD']
)

@router.post("/add_prestamo")
async def crear(prestamo: Prestamo):
    return await crear_prestamo(prestamo)

@router.get("/list_prestamos")
async def listar():
    return await listar_prestamos()

@router.put("/devolver/{id_prestamo}")
async def devolver(id_prestamo: int):
    return await devolver_libro(id_prestamo)
