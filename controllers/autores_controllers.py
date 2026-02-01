from config.conexion import get_connection
from models.biblioteca_models import Autor

async def crear_autor(autor: Autor):
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO autor (nombre, nacionalidad) VALUES (%s, %s) RETURNING *",
            (autor.nombre, autor.nacionalidad)
        )
        data = cur.fetchone()
        conn.commit()
        return {'message': 'Autor creado', 'data': data}
    except Exception as e:
        return {'message': f'Ocurrio un error inesperado {e}', 'data': None}
    finally:
        cur.close()
        conn.close()

async def listar_autores():
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM autor")
        data = cur.fetchall()
        return {'message': 'Lista de autores', 'data': data}
    except Exception as e:
        return {'message': f'Ocurrio un error inesperado {e}', 'data': None}
    finally:
        cur.close()
        conn.close()

async def actualizar_autor(id_autor: int, autor: Autor):
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(
            "UPDATE autor SET nombre=%s, nacionalidad=%s WHERE id_autor=%s RETURNING *",
            (autor.nombre, autor.nacionalidad, id_autor)
        )
        data = cur.fetchone()
        conn.commit()
        return {'message': 'Autor actualizado', 'data': data}
    except Exception as e:
        return {'message': f'Ocurrio un error inesperado {e}', 'data': None}
    finally:
        cur.close()
        conn.close()

async def eliminar_autor(id_autor: int):
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(
            "DELETE FROM autor WHERE id_autor=%s RETURNING *",
            (id_autor,)
        )
        data = cur.fetchone()
        conn.commit()
        return {'message': 'Autor eliminado', 'data': data}
    except Exception as e:
        return {'message': f'Ocurrio un error inesperado {e}', 'data': None}
    finally:
        cur.close()
        conn.close()



