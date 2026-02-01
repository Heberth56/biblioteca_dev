from fastapi import APIRouter
from models.biblioteca_models import Libro
from controllers.libros_controllers import crear_libro, listar_libros, eliminar_libro, actualizar_libro

router = APIRouter(
    prefix='/libro',
    tags=['libros CRUD']
)

@router.post("/add_libro")
async def crear(libro: Libro):
    return await crear_libro(libro)

@router.get("/list_libro")
async def listar():
    return await listar_libros()

@router.put("/edit_libro/{id_libro}")
async def actualizar(id_libro: int, libro: Libro):
    return await actualizar_libro(id_libro, libro)

@router.delete("/del_libro/{id_libro}")
async def eliminar(id_libro: int):
    return await eliminar_libro(id_libro)


