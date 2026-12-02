"""Historial de partidas en JSON (responsable: Karol). Sin interfaz.

Formato del archivo: una lista de registros
    [{"partida": 1, "alias": "Luna", "aciertos": 7, "puntaje": 70}, ...]
"""
from pathlib import Path


class HistorialError(Exception):
    """El historial no se pudo leer o guardar (la interfaz muestra el mensaje)."""


class Historial:
    def __init__(self, ruta):
        self.ruta = Path(ruta)

    def cargar(self):
        """Devuelve la lista de partidas guardadas.

        - Si el archivo no existe: lista vacía (no es un error).
        - Si no se puede leer, no es JSON válido o no tiene el formato esperado:
          lanza HistorialError con un mensaje comprensible.
        """
        raise NotImplementedError("TODO (Karol): cargar")

    def guardar_partida(self, alias, aciertos, puntaje):
        """Agrega UNA partida terminada y devuelve su número consecutivo.

        - El consecutivo continúa después del mayor número ya guardado (empieza en 1).
        - Si el historial existente no se puede leer, lanza HistorialError SIN tocar el archivo
          (nunca reemplazar un historial real por uno vacío, RF5 y prueba P7).
        - Crea la carpeta si no existe.
        """
        raise NotImplementedError("TODO (Karol): guardar_partida")
