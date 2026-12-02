"""Clase TemaFinanciero: área de la educación financiera que trata un curso."""

from modelos.validaciones import validar_texto

TEMAS_PREDEFINIDOS = {
    "Presupuesto": "Organizar ingresos y gastos personales.",
    "Ahorro": "Crear el hábito de ahorrar y entender el interés.",
    "Crédito y deudas": "Usar el crédito con responsabilidad y evitar el sobreendeudamiento.",
    "Inversión": "Conceptos básicos de inversión, riesgo y rentabilidad.",
    "Seguros": "Proteger el patrimonio frente a imprevistos.",
    "Seguridad y fraude": "Reconocer fraudes y proteger los datos financieros.",
}


class TemaFinanciero:
    """Tema de educación financiera con nombre y descripción."""

    def __init__(self, nombre, descripcion=""):
        self.__nombre = None
        self.__descripcion = ""
        self.set_nombre(nombre)
        self.set_descripcion(descripcion)

    @classmethod
    def desde_nombre(cls, nombre):
        """Crea un tema usando la descripción del catálogo si existe."""
        return cls(nombre, TEMAS_PREDEFINIDOS.get(nombre, ""))

    def get_nombre(self):
        """Devuelve el nombre del tema."""
        return self.__nombre

    def set_nombre(self, nombre):
        """Cambia el nombre validando que no esté vacío."""
        self.__nombre = validar_texto(nombre, "El nombre del tema")

    def get_descripcion(self):
        """Devuelve la descripción del tema."""
        return self.__descripcion

    def set_descripcion(self, descripcion):
        """Cambia la descripción (puede quedar vacía)."""
        self.__descripcion = descripcion.strip() if isinstance(descripcion, str) else ""
