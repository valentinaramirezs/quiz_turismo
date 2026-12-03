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
        if len(opciones) != 4:
            raise ValueError("La pregunta debe tener exactamente 4 opciones.")
        if correcta not in (0, 1, 2, 3):
            raise ValueError("El índice de la respuesta correcta debe estar entre 0 y 3.")

        self.id = id
        self.enunciado = enunciado
        self.opciones = opciones
        self.correcta = correcta

    def es_correcta(self, opcion):
        """True si `opcion` (0 a 3) es la correcta."""
        return opcion == self.correcta


class Partida:
    """Una partida de un jugador: guarda las respuestas y calcula el resultado.

    Idea sugerida: un diccionario {posición de la pregunta: (opción elegida, acierto)}
    para que repetir una respuesta no sume dos veces. El alias se valida con
    validar_alias (lanza ValueError si es inválido).
    """

    def __init__(self, alias, preguntas):
        self.alias = validar_alias(alias)
        if not preguntas:
            raise ValueError("La lista de preguntas no puede estar vacía.")

        self.preguntas = preguntas
        self._indice_actual = 0
        self._respuestas = {}  # {indice: opcion_seleccionada}

    @property
    def pregunta_actual(self):
        if self.terminada:
            return None
        return self.preguntas[self._indice_actual]

    @property
    def numero_actual(self):
        return self._indice_actual + 1

    @property
    def total(self):
        return len(self.preguntas)

    @property
    def ya_respondida(self):
        if self.terminada:
            return False
        return self._indice_actual in self._respuestas

    def responder(self, opcion):
        """Evalúa la pregunta actual una sola vez y devuelve True si acertó.

        Si ya estaba respondida, devuelve el mismo resultado sin cambiar nada.
        ValueError si la partida terminó o la opción no está entre 0 y 3.
        """
        if self.terminada:
            raise ValueError("No se puede responder en una partida terminada.")
        if opcion not in (0, 1, 2, 3):
            raise ValueError("La opción debe estar entre 0 y 3.")

        pregunta = self.pregunta_actual
        if self.ya_respondida:
            opcion_previa = self._respuestas[self._indice_actual]
            return pregunta.es_correcta(opcion_previa)

        self._respuestas[self._indice_actual] = opcion
        return pregunta.es_correcta(opcion)

    def avanzar(self):
        """Pasa a la siguiente pregunta. ValueError si la actual no fue respondida."""
        if self.terminada:
            raise ValueError("La partida ya ha terminado.")
        if not self.ya_respondida:
            raise ValueError("Debes responder la pregunta actual antes de avanzar.")

        self._indice_actual += 1

    @property
    def aciertos(self):
        total_aciertos = 0
        for idx, opcion in self._respuestas.items():
            if self.preguntas[idx].es_correcta(opcion):
                total_aciertos += 1
        return total_aciertos

    @property
    def errores(self):
        return len(self._respuestas) - self.aciertos

    @property
    def puntaje(self):
        return self.aciertos * PUNTOS_POR_ACIERTO

    @property
    def terminada(self):
        """True cuando ya se avanzó más allá de la última pregunta."""
        return self._indice_actual >= len(self.preguntas)