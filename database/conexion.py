"""Conexión centralizada a MySQL. Las credenciales salen de variables de entorno."""

import os
from contextlib import contextmanager

import mysql.connector
from mysql.connector import Error


def obtener_config():
    """Lee la configuración de la BD desde variables de entorno (sin claves en el código)."""
    return {
        "host": os.getenv("SGA_DB_HOST", "localhost"),
        "user": os.getenv("SGA_DB_USER", "root"),
        "password": os.getenv("SGA_DB_PASSWORD", ""),
        "database": os.getenv("SGA_DB_NAME", "sga_universidad"),
        "charset": "utf8mb4",
    }


def obtener_conexion():
    """Abre una conexión nueva o lanza ConnectionError con un mensaje claro."""
    try:
        return mysql.connector.connect(**obtener_config())
    except Error as error:
        raise ConnectionError(f"No se pudo conectar a MySQL: {error}") from error


@contextmanager
def cursor_bd(confirmar=False):
    """Entrega un cursor y cierra todo al terminar; hace commit si confirmar=True."""
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    try:
        yield cursor
        if confirmar:
            conexion.commit()
    except Error:
        conexion.rollback()
        raise
    finally:
        cursor.close()
        conexion.close()
