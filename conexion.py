"""
conexion.py
Se encarga de conectarse a MongoDB Atlas y regresar la coleccion "movies"
de la base de datos "sample_mflix".

La cadena de conexion NO se escribe en el codigo: se lee del archivo .env
(variable MONGODB_URI) para no subir la contrasena a GitHub.
"""
import os
from pathlib import Path

from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, ConfigurationError

try:
    from dotenv import load_dotenv
    load_dotenv(Path(__file__).with_name(".env"))
except ImportError:
    pass  # si no esta python-dotenv, se usa la variable de entorno del sistema

_cliente = None  # se reutiliza el mismo cliente (connection pooling)


def obtener_coleccion():
    """Regresa la coleccion movies lista para usarse."""
    global _cliente
    uri = os.environ.get("MONGODB_URI")
    if not uri:
        raise RuntimeError("Falta la variable MONGODB_URI en el archivo .env")

    if _cliente is None:
        try:
            _cliente = MongoClient(uri, serverSelectionTimeoutMS=10000)
            _cliente.admin.command("ping")  # prueba rapida de conexion
        except (ConnectionFailure, ConfigurationError) as error:
            _cliente = None
            raise RuntimeError(f"No se pudo conectar a MongoDB Atlas: {error}")

    return _cliente["sample_mflix"]["movies"]


def cerrar_conexion():
    global _cliente
    if _cliente is not None:
        _cliente.close()
        _cliente = None
