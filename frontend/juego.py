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
import tkinter as tk
from tkinter import ttk, messagebox


class PantallaJuego(ttk.Frame):
    def __init__(self, padre, app):
        super().__init__(padre, padding=20)
        self.app = app
        self.opcion_seleccionada = tk.IntVar(value=-1)
        self.radio_buttons = []

        self._crear_interfaz()

    def _crear_interfaz(self):
        # Encabezado: Alias y Avance de Preguntas
        self.lbl_alias = ttk.Label(self, text="", font=("Arial", 11, "bold"))
        self.lbl_alias.pack(anchor="w", pady=(0, 5))

        self.lbl_avance = ttk.Label(self, text="", font=("Arial", 10))
        self.lbl_avance.pack(anchor="w", pady=(0, 15))

        # Enunciado de la pregunta actual
        self.lbl_pregunta = ttk.Label(
            self, text="", font=("Arial", 12, "bold"), wraplength=550, justify="left"
        )
        self.lbl_pregunta.pack(fill="x", pady=10)

        # Contenedor de las 4 opciones (Radiobuttons)
        self.frame_opciones = ttk.Frame(self)
        self.frame_opciones.pack(fill="x", pady=10)

        for i in range(4):
            rb = ttk.Radiobutton(
                self.frame_opciones,
                text="",
                value=i,
                variable=self.opcion_seleccionada
            )
            rb.pack(anchor="w", pady=4, fill="x")
            self.radio_buttons.append(rb)

        # Mensaje de retroalimentación (Acierto / Error)
        self.lbl_feedback = tk.Label(self, text="", font=("Arial", 10, "bold"), wraplength=550)
        self.lbl_feedback.pack(pady=10)

        # Botón principal de acción
        self.btn_accion = ttk.Button(
            self, text="Confirmar", command=self._procesar_accion
        )
        self.btn_accion.pack(pady=15)

    def tkraise(self, aboveThis=None):
        """Se ejecuta automáticamente cuando la app muestra esta pantalla."""
        super().tkraise(aboveThis)
        self._vincular_teclado()
        self.cargar_datos()

    def _vincular_teclado(self):
        """Asigna atajos de teclado: 1-4 para seleccionar y Enter para avanzar."""
        top = self.winfo_toplevel()
        for i in range(4):
            top.bind(str(i + 1), lambda event, idx=i: self._seleccionar_tecla(idx))
        top.bind("<Return>", lambda event: self._procesar_accion())

    def _desvincular_teclado(self):
        """Limpia los eventos de teclado al salir de la pantalla."""
        top = self.winfo_toplevel()
        for i in range(4):
            top.unbind(str(i + 1))
        top.unbind("<Return>")

    def _seleccionar_tecla(self, idx):
        """Permite marcar la opción desde las teclas numéricas 1, 2, 3 o 4."""
        partida = getattr(self.app, "partida", None)
        if partida and not partida.ya_respondida:
            self.opcion_seleccionada.set(idx)

    def cargar_datos(self):
        """Carga el estado actual de la partida desde app.partida."""
        partida = getattr(self.app, "partida", None)
        if not partida or partida.terminada:
            return

        # Actualizar alias y avance
        self.lbl_alias.config(text=f"Jugador: {partida.alias}")
        self.lbl_avance.config(text=f"Pregunta {partida.numero_actual} de {partida.total}")

        # Cargar enunciado y opciones de la pregunta actual
        pregunta = partida.pregunta_actual
        self.lbl_pregunta.config(text=pregunta.enunciado)

        self.opcion_seleccionada.set(-1)
        for i, texto_opcion in enumerate(pregunta.opciones):
            self.radio_buttons[i].config(text=f"{i + 1}. {texto_opcion}", state="normal")

        # Limpiar mensaje y configurar texto del botón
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
            # Si ya se evaluó la pregunta actual, avanza de pregunta o va a resultados
            partida.avanzar()
            if partida.terminada:
                self._desvincular_teclado()
                self.app.ir_resultado()
            else:
                self.app.ir_juego()
        else:
            # Evaluar respuesta elegida
            eleccion = self.opcion_seleccionada.get()
            if eleccion == -1:
                messagebox.showwarning(
                    "Selección requerida",
                    "Selecciona una opción antes de confirmar."
                )
                return

            es_correcta = partida.responder(eleccion)

            # Bloquear opciones
            for rb in self.radio_buttons:
                rb.config(state="disabled")

            # Mostrar mensaje si acertó o falló
            pregunta = partida.pregunta_actual
            if es_correcta:
                self.lbl_feedback.config(text="¡Correcto!", fg="green")
            else:
                correcta_texto = pregunta.opciones[pregunta.correcta]
                self.lbl_feedback.config(
                    text=f"Incorrecto. La respuesta correcta era: {correcta_texto}",
                    fg="red"
                )

            # Actualizar botón
            if partida.numero_actual == partida.total:
                self.btn_accion.config(text="Ver resultado")
            else:
                self.btn_accion.config(text="Siguiente")