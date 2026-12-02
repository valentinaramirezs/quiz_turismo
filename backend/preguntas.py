"""Carga del banco de preguntas (responsable: Kevin). Sin interfaz."""


def cargar_preguntas(ruta):
    """Lee `datos/preguntas.json` y devuelve una lista de objetos Pregunta (backend.modelo).

    Cada elemento del JSON tiene: id, enunciado, opciones (4) y correcta (0 a 3).
    Si el archivo no existe o el contenido es inválido, deja que la excepción suba
    (OSError, ValueError o KeyError): la ventana principal muestra el problema.
    """
    raise NotImplementedError("TODO (Kevin): cargar_preguntas")
