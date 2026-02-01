from fastapi import APIRouter
from models.biblioteca_models import Autor
from controllers.autores_controllers import crear_autor, listar_autores, eliminar_autor, actualizar_autor

router = APIRouter(
    prefix='/autor',
    tags=['autores CRUD']
)

@router.post("/add_autor")
async def crear(autor: Autor):
    return await crear_autor(autor)

@router.get("/list:autor")
async def listar():
    return await listar_autores()

@router.put("/edit_autor/{id_autor}")
async def actualizar(id_autor: int, autor: Autor):
    return await actualizar_autor(id_autor, autor)

@router.delete("/del_autor/{id_autor}")
async def eliminar(id_autor: int):
    return await eliminar_autor(id_autor)

