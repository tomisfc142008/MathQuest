import tkinter as tk
import random
import os
import winsound

#   Clase principal del juego

class MathQuest:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Math Quest")
        self.ventana.geometry("820x550")
        self.ventana.configure(bg="#1e1e1e")

        # Variables del juego
        self.puntuacion = 0
        self.tiempo_restante = 10
        self.vidas = 3
        self.nivel = 1
        self.valor_pregunta = 1
        self.record = self.cargar_record()

        # ID del temporizador
        self.temporizador_id = None

        self.crear_pantalla_inicio()

    # ================== PANTALLA INICIO ==================
    def crear_pantalla_inicio(self):
        self.clear_window()

        titulo = tk.Label(self.ventana, text="MATH QUEST",
                          font=("Impact", 50), fg="#00ff88", bg="#1e1e1e")
        titulo.pack(pady=40)

        record_label = tk.Label(self.ventana, text=f"Récord actual: {self.record}",
                                font=("Arial", 20), fg="white", bg="#1e1e1e")
        record_label.pack(pady=10)

        start_button = tk.Button(self.ventana, text="INICIAR JUEGO",
                                 font=("Arial", 26), bg="#00c864", fg="white",
                                 command=self.iniciar_juego)
        start_button.pack(pady=30)

    # ================== INICIAR JUEGO ==================
    def iniciar_juego(self):
        self.puntuacion = 0
        self.vidas = 3
        self.nivel = 1
        self.tiempo_restante = 10

        # Cancelar temporizador previo si existe
        if self.temporizador_id:
            self.ventana.after_cancel(self.temporizador_id)

        self.clear_window()
        self.crear_interfaz_juego()

        self.nueva_pregunta()
        self.actualizar_temporizador()

    # ================== INTERFAZ PRINCIPAL ==================
    def crear_interfaz_juego(self):

        # Fila superior
        self.fila_sup = tk.Frame(self.ventana, bg="#1e1e1e")
        self.fila_sup.pack(pady=20)

        self.pregunta_label = tk.Label(self.fila_sup, text="",
                                       font=("Arial", 50),
                                       fg="white", bg="#1e1e1e")
        self.pregunta_label.pack(side="left", padx=30)

        self.puntuacion_label = tk.Label(self.fila_sup, text="0",
                                         font=("Arial", 36),
                                         fg="#00ff88", bg="#1e1e1e")
        self.puntuacion_label.pack(side="left", padx=40)

        # Fila de entrada
        self.fila_entrada = tk.Frame(self.ventana, bg="#1e1e1e")
        self.fila_entrada.pack(pady=20)

        self.entrada = tk.Entry(self.fila_entrada, font=("Arial", 22), width=8)
        self.entrada.pack(side="left", padx=10)
        self.entrada.bind("<Return>", self.verificar_respuesta_evento)

        self.boton = tk.Button(self.fila_entrada, text="Enter",
                               font=("Arial", 20), bg="#0077ff", fg="white",
                               command=self.verificar_respuesta)
        self.boton.pack(side="left", padx=10)

        # Labels inferiores
        self.respuesta_label = tk.Label(self.ventana, text="",
                                        font=("Arial", 22),
                                        fg="white", bg="#1e1e1e")
        self.respuesta_label.pack(pady=10)

        self.temporizador_label = tk.Label(self.ventana, text="",
                                           font=("Arial", 22),
                                           fg="#ff5555", bg="#1e1e1e")
        self.temporizador_label.pack(pady=10)

        self.valor_label = tk.Label(self.ventana, text="",
                                    font=("Arial", 20),
                                    fg="#ffaa00", bg="#1e1e1e")
        self.valor_label.pack(pady=5)

        self.vidas_label = tk.Label(self.ventana, text=f"Vidas: {self.vidas}",
                                    font=("Arial", 22),
                                    fg="white", bg="#1e1e1e")
        self.vidas_label.pack()

    # ================== GENERAR PREGUNTA ==================
    def nueva_pregunta(self):

        max_num = 10 + (self.nivel * 2)
        self.num1 = random.randint(1, max_num)
        self.num2 = random.randint(1, max_num)
        self.operador = random.choice(["+", "-", "*"])

        # Asignar valor según dificultad
        if self.operador == "+":
            self.valor_pregunta = 1
        elif self.operador == "-":
            self.valor_pregunta = 2
        else:
            self.valor_pregunta = 3

        self.valor_label.config(text=f"{self.valor_pregunta} puntos")

        self.pregunta_label.config(
            text=str(self.num1) + " " + self.operador + " " + str(self.num2))

    # ================== TEMPORIZADOR ==================
    def actualizar_temporizador(self):

        if self.tiempo_restante > 0:
            self.temporizador_label.config(text=f"Tiempo: {self.tiempo_restante} s")
            self.tiempo_restante -= 1
            self.temporizador_id = self.ventana.after(1000, self.actualizar_temporizador)
        else:
            correcta = eval(f"{self.num1}{self.operador}{self.num2}")
            self.perder_vida(f"¡Se acabó el tiempo! Era {correcta}")

    # ================== VERIFICAR RESPUESTA ==================
    def verificar_respuesta_evento(self, event):
        self.verificar_respuesta()

    def verificar_respuesta(self):

        respuesta = self.entrada.get()

        if not respuesta.lstrip("-").isdigit():
            return

        respuesta = int(respuesta)
        correcta = eval(f"{self.num1}{self.operador}{self.num2}")

        if respuesta == correcta:
            self.sonido_bien()
            self.puntuacion += self.valor_pregunta
            self.respuesta_label.config(text="CORRECTO", fg="#00ff88")

            if self.puntuacion % 10 == 0:
                self.nivel += 2
        else:
            self.sonido_mal()
            self.perder_vida(f"Incorrecto! Era {correcta}")
            return

        self.actualizar_ui()

        self.entrada.delete(0, tk.END)
        self.tiempo_restante = 10
        self.nueva_pregunta()

    # ================== PERDER VIDA ==================
    def perder_vida(self, mensaje):

        self.vidas -= 1
        self.respuesta_label.config(text=mensaje, fg="#ff5555")
        self.vidas_label.config(text=f"Vidas: {self.vidas}")

        # Cancelar temporizador inmediatamente al perder vida
        if self.temporizador_id:
            self.ventana.after_cancel(self.temporizador_id)

        if self.vidas <= 0:
            self.actualizar_record()
            self.mostrar_pantalla_final()
            return

        self.entrada.delete(0, tk.END)
        self.tiempo_restante = 10
        self.nueva_pregunta()
        self.actualizar_temporizador()

    # ================== PANTALLA FINAL ==================
    def mostrar_pantalla_final(self):

        self.clear_window()

        titulo = tk.Label(self.ventana, text="FIN DEL JUEGO",
                          font=("Impact", 45), fg="#ff2244", bg="#1e1e1e")
        titulo.pack(pady=30)

        tk.Label(self.ventana, text=f"Puntuación: {self.puntuacion}",
                 font=("Arial", 26), fg="white", bg="#1e1e1e").pack(pady=10)

        tk.Label(self.ventana, text=f"Récord: {self.record}",
                 font=("Arial", 26), fg="#00ff88", bg="#1e1e1e").pack(pady=10)

        boton_reintentar = tk.Button(self.ventana, text="JUGAR DE NUEVO",
                                     font=("Arial", 22),
                                     bg="#0077ff", fg="white",
                                     command=self.iniciar_juego)
        boton_reintentar.pack(pady=20)

        boton_menu = tk.Button(self.ventana, text="VOLVER AL MENÚ",
                               font=("Arial", 22),
                               bg="#00c864", fg="white",
                               command=self.crear_pantalla_inicio)
        boton_menu.pack(pady=10)

    # ================== ACTUALIZAR ELEMENTOS VISUALES ==================
    def actualizar_ui(self):
        self.puntuacion_label.config(text=self.puntuacion)

    # ================== RÉCORD ==================
    def cargar_record(self):
        if not os.path.exists("record.txt"):
            return 0
        try:
            with open("record.txt", "r") as f:
                return int(f.read().strip())
        except:
            return 0

    def actualizar_record(self):
        if self.puntuacion > self.record:
            with open("record.txt", "w") as f:
                f.write(str(self.puntuacion))
            self.record = self.puntuacion

    # ================== SONIDOS ==================
    def sonido_bien(self):
        try:
            winsound.Beep(800, 120)
        except:
            pass

    def sonido_mal(self):
        try:
            winsound.Beep(300, 200)
        except:
            pass

    # ================== LIMPIAR VENTANA ==================
    def clear_window(self):
        for widget in self.ventana.winfo_children():
            widget.destroy()


# ================== EJECUCIÓN DEL PROGRAMA ==================
ventana = tk.Tk()
app = MathQuest(ventana)
ventana.mainloop()
