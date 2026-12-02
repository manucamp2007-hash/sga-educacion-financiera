"""Repositorio de estudiantes: la única clase que conoce el SQL de esta tabla."""

from typing import Optional

from database.conexion import cursor_bd
from modelos.estudiante import Estudiante

COLUMNAS = "id, nombre, email, codigo, programa"


class EstudianteRepositorio:
    """CRUD de Estudiante sobre MySQL."""

    def guardar(self, est: Estudiante) -> None:
        """Inserta un estudiante."""
        sql = f"INSERT INTO estudiantes ({COLUMNAS}) VALUES (%s,%s,%s,%s,%s)"
        datos = (
            est.get_identificacion(),
            est.get_nombre(),
            est.get_email(),
            est.get_codigo(),
            est.get_programa(),
        )
        with cursor_bd(confirmar=True) as cur:
            cur.execute(sql, datos)

    def buscar_por_id(self, id_est: str) -> Optional[Estudiante]:
        """Busca un estudiante por su identificación."""
        with cursor_bd() as cur:
            cur.execute(f"SELECT {COLUMNAS} FROM estudiantes WHERE id = %s", (id_est,))
            fila = cur.fetchone()
        return Estudiante(*fila) if fila else None

    def listar_todos(self) -> list:
        """Devuelve todos los estudiantes ordenados por nombre."""
        with cursor_bd() as cur:
            cur.execute(f"SELECT {COLUMNAS} FROM estudiantes ORDER BY nombre")
            filas = cur.fetchall()
        return [Estudiante(*fila) for fila in filas]

    def eliminar(self, id_est: str) -> None:
        """Elimina un estudiante y sus matrículas (las notas se borran en cascada)."""
        with cursor_bd(confirmar=True) as cur:
            cur.execute("DELETE FROM matriculas WHERE estudiante_id = %s", (id_est,))
            cur.execute("DELETE FROM estudiantes WHERE id = %s", (id_est,))
