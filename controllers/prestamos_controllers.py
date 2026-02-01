from config.conexion import get_connection
from models.biblioteca_models import Prestamo, PrestamoDetalle
from datetime import date


async def crear_prestamo(prestamo: Prestamo):
    try:
        conn = get_connection()
        cur = conn.cursor()

        cur.execute(
            """
            INSERT INTO prestamo (fecha_prestamo, id_usuario)
            VALUES (%s, %s)
            RETURNING id_prestamo
            """,
            (prestamo.fecha_prestamo, prestamo.id_usuario)
        )
        id_prestamo = cur.fetchone()[0]

        for libro in prestamo.libros:
            cur.execute(
                """
                INSERT INTO detalle_prestamo (id_prestamo, id_libro)
                VALUES (%s, %s)
                """,
                (id_prestamo, libro.id_libro)
            )

        conn.commit()
        return {'message': 'Préstamo creado', 'id_prestamo': id_prestamo}
    except Exception as e:
        return {'message': f'Ocurrió un error: {e}'}
    finally:
        cur.close()
        conn.close()


async def listar_prestamos():
    try:
        conn = get_connection()
        cur = conn.cursor()

        cur.execute(
            """
            SELECT p.id_prestamo, p.fecha_prestamo, p.fecha_devolucion,
                   u.id_usuario, u.nombre, u.apellido
            FROM prestamo p
            JOIN usuario u ON p.id_usuario = u.id_usuario
            ORDER BY p.fecha_prestamo DESC
            """
        )
        prestamos = cur.fetchall()
        resultado = []

        for p in prestamos:
            id_prestamo = p[0]
            cur.execute(
                """
                SELECT l.id_libro, l.titulo
                FROM detalle_prestamo dp
                JOIN libro l ON dp.id_libro = l.id_libro
                WHERE dp.id_prestamo = %s
                """,
                (id_prestamo,)
            )
            libros = cur.fetchall()
            resultado.append({
                'id_prestamo': id_prestamo,
                'fecha_prestamo': p[1],
                'fecha_devolucion': p[2],
                'usuario': {'id_usuario': p[3], 'nombre': p[4], 'apellido': p[5]},
                'libros': [{'id_libro': l[0], 'titulo': l[1]} for l in libros]
            })

        return {'message': 'Préstamos obtenidos', 'data': resultado}

    except Exception as e:
        return {'message': f'Ocurrió un error: {e}', 'data': None}
    finally:
        cur.close()
        conn.close()

async def devolver_libro(id_prestamo: int):
    try:
        conn = get_connection()
        cur = conn.cursor()       
        hoy = date.today()
        cur.execute(
            """
            UPDATE prestamo
            SET fecha_devolucion = %s
            WHERE id_prestamo = %s
            RETURNING *
            """,
            (hoy, id_prestamo)
        )
        data = cur.fetchone()
        if not data:
            return {'message': 'Préstamo no encontrado', 'data': None}
        
        conn.commit()
        return {'message': 'Devolución registrada automáticamente', 'data': data}

    except Exception as e:
        return {'message': f'Ocurrió un error: {e}', 'data': None}
    finally:
        cur.close()
        conn.close()
