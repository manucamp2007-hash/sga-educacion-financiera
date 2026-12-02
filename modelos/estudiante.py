"""Clase Estudiante: persona que aprende educación financiera."""

from modelos.persona import Persona
from modelos.validaciones import validar_texto


class Estudiante(Persona):
    """Extiende Persona con código, programa y promedio."""

    def __init__(self, identificacion, nombre, email, codigo, programa=""):
        super().__init__(identificacion, nombre, email)
        self.__codigo = None
        self.__programa = ""
        self.__promedio = 0.0
        self.set_codigo(codigo)
        self.set_programa(programa)

    def get_codigo(self):
        """Devuelve el código del estudiante."""
        return self.__codigo

    def set_codigo(self, codigo):
        """Cambia el código validando que no esté vacío."""
        self.__codigo = validar_texto(codigo, "El código")

    def get_programa(self):
        """Devuelve el programa o colegio de procedencia."""
        return self.__programa

    def set_programa(self, programa):
        """Cambia el programa (puede quedar vacío)."""
        self.__programa = programa.strip() if isinstance(programa, str) else ""

    def get_promedio(self):
        """Devuelve el promedio general."""
        return self.__promedio

    def set_promedio(self, promedio):
        """Cambia el promedio validando que esté entre 0.0 y 5.0."""
        if isinstance(promedio, bool) or not 0.0 <= float(promedio) <= 5.0:
            raise ValueError("El promedio debe estar entre 0.0 y 5.0")
        self.__promedio = round(float(promedio), 2)

    def get_rol(self):
        """Rol de la persona en el sistema."""
        return "Estudiante"

    def mostrar_info(self):
        """Información del estudiante (polimorfismo)."""
        return (
            f"{super().mostrar_info()} | Código: {self.__codigo} | "
            f"Programa: {self.__programa or 'N/D'} | "
            f"Promedio: {self.__promedio:.2f}"
        )
