"""Ordenamiento de la clasificación (responsable: Kevin). Función pura: sin archivos."""


def mejores_partidas(partidas, cantidad=5):
    """Devuelve las `cantidad` mejores partidas, o todas si hay menos (RF6).

    `partidas` es la lista de registros del historial (diccionarios con las claves
    "partida", "alias", "aciertos" y "puntaje").
    Orden: mayor puntaje primero; en empate, la partida registrada antes (menor "partida").
    Un mismo alias puede aparecer varias veces. No debe modificar la lista recibida.
    """
    raise NotImplementedError("TODO (Kevin): mejores_partidas")
