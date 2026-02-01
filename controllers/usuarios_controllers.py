from config.conexion import get_connection
from models.biblioteca_models import Usuario

async def crear_usuario(usuario: Usuario):
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(
            """
            INSERT INTO usuario (nombre, apellido, email, telefono)
            VALUES (%s, %s, %s, %s)
            RETURNING *
            """,
            (usuario.nombre, usuario.apellido, usuario.email, usuario.telefono)
        )
        data = cur.fetchone()
        conn.commit()
        return {'message': 'Usuario creado', 'data': data}
    except Exception as e:
        return {'message': f'Ocurrio un error inesperado {e}', 'data': None}
    finally:
        cur.close()
        conn.close()

async def listar_usuarios():
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM usuario")
        data = cur.fetchall()
        return {'message': 'Lista de usuarios', 'data': data}
    except:
        return {'message': 'Ocurrio un error inesperado', 'data': None}
    finally:
        cur.close()
        conn.close()

async def actualizar_usuario(id_usuario: int, usuario: Usuario):
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(
            """
            UPDATE usuario
            SET nombre=%s, apellido=%s, email=%s, telefono=%s
            WHERE id_usuario=%s
            RETURNING *
            """,
            (usuario.nombre, usuario.apellido, usuario.email, usuario.telefono, id_usuario)
        )
        data = cur.fetchone()
        conn.commit()
        return {'message': 'Usuario actualizado', 'data': data}
    except:
        return {'message': 'Ocurrio un error inesperado', 'data': None}
    finally:
        cur.close()
        conn.close()

async def eliminar_usuario(id_usuario: int):
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(
            "DELETE FROM usuario WHERE id_usuario=%s RETURNING *",
            (id_usuario,)
        )
        data = cur.fetchone()
        conn.commit()
        return {'message': 'Usuario eliminado', 'data': data}
    except Exception as e:
        return {'message': f'Ocurrio un error inesperado {e}', 'data': None}
    finally:
        cur.close()
        conn.close()

