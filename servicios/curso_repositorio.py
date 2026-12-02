"""Repositorio de cursos."""

from database.conexion import cursor_bd
from modelos.curso import Curso
from modelos.tema_financiero import TemaFinanciero

COLUMNAS = "codigo, nombre, creditos, cupo_maximo, docente_id, tema"


def _a_curso(fila, docentes):
    """Convierte una fila de la BD en un objeto Curso (docentes: dict id -> Docente)."""
    codigo, nombre, creditos, cupo, docente_id, tema = fila
    curso = Curso(codigo, nombre, creditos, cupo)
    if tema:
        curso.set_tema(TemaFinanciero.desde_nombre(tema))
    if docente_id in docentes:
        curso.asignar_docente(docentes[docente_id])
    return curso


class CursoRepositorio:
    """CRUD de Curso sobre MySQL."""

    def guardar(self, curso: Curso) -> None:
        """Inserta el curso o lo actualiza si el código ya existe."""
        sql = (
            f"INSERT INTO cursos ({COLUMNAS}) VALUES (%s,%s,%s,%s,%s,%s) "
            "ON DUPLICATE KEY UPDATE nombre=VALUES(nombre), creditos=VALUES(creditos), "
            "cupo_maximo=VALUES(cupo_maximo), docente_id=VALUES(docente_id), "
            "tema=VALUES(tema)"
        )
        docente = curso.get_docente()
        tema = curso.get_tema()
        datos = (
            curso.get_codigo(),
            curso.get_nombre(),
            curso.get_creditos(),
            curso.get_cupo_maximo(),
            docente.get_identificacion() if docente else None,
            tema.get_nombre() if tema else None,
        )
        with cursor_bd(confirmar=True) as cur:
            cur.execute(sql, datos)

    def buscar_por_codigo(self, codigo, docentes):
        """Busca un curso por código o devuelve None."""
        with cursor_bd() as cur:
            cur.execute(f"SELECT {COLUMNAS} FROM cursos WHERE codigo = %s", (codigo,))
            fila = cur.fetchone()
        return _a_curso(fila, docentes) if fila else None

    def listar_todos(self, docentes) -> list:
        """Devuelve todos los cursos ordenados por código."""
        with cursor_bd() as cur:
            cur.execute(f"SELECT {COLUMNAS} FROM cursos ORDER BY codigo")
            filas = cur.fetchall()
        return [_a_curso(fila, docentes) for fila in filas]

    def eliminar(self, codigo: str) -> None:
        """Elimina un curso y sus matrículas."""
        with cursor_bd(confirmar=True) as cur:
            cur.execute("DELETE FROM matriculas WHERE curso_codigo = %s", (codigo,))
            cur.execute("DELETE FROM cursos WHERE codigo = %s", (codigo,))
