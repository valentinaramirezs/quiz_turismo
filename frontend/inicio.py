"""Pantalla de INICIO (responsable: Natalia).

Qué debe tener (RF1):
  - Título, campo de texto "Alias (2 a 20 caracteres)" con el foco puesto al abrir.
  - Botón "Iniciar partida" (y Enter dentro del campo hace lo mismo).
  - Botón "Ver clasificación" -> app.ir_clasificacion().
  - Una etiqueta de aviso (en rojo) donde se muestra el mensaje de error del alias.
  - `aviso` es un texto opcional para mostrar al abrir la pantalla.
Al iniciar:
  1. validar el alias con backend.alias.validar_alias; si lanza ValueError, mostrar str(error) y NO iniciar;
  2. guardar app.alias_anterior = alias;
  3. crear app.partida = Partida(alias, app.preguntas) y app.guardada = False;
  4. ir a la pantalla de juego con app.ir_juego().
El campo debe venir relleno con app.alias_anterior (útil al jugar de nuevo).
"""
from tkinter import ttk


class PantallaInicio(ttk.Frame):
    def __init__(self, padre, app, aviso=""):
        super().__init__(padre)
        self.app = app
        # TODO (Natalia): construir la pantalla descrita arriba
        ttk.Label(self, text="TODO: pantalla de inicio (Natalia)").pack()
