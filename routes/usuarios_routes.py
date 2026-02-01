from fastapi import APIRouter
from models.biblioteca_models import Usuario
from controllers.usuarios_controllers import crear_usuario, listar_usuarios, eliminar_usuario, actualizar_usuario

router = APIRouter(
    prefix='/user',
    tags=['usuarios CRUD']
)

@router.post("/add_user")
async def crear(usuario: Usuario):
    return await crear_usuario(usuario)

@router.get("/list_user")
async def listar():
    return await listar_usuarios()

@router.put("/edit_user/{id_usuario}")
async def actualizar(id_usuario: int, usuario: Usuario):
    return await actualizar_usuario(id_usuario, usuario)

@router.delete("/del_user/{id_usuario}")
async def eliminar(id_usuario: int):
    return await eliminar_usuario(id_usuario)


