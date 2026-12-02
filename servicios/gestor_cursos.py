"""Servicio GestorCursos: administra cursos y matrículas."""

from modelos.curso import Curso
from modelos.matricula import Matricula


class GestorCursos:
    """Guarda los cursos y las matrículas y aplica las reglas de matrícula."""

    def __init__(self):
        self.__cursos = {}
        self.__matriculas = []

    def registrar_curso(self, curso):
        """Agrega un curso; no permite códigos repetidos."""
        if not isinstance(curso, Curso):
            raise ValueError("Solo se pueden registrar objetos Curso")
        if curso.get_codigo() in self.__cursos:
            raise ValueError("Ya existe un curso con ese código")
        self.__cursos[curso.get_codigo()] = curso

    def buscar_curso(self, codigo):
        """Devuelve el curso o None."""
        return self.__cursos.get(codigo)

    def listar_cursos(self):
        """Devuelve los cursos ordenados por código."""
        return [self.__cursos[c] for c in sorted(self.__cursos)]

    def eliminar_curso(self, codigo):
        """Quita un curso y sus matrículas de la memoria."""
        self.__cursos.pop(codigo, None)
        self.__matriculas = [m for m in self.__matriculas if m.get_curso().get_codigo() != codigo]

    def matriculados_en(self, codigo):
        """Cantidad de estudiantes matriculados en un curso."""
        return sum(1 for m in self.__matriculas if m.get_curso().get_codigo() == codigo)

    def cupos_disponibles(self, curso):
        """Cupos que quedan en el curso."""
        return curso.get_cupo_maximo() - self.matriculados_en(curso.get_codigo())

    def matricular(self, estudiante, codigo_curso):
        """Crea una matrícula validando que el curso exista, haya cupo y no esté repetida."""
        curso = self.buscar_curso(codigo_curso)
        if curso is None:
            raise ValueError("No existe un curso con ese código")
        if self.buscar_matricula(estudiante.get_identificacion(), codigo_curso):
            raise ValueError("El estudiante ya está matriculado en ese curso")
        if self.cupos_disponibles(curso) <= 0:
            raise ValueError("El curso no tiene cupos disponibles")
        matricula = Matricula(estudiante, curso)
        self.__matriculas.append(matricula)
        return matricula

    def cargar_matricula(self, matricula):
        """Agrega una matrícula que ya existía en la base de datos."""
        self.__matriculas.append(matricula)

    def eliminar_matricula(self, matricula):
        """Quita una matrícula de la lista."""
        if matricula in self.__matriculas:
            self.__matriculas.remove(matricula)

    def buscar_matricula(self, id_estudiante, codigo_curso):
        """Devuelve la matrícula del estudiante en el curso o None."""
        for matricula in self.__matriculas:
            mismo_est = matricula.get_estudiante().get_identificacion() == id_estudiante
            if mismo_est and matricula.get_curso().get_codigo() == codigo_curso:
                return matricula
        return None

    def matriculas_de(self, id_estudiante):
        """Lista las matrículas de un estudiante."""
        return [
            m for m in self.__matriculas if m.get_estudiante().get_identificacion() == id_estudiante
        ]

    def listar_matriculas(self):
        """Devuelve una copia de todas las matrículas."""
        return list(self.__matriculas)

    def eliminar_matriculas_de(self, id_estudiante):
        """Quita todas las matrículas de un estudiante."""
        self.__matriculas = [
            m for m in self.__matriculas if m.get_estudiante().get_identificacion() != id_estudiante
        ]

    def registrar_calificacion(self, matricula, actividad, nota):
        """Agrega una nota a la matrícula y recalcula el promedio del estudiante."""
        matricula.agregar_calificacion(actividad, nota)
        self.recalcular_promedio(matricula.get_estudiante())

    def recalcular_promedio(self, estudiante):
        """Promedio general = promedio de las matrículas que ya tienen notas."""
        promedios = [
            m.promedio()
            for m in self.matriculas_de(estudiante.get_identificacion())
            if m.get_calificaciones()
        ]
        estudiante.set_promedio(sum(promedios) / len(promedios) if promedios else 0.0)
