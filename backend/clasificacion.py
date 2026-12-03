"""Ordenamiento de la clasificación (responsable: Kevin). Función pura: sin archivos."""


def mejores_partidas(partidas, cantidad=5):
    """Devuelve las `cantidad` mejores partidas, o todas si hay menos (RF6).

    Orden: mayor puntaje primero; en empate, la registrada antes.
    No modifica la lista recibida.
    """
    ordenadas = sorted(partidas, key=lambda p: (-p["puntaje"], p["partida"]))
    return ordenadas[:cantidad]
