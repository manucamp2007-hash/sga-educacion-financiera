"""Funciones de validación reutilizadas por todos los modelos."""

import re

PATRON_EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def validar_texto(valor, campo):
    """Devuelve el texto sin espacios sobrantes o lanza ValueError si está vacío."""
    if not isinstance(valor, str) or not valor.strip():
        raise ValueError(f"{campo} no puede estar vacío")
    return valor.strip()


def validar_email(valor):
    """Valida que el email tenga un formato básico correcto."""
    texto = validar_texto(valor, "El email")
    if not PATRON_EMAIL.match(texto):
        raise ValueError("El email no tiene un formato válido")
    return texto


def validar_entero_positivo(valor, campo):
    """Valida que el valor sea un entero mayor que cero."""
    if isinstance(valor, bool) or not isinstance(valor, int) or valor <= 0:
        raise ValueError(f"{campo} debe ser un entero mayor que 0")
    return valor
