from pydantic import BaseModel
from typing import Optional, List
from datetime import date


class Autor(BaseModel):
    nombre: str
    nacionalidad: Optional[str]


class Categoria(BaseModel):
    nombre: str


class Libro(BaseModel):
    titulo: str
    anio_publicacion: int
    id_autor: int
    id_categoria: int

class Usuario(BaseModel):
    nombre: str
    apellido: str
    email: str
    telefono: Optional[str]

class PrestamoDetalle(BaseModel):
    id_libro: int 

class Prestamo(BaseModel):
    fecha_prestamo: date
    id_usuario: int
    libros: List[PrestamoDetalle]
