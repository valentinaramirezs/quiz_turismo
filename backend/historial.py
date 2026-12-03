"""Historial de partidas en JSON (responsable: Karol). Sin interfaz.

Formato del archivo: una lista de registros
    [{"partida": 1, "alias": "Luna", "aciertos": 7, "puntaje": 70}, ...]
"""
import json
from tempfile import NamedTemporaryFile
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
        try:
            contenido = self.ruta.read_text(encoding="utf-8")
        except FileNotFoundError:
            return []
        except (OSError, UnicodeError) as error:
            raise HistorialError(f"No se pudo leer el historial: {error}") from error

        try:
            partidas = json.loads(contenido)
        except json.JSONDecodeError as error:
            raise HistorialError(f"El archivo del historial no contiene JSON válido: {error}") from error

        if not isinstance(partidas, list):
            raise HistorialError("El historial debe ser una lista de partidas.")

        claves_requeridas = {"partida", "alias", "aciertos", "puntaje"}
        for indice, registro in enumerate(partidas, start=1):
            if not isinstance(registro, dict) or not claves_requeridas.issubset(registro):
                raise HistorialError(f"El registro {indice} del historial tiene un formato inválido.")
            if (
                not isinstance(registro["partida"], int)
                or isinstance(registro["partida"], bool)
                or registro["partida"] < 1
                or not isinstance(registro["alias"], str)
                or not registro["alias"].strip()
                or not isinstance(registro["aciertos"], int)
                or isinstance(registro["aciertos"], bool)
                or registro["aciertos"] < 0
                or not isinstance(registro["puntaje"], int)
                or isinstance(registro["puntaje"], bool)
                or registro["puntaje"] < 0
            ):
                raise HistorialError(f"El registro {indice} del historial tiene datos inválidos.")

        return partidas

    def guardar_partida(self, alias, aciertos, puntaje):
        """Agrega UNA partida terminada y devuelve su número consecutivo.

        - El consecutivo continúa después del mayor número ya guardado (empieza en 1).
        - Si el historial existente no se puede leer, lanza HistorialError SIN tocar el archivo
          (nunca reemplazar un historial real por uno vacío, RF5 y prueba P7).
        - Crea la carpeta si no existe.
        """
        partidas = self.cargar()
        if (
            not isinstance(alias, str)
            or not alias.strip()
            or not isinstance(aciertos, int)
            or isinstance(aciertos, bool)
            or aciertos < 0
            or not isinstance(puntaje, int)
            or isinstance(puntaje, bool)
            or puntaje < 0
        ):
            raise HistorialError("Los datos de la partida no son válidos.")

        numero = max((registro["partida"] for registro in partidas), default=0) + 1
        partidas.append({
            "partida": numero,
            "alias": alias,
            "aciertos": aciertos,
            "puntaje": puntaje,
        })

        archivo_temporal = None
        try:
            self.ruta.parent.mkdir(parents=True, exist_ok=True)
            with NamedTemporaryFile(
                mode="w",
                encoding="utf-8",
                dir=self.ruta.parent,
                prefix=f".{self.ruta.name}.",
                suffix=".tmp",
                delete=False,
            ) as archivo:
                archivo_temporal = Path(archivo.name)
                json.dump(partidas, archivo, ensure_ascii=False, indent=2)
                archivo.write("\n")
            archivo_temporal.replace(self.ruta)
        except OSError as error:
            raise HistorialError(f"No se pudo guardar el historial: {error}") from error
        finally:
            if archivo_temporal is not None:
                try:
                    archivo_temporal.unlink()
                except FileNotFoundError:
                    pass
                except OSError:
                    pass

        return numero
