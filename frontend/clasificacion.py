"""Pantalla de CLASIFICACIÓN (responsable: Kevin)."""
from tkinter import ttk

from backend.clasificacion import mejores_partidas
from backend.historial import HistorialError
from frontend.estilos import ROJO


def crear_tabla_clasificacion(padre, historial):
    try:
        partidas = mejores_partidas(historial.cargar())
    except HistorialError as error:
        ttk.Label(padre, text=str(error), foreground=ROJO, wraplength=420).pack()
        return

    if not partidas:
        ttk.Label(padre, text="Aún no hay partidas guardadas.").pack()
        return

    columnas = ("puesto", "alias", "aciertos", "puntaje")
    tabla = ttk.Treeview(padre, columns=columnas, show="headings", height=5)
    for columna in columnas:
        tabla.heading(columna, text=columna.capitalize())
        tabla.column(columna, width=100, anchor="center")
    for puesto, p in enumerate(partidas, start=1):
        tabla.insert("", "end", values=(puesto, p["alias"], p["aciertos"], p["puntaje"]))
    tabla.pack(fill="x")


class PantallaClasificacion(ttk.Frame):
    def __init__(self, padre, app):
        super().__init__(padre)
        self.app = app
        ttk.Label(self, text="Clasificación", font=("Arial", 18, "bold")).pack(pady=(0, 15))
        crear_tabla_clasificacion(self, app.historial)
        ttk.Button(self, text="Volver", command=app.ir_inicio).pack(pady=15)
