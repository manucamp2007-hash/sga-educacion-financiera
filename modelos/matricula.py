"""Clase Matricula: vincula Estudiante y Curso (composición con Calificacion)."""

from modelos.calificacion import Calificacion
from modelos.certificado import Certificado
from modelos.curso import Curso
from modelos.estudiante import Estudiante


class Matricula:
    """Une un estudiante con un curso y es dueña de sus calificaciones."""

    NOTA_APROBATORIA = 3.0

    def __init__(self, estudiante, curso, id_matricula=None):
        if not isinstance(estudiante, Estudiante):
            raise ValueError("La matrícula necesita un objeto Estudiante")
        if not isinstance(curso, Curso):
            raise ValueError("La matrícula necesita un objeto Curso")
        self.__id = id_matricula
        self.__estudiante = estudiante
        self.__curso = curso
        self.__calificaciones = []  # composición: nacen y mueren con la matrícula

    def get_id(self):
        """Devuelve el id asignado por la base de datos (None si no se guardó)."""
        return self.__id

    def set_id(self, id_matricula):
        """Guarda el id que asignó la base de datos."""
        self.__id = id_matricula

    def get_estudiante(self):
        """Devuelve el estudiante matriculado."""
        return self.__estudiante

    def get_curso(self):
        """Devuelve el curso."""
        return self.__curso

    def get_calificaciones(self):
        """Devuelve una copia de la lista de calificaciones."""
        return list(self.__calificaciones)

    def agregar_calificacion(self, actividad, nota):
        """Crea la Calificacion dentro de la matrícula (composición)."""
        calificacion = Calificacion(actividad, nota)
        self.__calificaciones.append(calificacion)
        return calificacion

    def promedio(self):
        """Promedio de las notas (0.0 si todavía no hay calificaciones)."""
        if not self.__calificaciones:
            return 0.0
        total = sum(c.get_nota() for c in self.__calificaciones)
        return round(total / len(self.__calificaciones), 2)

    def estado(self):
        """Devuelve 'Sin notas', 'Aprobado' o 'Reprobado'."""
        if not self.__calificaciones:
            return "Sin notas"
        return "Aprobado" if self.promedio() >= self.NOTA_APROBATORIA else "Reprobado"

    def emitir_certificado(self):
        """Genera un Certificado si el estudiante aprobó el curso."""
        if self.estado() != "Aprobado":
            raise ValueError("Solo se emite certificado a matrículas aprobadas")
        return Certificado(self)
