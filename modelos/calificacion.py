"""Clase Calificacion: nota de una actividad (parte de una Matricula)."""

from decimal import Decimal

from modelos.validaciones import validar_texto


class Calificacion:
    """Nombre de actividad + nota entre 0.0 y 5.0."""

    NOTA_MINIMA = 0.0
    NOTA_MAXIMA = 5.0

    def __init__(self, actividad, nota):
        self.__actividad = None
        self.__nota = 0.0
        self.set_actividad(actividad)
        self.set_nota(nota)

    def get_actividad(self):
        """Devuelve el nombre de la actividad."""
        return self.__actividad

    def set_actividad(self, actividad):
        """Cambia la actividad validando que no esté vacía."""
        self.__actividad = validar_texto(actividad, "La actividad")

    def get_nota(self):
        """Devuelve la nota."""
        return self.__nota

    def set_nota(self, nota):
        """Cambia la nota; lanza ValueError si no es un número entre 0.0 y 5.0."""
        if isinstance(nota, bool) or not isinstance(nota, (int, float, Decimal)):
            raise ValueError("La nota debe ser un número")
        valor = float(nota)
        if not self.NOTA_MINIMA <= valor <= self.NOTA_MAXIMA:
            raise ValueError(f"La nota debe estar entre {self.NOTA_MINIMA} y {self.NOTA_MAXIMA}")
        self.__nota = valor
