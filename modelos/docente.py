"""Clase Docente: educador financiero que dicta cursos."""

from modelos.persona import Persona
from modelos.validaciones import validar_texto


class Docente(Persona):
    """Extiende Persona con especialidad, título y la lista de cursos que dicta."""

    def __init__(self, identificacion, nombre, email, especialidad, titulo=""):
        super().__init__(identificacion, nombre, email)
        self.__especialidad = None
        self.__titulo = ""
        self.__cursos = []  # 1 docente -> muchos cursos
        self.set_especialidad(especialidad)
        self.set_titulo(titulo)

    def get_especialidad(self):
        """Devuelve la especialidad."""
        return self.__especialidad

    def set_especialidad(self, especialidad):
        """Cambia la especialidad validando que no esté vacía."""
        self.__especialidad = validar_texto(especialidad, "La especialidad")

    def get_titulo(self):
        """Devuelve el título profesional."""
        return self.__titulo

    def set_titulo(self, titulo):
        """Cambia el título (puede quedar vacío)."""
        self.__titulo = titulo.strip() if isinstance(titulo, str) else ""

    def get_cursos(self):
        """Devuelve una copia de la lista de cursos que dicta."""
        return list(self.__cursos)

    def agregar_curso(self, curso):
        """Agrega un curso a la lista si todavía no estaba."""
        if curso not in self.__cursos:
            self.__cursos.append(curso)

    def quitar_curso(self, curso):
        """Quita un curso de la lista si estaba."""
        if curso in self.__cursos:
            self.__cursos.remove(curso)

    def get_rol(self):
        """Rol de la persona en el sistema."""
        return "Docente"

    def mostrar_info(self):
        """Información del docente (polimorfismo)."""
        return (
            f"{super().mostrar_info()} | Especialidad: {self.__especialidad} | "
            f"Título: {self.__titulo or 'N/D'} | Cursos que dicta: {len(self.__cursos)}"
        )
