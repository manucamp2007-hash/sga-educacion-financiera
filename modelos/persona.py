"""Clase base abstracta Persona (abstracción y encapsulamiento)."""

from abc import ABC, abstractmethod

from modelos.validaciones import validar_email, validar_texto


class Persona(ABC):
    """Representa a cualquier miembro del sistema sin ser Estudiante ni Docente."""

    def __init__(self, identificacion, nombre, email):
        self.__identificacion = None
        self.__nombre = None
        self.__email = None
        self.set_identificacion(identificacion)
        self.set_nombre(nombre)
        self.set_email(email)

    def get_identificacion(self):
        """Devuelve la identificación."""
        return self.__identificacion

    def set_identificacion(self, identificacion):
        """Cambia la identificación validando que no esté vacía."""
        self.__identificacion = validar_texto(identificacion, "La identificación")

    def get_nombre(self):
        """Devuelve el nombre."""
        return self.__nombre

    def set_nombre(self, nombre):
        """Cambia el nombre validando que no esté vacío."""
        self.__nombre = validar_texto(nombre, "El nombre")

    def get_email(self):
        """Devuelve el email."""
        return self.__email

    def set_email(self, email):
        """Cambia el email validando su formato."""
        self.__email = validar_email(email)

    @abstractmethod
    def get_rol(self):
        """Cada subclase indica su rol (obliga a que Persona sea abstracta)."""

    def mostrar_info(self):
        """Información básica; las subclases la amplían (polimorfismo)."""
        return (
            f"[{self.get_rol()}] ID: {self.__identificacion} | "
            f"Nombre: {self.__nombre} | Email: {self.__email}"
        )
