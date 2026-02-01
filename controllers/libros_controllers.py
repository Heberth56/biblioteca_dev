from config.conexion import get_connection
from models.biblioteca_models import Libro

async def crear_libro(libro: Libro):
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(
            """
            INSERT INTO libro (titulo, anio_publicacion, id_autor, id_categoria)
            VALUES (%s, %s, %s, %s)
            RETURNING *
            """,
            (libro.titulo, libro.anio_publicacion, libro.id_autor, libro.id_categoria)
        )
        data = cur.fetchone()
        conn.commit()
        return {'message': 'Libro creado', 'data': data}
    except:
        return {'message': 'Ocurrio un error inesperado', 'data': None}
    finally:
        cur.close()
        conn.close()

async def actualizar_libro(id_libro: int, libro: Libro):
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(
            """
            UPDATE libro
            SET titulo=%s, anio_publicacion=%s, id_autor=%s, id_categoria=%s
            WHERE id_libro=%s
            RETURNING *
            """,
            (libro.titulo, libro.anio_publicacion, libro.id_autor, libro.id_categoria, id_libro)
        )
        data = cur.fetchone()
        conn.commit()
        return {'message': 'Libro actualizado', 'data': data}
    except:
        return {'message': 'Ocurrio un error inesperado', 'data': None}
    finally:
        cur.close()
        conn.close()

async def listar_libros():
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM libro")
        data = cur.fetchall()
        return {'message': 'Lista de libros', 'data': data}
    except:
        return {'message': 'Ocurrio un error inesperado', 'data': None}
    finally:
        cur.close()
        conn.close()

async def eliminar_libro(id_libro: int):
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(
            "DELETE FROM libro WHERE id_libro=%s RETURNING *",
            (id_libro,)
        )
        data = cur.fetchone()
        conn.commit()
        return {'message': 'Libro eliminado', 'data': data}
    except:
        return {'message': 'Ocurrio un error inesperado', 'data': None}
    finally:
        cur.close()
        conn.close()
