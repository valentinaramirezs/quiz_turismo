"""Pantalla de JUEGO (responsable: Valentina).

Qué debe tener (RF2 y RF3), usando app.partida:
  - "Pregunta N de 10" (partida.numero_actual y partida.total) y el alias del jugador.
  - El enunciado de partida.pregunta_actual y cuatro opciones (Radiobutton) para elegir una.
  - Botón "Confirmar". Sin selección: mensaje "Selecciona una opción antes de confirmar." y no avanza.
  - Al confirmar: partida.responder(opcion); bloquear las opciones; mostrar si acertó
    (en verde) o falló (en rojo, indicando cuál era la correcta).
  - El mismo botón pasa a "Siguiente" (o "Ver resultado" en la última): partida.avanzar() y,
    si partida.terminada -> app.ir_resultado(); si no -> app.ir_juego().
  - Teclado: teclas 1 a 4 eligen opción y Enter confirma/continúa (app.bind).
"""
from tkinter import ttk


class PantallaJuego(ttk.Frame):
    def __init__(self, padre, app):
        super().__init__(padre)
        self.app = app
        # TODO (Valentina): construir la pantalla descrita arriba
        ttk.Label(self, text="TODO: pantalla de juego (Valentina)").pack()
