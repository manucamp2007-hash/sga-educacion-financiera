"""Clase Curso: curso de educación financiera (asociación con Docente)."""

from modelos.docente import Docente
from modelos.tema_financiero import TemaFinanciero
from modelos.validaciones import validar_entero_positivo, validar_texto


class Curso:
    """Código, nombre, créditos, cupo máximo, docente y tema."""

    def __init__(self, codigo, nombre, creditos=3, cupo_maximo=30):
        self.__codigo = None
        self.__nombre = None
        self.__creditos = 3
        self.__cupo_maximo = 30
        self.__docente = None  # asociación: puede o no tener docente
        self.__tema = None
        self.set_codigo(codigo)
        self.set_nombre(nombre)
        self.set_creditos(creditos)
        self.set_cupo_maximo(cupo_maximo)

    def get_codigo(self):
        """Devuelve el código del curso."""
        return self.__codigo

    def set_codigo(self, codigo):
        """Cambia el código validando que no esté vacío."""
        self.__codigo = validar_texto(codigo, "El código del curso")

    def get_nombre(self):
        """Devuelve el nombre del curso."""
        return self.__nombre

    def set_nombre(self, nombre):
        """Cambia el nombre validando que no esté vacío."""
        self.__nombre = validar_texto(nombre, "El nombre del curso")

    def get_creditos(self):
        """Devuelve los créditos."""
        return self.__creditos

    def set_creditos(self, creditos):
        """Cambia los créditos (entero mayor que 0)."""
        self.__creditos = validar_entero_positivo(creditos, "Los créditos")

    def get_cupo_maximo(self):
        """Devuelve el cupo máximo."""
        return self.__cupo_maximo

    def set_cupo_maximo(self, cupo_maximo):
        """Cambia el cupo máximo (entero mayor que 0)."""
        self.__cupo_maximo = validar_entero_positivo(cupo_maximo, "El cupo máximo")

    def get_docente(self):
        """Devuelve el docente asignado o None."""
        return self.__docente

    def asignar_docente(self, docente):
        """Asocia un docente al curso y actualiza la lista de cursos del docente."""
        if not isinstance(docente, Docente):
            raise ValueError("Debe asignar un objeto Docente")
        if self.__docente is not None:
            self.__docente.quitar_curso(self)
        self.__docente = docente
        docente.agregar_curso(self)

    def get_tema(self):
        """Devuelve el tema financiero o None."""
        return self.__tema

    def set_tema(self, tema):
        """Asigna el tema financiero del curso."""
        if not isinstance(tema, TemaFinanciero):
            raise ValueError("Debe asignar un objeto TemaFinanciero")
        self.__tema = tema

    def resumen(self):
        """Texto con los datos principales del curso."""
        docente = self.__docente.get_nombre() if self.__docente else "Sin docente"
        tema = self.__tema.get_nombre() if self.__tema else "Sin tema"
        return (
            f"{self.__codigo} - {self.__nombre} | Tema: {tema} | "
            f"Créditos: {self.__creditos} | Cupo: {self.__cupo_maximo} | "
            f"Docente: {docente}"
        )
