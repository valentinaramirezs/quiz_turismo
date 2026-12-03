import json
from pathlib import Path

from backend.modelo import Pregunta


def cargar_preguntas(ruta):
    """Lee el JSON de preguntas y devuelve una lista de objetos Pregunta.

    Si el archivo no existe o es inválido, la excepción sube
    y la ventana principal muestra el problema.
    """
    datos = json.loads(Path(ruta).read_text(encoding="utf-8"))
    return [
        Pregunta(
            d["id"],
            d["enunciado"],
            d["opciones"],
            d["correcta"],
            d.get("imagen")  # <--- Este es el dato nuevo para cargar la imagen
        )
        for d in datos
    ]