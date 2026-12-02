"""Clase Certificado: constancia de un curso de educación financiera aprobado."""

from datetime import date


class Certificado:
    """Se genera a partir de una matrícula aprobada (no se guarda en la BD)."""

    def __init__(self, matricula):
        self.__matricula = matricula
        self.__fecha = date.today()

    def get_fecha(self):
        """Devuelve la fecha de emisión."""
        return self.__fecha

    def get_matricula(self):
        """Devuelve la matrícula que originó el certificado."""
        return self.__matricula

    def generar_texto(self):
        """Devuelve el texto del certificado."""
        estudiante = self.__matricula.get_estudiante()
        curso = self.__matricula.get_curso()
        return (
            f"CERTIFICADO: {estudiante.get_nombre()} (ID {estudiante.get_identificacion()}) "
            f"aprobó el curso '{curso.get_nombre()}' con promedio "
            f"{self.__matricula.promedio():.2f}. Fecha: {self.__fecha.isoformat()}"
        )
