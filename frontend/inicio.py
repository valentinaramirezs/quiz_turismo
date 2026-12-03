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
import tkinter as tk
from tkinter import ttk

from backend.alias import validar_alias
from backend.modelo import Partida
from frontend.estilos import ROJO


class PantallaInicio(ttk.Frame):
    def __init__(self, padre, app, aviso=""):
        super().__init__(padre)
        self.app = app
        self.alias_var = tk.StringVar(value=getattr(app, "alias_anterior", ""))
        self.campo_alias = ttk.Entry(self, textvariable=self.alias_var)
        self.aviso = ttk.Label(self, text=aviso, foreground=ROJO, wraplength=520)
        self.entrada_alias = self.campo_alias
        self.etiqueta_aviso = self.aviso

        ttk.Label(
            self,
            text="Quiz Turístico: vuelta al mundo",
            font=("TkDefaultFont", 18, "bold"),
        ).pack(pady=(20, 24))

        ttk.Label(self, text="Alias (2 a 20 caracteres)").pack(pady=(0, 6))
        self.campo_alias.pack(ipady=5, fill="x", padx=120)
        self.aviso.pack(pady=(8, 12))

        self.boton_iniciar = ttk.Button(
            self,
            text="Iniciar partida",
            command=self.iniciar_partida,
        )
        self.boton_iniciar.pack(ipady=4, fill="x", padx=120, pady=(0, 8))

        self.boton_clasificacion = ttk.Button(
            self,
            text="Ver clasificación",
            command=app.ir_clasificacion,
        )
        self.boton_clasificacion.pack(ipady=4, fill="x", padx=120)

        self.campo_alias.bind("<Return>", lambda evento: self.iniciar_partida())
        self.campo_alias.focus_set()

    def iniciar_partida(self):
        try:
            alias = validar_alias(self.alias_var.get())
        except ValueError as error:
            self.aviso.configure(text=str(error))
            self.campo_alias.focus_set()
            return

        self.app.alias_anterior = alias
        self.app.partida = Partida(alias, self.app.preguntas)
        self.app.guardada = False
        self.app.ir_juego()

    def iniciar(self):
        return self.iniciar_partida()
