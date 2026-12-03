"""Ventana principal y navegación entre pantallas (base común; mantiene Natalia).

Estado compartido que las pantallas leen y escriben a través de `app`:
    app.preguntas        lista de Pregunta cargada del banco
    app.historial        objeto Historial
    app.partida          Partida en curso (None antes de iniciar)
    app.guardada         True si la partida en curso ya se guardó (evita duplicados)
    app.alias_anterior   último alias usado (para rellenarlo al jugar de nuevo)
Navegación: app.ir_inicio(), app.ir_juego(), app.ir_resultado(), app.ir_clasificacion()
Teclado: app.bind("<Return>", ...) (se limpia solo al cambiar de pantalla).
"""
import tkinter as tk
from pathlib import Path
from tkinter import ttk

from backend.historial import Historial
from backend.preguntas import cargar_preguntas
from frontend.clasificacion import PantallaClasificacion
from frontend.estilos import TECLAS
from frontend.inicio import PantallaInicio
from frontend.juego import PantallaJuego
from frontend.resultado import PantallaResultado

BASE = Path(__file__).resolve().parent.parent


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Quiz Turístico: vuelta al mundo")
        self.geometry("620x520")
        self.minsize(480, 440)
        self.historial = Historial(BASE / "datos" / "historial.json")
        self.partida = None
        self.guardada = False
        self.alias_anterior = ""
        self.aviso_inicio = ""
        self.pantalla_actual = None
        self.contenedor = ttk.Frame(self, padding=20)
        self.contenedor.pack(fill="both", expand=True)
        try:
            self.preguntas = cargar_preguntas(BASE / "datos" / "preguntas.json")
            if not self.preguntas:
                self.aviso_inicio = "No hay preguntas disponibles para iniciar una partida."
        except (OSError, ValueError, KeyError, TypeError, NotImplementedError) as error:
            self.preguntas = []
            self.aviso_inicio = f"No se pudo cargar el banco de preguntas: {error}"
        self.ir_inicio()

    def mostrar(self, clase_pantalla, **opciones):
        for tecla in TECLAS:
            self.unbind(tecla)
        if self.pantalla_actual is not None:
            self.pantalla_actual.destroy()
        self.pantalla_actual = clase_pantalla(self.contenedor, self, **opciones)
        self.pantalla_actual.pack(fill="both", expand=True)
        self.pantalla_actual.tkraise()

    def ir_inicio(self):
        self.mostrar(PantallaInicio, aviso=self.aviso_inicio)

    def ir_juego(self):
        self.mostrar(PantallaJuego)

    def ir_resultado(self):
        self.mostrar(PantallaResultado)

    def ir_clasificacion(self):
        self.mostrar(PantallaClasificacion)
