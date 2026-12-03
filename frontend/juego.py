import os
import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk


class PantallaJuego(ttk.Frame):
    def __init__(self, padre, app):
        super().__init__(padre, padding=15)
        self.app = app
        self.opcion_seleccionada = tk.IntVar(value=-1)
        self.radio_buttons = []
        self.imagen_tk = None

        self._crear_interfaz()

    def _crear_interfaz(self):
        # Encabezado
        self.lbl_alias = ttk.Label(self, text="", font=("Arial", 10, "bold"))
        self.lbl_alias.pack(anchor="w", pady=(0, 2))

        self.lbl_avance = ttk.Label(self, text="", font=("Arial", 9))
        self.lbl_avance.pack(anchor="w", pady=(0, 8))

        # Enunciado de la pregunta
        self.lbl_pregunta = ttk.Label(
            self, text="", font=("Arial", 11, "bold"), wraplength=550, justify="center"
        )
        self.lbl_pregunta.pack(fill="x", pady=5)

        # Imagen del lugar turistico
        self.lbl_imagen = ttk.Label(self)
        self.lbl_imagen.pack(pady=5)

        # Opciones
        self.frame_opciones = ttk.Frame(self)
        self.frame_opciones.pack(fill="x", pady=5)

        for i in range(4):
            rb = ttk.Radiobutton(
                self.frame_opciones,
                text="",
                value=i,
                variable=self.opcion_seleccionada
            )
            rb.pack(anchor="w", pady=3, fill="x")
            self.radio_buttons.append(rb)

        # Feedback
        self.lbl_feedback = tk.Label(self, text="", font=("Arial", 10, "bold"), wraplength=550)
        self.lbl_feedback.pack(pady=5)

        # Boton de accion
        self.btn_accion = ttk.Button(
            self, text="Confirmar", command=self._procesar_accion
        )
        self.btn_accion.pack(pady=10)

    def tkraise(self, aboveThis=None):
        super().tkraise(aboveThis)
        self._vincular_teclado()
        self.cargar_datos()

    def _vincular_teclado(self):
        top = self.winfo_toplevel()
        for i in range(4):
            top.bind(str(i + 1), lambda event, idx=i: self._seleccionar_tecla(idx))
        top.bind("<Return>", lambda event: self._procesar_accion())

    def _desvincular_teclado(self):
        top = self.winfo_toplevel()
        for i in range(4):
            top.unbind(str(i + 1))
        top.unbind("<Return>")

    def _seleccionar_tecla(self, idx):
        partida = getattr(self.app, "partida", None)
        if partida and not partida.ya_respondida:
            self.opcion_seleccionada.set(idx)

    def cargar_datos(self):
        partida = getattr(self.app, "partida", None)
        if not partida or partida.terminada:
            return

        self.lbl_alias.config(text=f"Jugador: {partida.alias}")
        self.lbl_avance.config(text=f"Pregunta {partida.numero_actual} de {partida.total}")

        pregunta = partida.pregunta_actual
        self.lbl_pregunta.config(text=pregunta.enunciado)

        # Cargar y redimensionar imagen si existe la ruta
        if pregunta.imagen and os.path.exists(pregunta.imagen):
            img_original = Image.open(pregunta.imagen)
            img_resized = img_original.resize((260, 150), Image.Resampling.LANCZOS)
            self.imagen_tk = ImageTk.PhotoImage(img_resized)
            self.lbl_imagen.config(image=self.imagen_tk)
        else:
            self.lbl_imagen.config(image="")

        self.opcion_seleccionada.set(-1)
        for i, texto_opcion in enumerate(pregunta.opciones):
            self.radio_buttons[i].config(text=f"{i + 1}. {texto_opcion}", state="normal")

        self.lbl_feedback.config(text="")
        texto_boton = "Ver resultado" if partida.numero_actual == partida.total else "Confirmar"
        if partida.ya_respondida:
            texto_boton = "Ver resultado" if partida.numero_actual == partida.total else "Siguiente"
        self.btn_accion.config(text=texto_boton)

    def _procesar_accion(self):
        partida = getattr(self.app, "partida", None)
        if not partida or partida.terminada:
            return

        if partida.ya_respondida:
            partida.avanzar()
            if partida.terminada:
                self._desvincular_teclado()
                self.app.ir_resultado()
            else:
                self.app.ir_juego()
        else:
            eleccion = self.opcion_seleccionada.get()
            if eleccion == -1:
                messagebox.showwarning(
                    "Selección requerida",
                    "Selecciona una opción antes de confirmar."
                )
                return

            es_correcta = partida.responder(eleccion)

            for rb in self.radio_buttons:
                rb.config(state="disabled")

            pregunta = partida.pregunta_actual
            if es_correcta:
                self.lbl_feedback.config(text="¡Correcto!", fg="green")
            else:
                correcta_texto = pregunta.opciones[pregunta.correcta]
                self.lbl_feedback.config(
                    text=f"Incorrecto. La respuesta correcta era: {correcta_texto}",
                    fg="red"
                )

            if partida.numero_actual == partida.total:
                self.btn_accion.config(text="Ver resultado")
            else:
                self.btn_accion.config(text="Siguiente")