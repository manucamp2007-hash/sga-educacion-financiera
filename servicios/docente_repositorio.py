"""Repositorio de docentes."""

from typing import Optional

from database.conexion import cursor_bd
from modelos.docente import Docente

COLUMNAS = "id, nombre, email, especialidad, titulo"


class DocenteRepositorio:
    """Operaciones de Docente sobre MySQL."""

    def guardar(self, doc: Docente) -> None:
        """Inserta un docente."""
        sql = f"INSERT INTO docentes ({COLUMNAS}) VALUES (%s,%s,%s,%s,%s)"
        datos = (
            doc.get_identificacion(),
            doc.get_nombre(),
            doc.get_email(),
            doc.get_especialidad(),
            doc.get_titulo(),
        )
        with cursor_bd(confirmar=True) as cur:
            cur.execute(sql, datos)

    def buscar_por_id(self, id_doc: str) -> Optional[Docente]:
        """Busca un docente por identificación."""
        with cursor_bd() as cur:
            cur.execute(f"SELECT {COLUMNAS} FROM docentes WHERE id = %s", (id_doc,))
            fila = cur.fetchone()
        return Docente(*fila) if fila else None

    def listar_todos(self) -> list:
        """Devuelve todos los docentes ordenados por nombre."""
        with cursor_bd() as cur:
            cur.execute(f"SELECT {COLUMNAS} FROM docentes ORDER BY nombre")
            filas = cur.fetchall()
        return [Docente(*fila) for fila in filas]
