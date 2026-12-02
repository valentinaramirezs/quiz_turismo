"""Pantalla de RESULTADO (responsable: Karol).

Qué debe tener (RF4, RF5 y RF7), usando app.partida y app.historial:
  - Aciertos, errores y puntaje sobre 100 de la partida.
  - Guardar la partida UNA sola vez: si app.guardada es False, llamar
    app.historial.guardar_partida(alias, aciertos, puntaje) y luego app.guardada = True.
  - Si guardar lanza HistorialError: mostrar el mensaje en rojo, SIN decir que se guardó.
  - Mostrar "Partida N guardada." cuando funcione.
  - La tabla de las cinco mejores (frontend.clasificacion.crear_tabla_clasificacion(self, app.historial)).
  - Botón "Jugar de nuevo" -> app.ir_inicio() y botón "Cerrar" -> app.destroy().
"""
from tkinter import ttk


class PantallaResultado(ttk.Frame):
    def __init__(self, padre, app):
        super().__init__(padre)
        self.app = app
        # TODO (Karol): construir la pantalla descrita arriba
        ttk.Label(self, text="TODO: pantalla de resultado (Karol)").pack()
