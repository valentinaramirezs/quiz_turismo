"""Pantalla de CLASIFICACIÓN (responsable: Kevin).

Qué debe tener (RF6):
  - crear_tabla_clasificacion(padre, historial): dibuja dentro de `padre` las cinco mejores
    partidas (puesto, alias, aciertos, puntaje) usando
    backend.clasificacion.mejores_partidas(historial.cargar()).
      * Sin partidas: mostrar "Aún no hay partidas guardadas."
      * Si historial.cargar() lanza HistorialError: mostrar el mensaje en rojo.
    La pantalla de resultado (Karol) reutiliza esta función.
  - PantallaClasificacion: título "Clasificación", la tabla y un botón "Volver" -> app.ir_inicio().
"""
from tkinter import ttk


def crear_tabla_clasificacion(padre, historial):
    # TODO (Kevin): dibujar la tabla (sugerencia: ttk.Treeview con show="headings")
    ttk.Label(padre, text="TODO: tabla de clasificación (Kevin)").pack()


class PantallaClasificacion(ttk.Frame):
    def __init__(self, padre, app):
        super().__init__(padre)
        self.app = app
        # TODO (Kevin): título, tabla y botón Volver
        crear_tabla_clasificacion(self, app.historial)
