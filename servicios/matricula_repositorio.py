"""Repositorio de matrículas y sus calificaciones."""

from database.conexion import cursor_bd
from modelos.calificacion import Calificacion
from modelos.matricula import Matricula


class MatriculaRepositorio:
    """CRUD de Matricula (y de las Calificacion que le pertenecen)."""

    def guardar(self, matricula: Matricula) -> None:
        """Inserta la matrícula, guarda su id y también sus calificaciones."""
        sql = "INSERT INTO matriculas (estudiante_id, curso_codigo) VALUES (%s,%s)"
        datos = (
            matricula.get_estudiante().get_identificacion(),
            matricula.get_curso().get_codigo(),
        )
        with cursor_bd(confirmar=True) as cur:
            cur.execute(sql, datos)
            matricula.set_id(cur.lastrowid)
        for calificacion in matricula.get_calificaciones():
            self.agregar_calificacion(matricula.get_id(), calificacion)

    def agregar_calificacion(self, id_matricula: int, calificacion: Calificacion) -> None:
        """Inserta una calificación de una matrícula existente."""
        sql = "INSERT INTO calificaciones (matricula_id, actividad, nota) VALUES (%s,%s,%s)"
        datos = (id_matricula, calificacion.get_actividad(), calificacion.get_nota())
        with cursor_bd(confirmar=True) as cur:
            cur.execute(sql, datos)

    def listar_todos(self, estudiantes, cursos) -> list:
        """Reconstruye las matrículas (estudiantes y cursos: dicts id/código -> objeto)."""
        with cursor_bd() as cur:
            cur.execute("SELECT id, estudiante_id, curso_codigo FROM matriculas ORDER BY id")
            filas = cur.fetchall()
            cur.execute("SELECT matricula_id, actividad, nota FROM calificaciones ORDER BY id")
            notas = cur.fetchall()
        matriculas = {}
        for id_mat, id_est, codigo in filas:
            if id_est in estudiantes and codigo in cursos:
                matriculas[id_mat] = Matricula(estudiantes[id_est], cursos[codigo], id_mat)
        for id_mat, actividad, nota in notas:
            if id_mat in matriculas:
                matriculas[id_mat].agregar_calificacion(actividad, nota)
        return list(matriculas.values())

    def eliminar(self, id_matricula: int) -> None:
        """Elimina una matrícula (sus calificaciones se borran en cascada)."""
        with cursor_bd(confirmar=True) as cur:
            cur.execute("DELETE FROM matriculas WHERE id = %s", (id_matricula,))
