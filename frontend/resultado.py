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
import tkinter as tk
from tkinter import ttk

from backend.historial import HistorialError
from frontend.clasificacion import crear_tabla_clasificacion
from frontend.estilos import ROJO, VERDE


class PantallaResultado(ttk.Frame):
    def __init__(self, padre, app):
        super().__init__(padre, padding=20)
        self.app = app
        partida = app.partida

        ttk.Label(self, text="Resultado", font=("Arial", 18, "bold")).pack(pady=(0, 15))
        ttk.Label(self, text=f"Jugador: {partida.alias}", font=("Arial", 11, "bold")).pack()
        ttk.Label(self, text=f"Aciertos: {partida.aciertos}").pack(pady=(10, 0))
        ttk.Label(self, text=f"Errores: {partida.errores}").pack()
        ttk.Label(self, text=f"Puntaje: {partida.puntaje} / 100").pack()

        self.lbl_estado = tk.Label(self, text="", wraplength=550)
        self.lbl_estado.pack(pady=8)
        self._guardar_partida()

        ttk.Label(self, text="Cinco mejores partidas", font=("Arial", 12, "bold")).pack(
            pady=(10, 5)
        )
        crear_tabla_clasificacion(self, app.historial)

        botones = ttk.Frame(self)
        botones.pack(pady=(10, 0))
        ttk.Button(botones, text="Jugar de nuevo", command=app.ir_inicio).pack(
            side="left", padx=5
        )
        ttk.Button(botones, text="Cerrar", command=app.destroy).pack(side="left", padx=5)

    def _guardar_partida(self):
        if self.app.guardada:
            numero = getattr(self.app, "numero_partida_guardada", None)
            if numero is not None:
                self._mostrar_estado(f"Partida {numero} guardada.", VERDE)
            return

        partida = self.app.partida
        try:
            numero = self.app.historial.guardar_partida(
                partida.alias, partida.aciertos, partida.puntaje
            )
        except HistorialError as error:
            self._mostrar_estado(str(error), ROJO)
        else:
            self.app.guardada = True
            self.app.numero_partida_guardada = numero
            self._mostrar_estado(f"Partida {numero} guardada.", VERDE)

    def _mostrar_estado(self, mensaje, color):
        self.lbl_estado.config(text=mensaje, fg=color)
