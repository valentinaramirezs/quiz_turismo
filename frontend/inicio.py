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
        style = ttk.Style(self)
        style.configure("Inicio.TFrame", background="#F1F5F9")
        self.configure(style="Inicio.TFrame")

        self.fondo = tk.Frame(self, background="#F1F5F9")
        self.fondo.pack(fill="both", expand=True)
        self.tarjeta = tk.Frame(
            self.fondo,
            background="#FFFFFF",
            highlightbackground="#D9E2EF",
            highlightthickness=1,
        )
        self.tarjeta.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.92)
        tk.Frame(self.tarjeta, background="#2563EB", height=7).pack(fill="x")

        contenido = tk.Frame(self.tarjeta, background="#FFFFFF", padx=30, pady=25)
        contenido.pack(fill="both", expand=True)

        tk.Label(
            contenido,
            text="QUIZ DE VIAJES",
            background="#FFFFFF",
            foreground="#2563EB",
            font=("Arial", 9, "bold"),
        ).pack(pady=(0, 8))
        tk.Label(
            contenido,
            text="Quiz Turístico",
            background="#FFFFFF",
            foreground="#172554",
            font=("Arial", 24, "bold"),
        ).pack()
        tk.Label(
            contenido,
            text="Vuelta al mundo",
            background="#FFFFFF",
            foreground="#64748B",
            font=("Arial", 12),
        ).pack(pady=(2, 22))

        tk.Label(
            contenido,
            text="Tu alias",
            background="#FFFFFF",
            foreground="#334155",
            font=("Arial", 10, "bold"),
            anchor="w",
        ).pack(fill="x", pady=(0, 7))
        self.alias_var = tk.StringVar(value=getattr(app, "alias_anterior", ""))
        self.campo_alias = tk.Entry(
            contenido,
            textvariable=self.alias_var,
            background="#F8FAFC",
            foreground="#0F172A",
            insertbackground="#2563EB",
            relief="flat",
            highlightthickness=1,
            highlightbackground="#CBD5E1",
            highlightcolor="#2563EB",
            font=("Arial", 12),
        )
        self.campo_alias.pack(fill="x", ipady=9)
        tk.Label(
            contenido,
            text="Entre 2 y 20 caracteres",
            background="#FFFFFF",
            foreground="#64748B",
            font=("Arial", 9),
            anchor="w",
        ).pack(fill="x", pady=(6, 0))

        self.aviso = tk.Label(
            contenido,
            text=aviso,
            background="#FEF2F2" if aviso else "#FFFFFF",
            foreground=ROJO,
            justify="center",
            wraplength=360,
            font=("Arial", 9),
            padx=10,
            pady=8,
        )
        self.aviso.pack(fill="x", pady=(12, 14))
        self.entrada_alias = self.campo_alias
        self.etiqueta_aviso = self.aviso

        self.boton_iniciar = tk.Button(
            contenido,
            text="Iniciar partida",
            command=self.iniciar_partida,
            background="#2563EB",
            foreground="#FFFFFF",
            activebackground="#1D4ED8",
            activeforeground="#FFFFFF",
            disabledforeground="#64748B",
            relief="flat",
            borderwidth=0,
            cursor="hand2",
            font=("Arial", 10, "bold"),
            pady=11,
        )
        self.boton_iniciar.pack(fill="x", pady=(0, 9))
        if not self.app.preguntas:
            self.boton_iniciar.configure(
                state=tk.DISABLED,
                background="#CBD5E1",
            )

        self.boton_clasificacion = tk.Button(
            contenido,
            text="Ver clasificación",
            command=app.ir_clasificacion,
            background="#FFFFFF",
            foreground="#1D4ED8",
            activebackground="#EFF6FF",
            activeforeground="#1D4ED8",
            relief="flat",
            borderwidth=1,
            highlightthickness=1,
            highlightbackground="#D9E2EF",
            highlightcolor="#93C5FD",
            cursor="hand2",
            font=("Arial", 10, "bold"),
            pady=10,
        )
        self.boton_clasificacion.pack(fill="x")

        self.campo_alias.bind("<Return>", lambda evento: self.iniciar_partida())
        self.after_idle(self.campo_alias.focus_set)

    def iniciar_partida(self):
        if not self.app.preguntas:
            self.aviso.configure(
                text=getattr(
                    self.app,
                    "aviso_inicio",
                    "No hay preguntas disponibles para iniciar una partida.",
                ),
                background="#FEF2F2",
            )
            return

        try:
            alias = validar_alias(self.alias_var.get())
        except ValueError as error:
            self.aviso.configure(text=str(error), background="#FEF2F2")
            self.campo_alias.focus_set()
            return

        self.app.alias_anterior = alias
        self.app.partida = Partida(alias, self.app.preguntas)
        self.app.guardada = False
        self.app.ir_juego()

    def iniciar(self):
        return self.iniciar_partida()
