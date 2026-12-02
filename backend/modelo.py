"""Lógica del juego (responsable: Valentina). Sin interfaz y sin archivos.

Las pantallas del frontend dependen de este contrato, así que respeten los nombres:

Partida(alias, preguntas)
    .alias, .preguntas
    .pregunta_actual   -> Pregunta o None si ya terminó
    .numero_actual     -> posición de la pregunta actual empezando en 1 (para "Pregunta 3 de 10")
    .total             -> cantidad de preguntas
    .ya_respondida     -> True si la pregunta actual ya fue evaluada
    .responder(opcion) -> True/False (acierto). Evalúa cada pregunta UNA sola vez (RF3)
    .avanzar()         -> pasa a la siguiente; ValueError si la actual no se ha respondido
    .aciertos, .errores, .puntaje (10 por acierto), .terminada
"""
from backend.alias import validar_alias

PUNTOS_POR_ACIERTO = 10


class Pregunta:
    """Enunciado, cuatro opciones y la posición (0 a 3) de la única correcta.

    Atributos: id, enunciado, opciones (lista), correcta.
    Lanza ValueError si no hay exactamente 4 opciones o si `correcta` no está en 0..3.
    """

    def __init__(self, id, enunciado, opciones, correcta):
        raise NotImplementedError("TODO (Valentina): constructor de Pregunta")

    def es_correcta(self, opcion):
        """True si `opcion` (0 a 3) es la correcta."""
        raise NotImplementedError("TODO (Valentina)")


class Partida:
    """Una partida de un jugador: guarda las respuestas y calcula el resultado.

    Idea sugerida: un diccionario {posición de la pregunta: (opción elegida, acierto)}
    para que repetir una respuesta no sume dos veces. El alias se valida con
    validar_alias (lanza ValueError si es inválido).
    """

    def __init__(self, alias, preguntas):
        raise NotImplementedError("TODO (Valentina): constructor de Partida")

    @property
    def pregunta_actual(self):
        raise NotImplementedError("TODO (Valentina)")

    @property
    def numero_actual(self):
        raise NotImplementedError("TODO (Valentina)")

    @property
    def total(self):
        raise NotImplementedError("TODO (Valentina)")

    @property
    def ya_respondida(self):
        raise NotImplementedError("TODO (Valentina)")

    def responder(self, opcion):
        """Evalúa la pregunta actual una sola vez y devuelve True si acertó.

        Si ya estaba respondida, devuelve el mismo resultado sin cambiar nada.
        ValueError si la partida terminó o la opción no está entre 0 y 3.
        """
        raise NotImplementedError("TODO (Valentina)")

    def avanzar(self):
        """Pasa a la siguiente pregunta. ValueError si la actual no fue respondida."""
        raise NotImplementedError("TODO (Valentina)")

    @property
    def aciertos(self):
        raise NotImplementedError("TODO (Valentina)")

    @property
    def errores(self):
        raise NotImplementedError("TODO (Valentina)")

    @property
    def puntaje(self):
        raise NotImplementedError("TODO (Valentina)")

    @property
    def terminada(self):
        """True cuando ya se avanzó más allá de la última pregunta."""
        raise NotImplementedError("TODO (Valentina)")
