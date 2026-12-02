"""Servicio GestorEstudiantes (agregación: agrupa estudiantes que existen sin él)."""

from modelos.estudiante import Estudiante


class GestorEstudiantes:
    """Administra la lista de estudiantes en memoria."""

    def __init__(self):
        self.__estudiantes = []  # agrega objetos Estudiante

    def registrar(self, estudiante):
        """Agrega un estudiante; no permite identificaciones repetidas."""
        if not isinstance(estudiante, Estudiante):
            raise ValueError("Solo se pueden registrar objetos Estudiante")
        if self.buscar_por_id(estudiante.get_identificacion()):
            raise ValueError("Ya existe un estudiante con esa identificación")
        self.__estudiantes.append(estudiante)

    def buscar_por_id(self, identificacion):
        """Devuelve el estudiante o None si no existe."""
        for estudiante in self.__estudiantes:
            if estudiante.get_identificacion() == identificacion:
                return estudiante
        return None

    def listar(self):
        """Devuelve una copia de la lista ordenada por nombre."""
        return sorted(self.__estudiantes, key=lambda e: e.get_nombre().lower())

    def eliminar(self, identificacion):
        """Quita un estudiante; lanza ValueError si no existe."""
        estudiante = self.buscar_por_id(identificacion)
        if estudiante is None:
            raise ValueError("No existe un estudiante con esa identificación")
        self.__estudiantes.remove(estudiante)
