import tkinter as tk
from tkinter import messagebox, Menu
import random
import string
import winsound

# =========================================================
# 1. EXCEPCIONES PERSONALIZADAS
# =========================================================

class LongitudInvalidaError(Exception):
    """Se genera cuando la longitud es menor a 8"""
    pass


class DatoNoNumericoError(Exception):
    """Se genera cuando el usuario no ingresa números"""
    pass


class ContrasenaInvalidaError(Exception):
    """Se genera cuando la contraseña no cumple requisitos"""
    pass


# =========================================================
# 2. CLASE CONTRASEÑA
# =========================================================

class Contrasena:

    def __init__(self, longitud):

        # Encapsulamiento
        self.__longitud = longitud
        self.__valor = ""

        self.caracteres_especiales = "¿¡?=)(/¨*+-%&$#!."

    # -----------------------------------------------------
    # Método para validar contraseña
    # -----------------------------------------------------
    def validar(self, psw):

        condiciones = [

            # Debe tener mayúscula
            any(c.isupper() for c in psw),

            # Debe tener minúscula
            any(c.islower() for c in psw),

            # Debe tener número
            any(c.isdigit() for c in psw),

            # Debe tener carácter especial
            any(c in self.caracteres_especiales for c in psw),

            # No debe repetir caracteres
            len(set(psw)) == len(psw),

            # Longitud mínima
            len(psw) >= 8
        ]

        return all(condiciones)

    # -----------------------------------------------------
    # Método para generar contraseña aleatoria
    # -----------------------------------------------------
    def generar(self):

        if self.__longitud < 8:
            raise LongitudInvalidaError(
                "La longitud mínima debe ser 8 caracteres."
            )

        # Garantizar los tipos obligatorios
        pool = [

            random.choice(string.ascii_uppercase),    # Garantiza mayúscula
            random.choice(string.ascii_lowercase),    # Garantiza minúscula
            random.choice(string.digits),             # Garantiza número
            random.choice(self.caracteres_especiales) # Garantiza carácter especial

        ]

        todos = (
            string.ascii_letters
            + string.digits
            + self.caracteres_especiales
        )

        # Completar longitud evitando repetidos
        while len(pool) < self.__longitud:

            caracter = random.choice(todos)

            if caracter not in pool:
                pool.append(caracter)

        # Mezclar aleatoriamente
        random.shuffle(pool)

        self.__valor = "".join(pool)

        return self.__valor


# =========================================================
# 3. CLASE COFRE (POLIMORFISMO)
# =========================================================

class Cofre:

    def __init__(self, tipo, puntos):

        self.tipo = tipo
        self.puntos = puntos

    # Método polimórfico
    def mensaje(self):

        return f"Abriste un Cofre {self.tipo}"


class CofreComun(Cofre):

    def __init__(self):

        super().__init__("Común", 10)

    def mensaje(self):

        return "¡Cofre Común encontrado! (+10 puntos)"


class CofreRaro(Cofre):

    def __init__(self):

        super().__init__("Raro", 25)

    def mensaje(self):

        return "¡Cofre Raro encontrado! (+25 puntos)"


class CofreLegendario(Cofre):

    def __init__(self):

        super().__init__("Legendario", 50)

    def mensaje(self):

        return "¡COFRE LEGENDARIO! (+50 puntos)"


class CofreMaldito(Cofre):

    def __init__(self):

        super().__init__("Maldito", -20)

    def mensaje(self):

        return "☠ Cofre Maldito ☠ (-20 puntos)"


# =========================================================
# 4. CLASE PRINCIPAL DEL JUEGO
# =========================================================

class JuegoCazador:

    def __init__(self, root):

        self.root = root

        self.root.title(
            "Cazador de Contraseñas - Proyecto Final UNAD"
        )

        self.root.configure(bg="black")

        # Centrar ventana
        self.centrar_ventana(500, 650)

        # Encapsulamiento
        self.__puntaje_total = 0

        self.modo_aleatorio = False

        # Estadísticas
        self.stats = {

            "Común": 0,
            "Raro": 0,
            "Legendario": 0,
            "Maldito": 0
        }

        self.crear_menu()
        self.crear_interfaz()

    # -----------------------------------------------------
    # Centrar ventana
    # -----------------------------------------------------
    def centrar_ventana(self, ancho, alto):

        ancho_pantalla = self.root.winfo_screenwidth()
        alto_pantalla = self.root.winfo_screenheight()

        x = (ancho_pantalla // 2) - (ancho // 2)
        y = (alto_pantalla // 2) - (alto // 2)

        self.root.geometry(f"{ancho}x{alto}+{x}+{y}")

    # -----------------------------------------------------
    # Crear menú
    # -----------------------------------------------------
    def crear_menu(self):

        barra_menu = Menu(self.root)

        self.root.config(menu=barra_menu)

        # Menú modo juego
        menu_juego = Menu(barra_menu, tearoff=0)

        barra_menu.add_cascade(
            label="Modo de Juego",
            menu=menu_juego
        )

        menu_juego.add_command(
            label="Modo Normal",
            command=self.set_modo_normal
        )

        menu_juego.add_command(
            label="Modo Aleatorio",
            command=self.set_modo_aleatorio
        )

        # Menú about
        barra_menu.add_command(
            label="About",
            command=self.mostrar_about
        )

    # -----------------------------------------------------
    # Crear interfaz gráfica
    # -----------------------------------------------------
    def crear_interfaz(self):

        # Título principal
        tk.Label(

            self.root,

            text="CAZADOR DE CONTRASEÑAS",

            font=("Arial", 16, "bold"),

            bg="black",

            fg="gold"

        ).pack(pady=15)

        # Texto longitud
        tk.Label(

            self.root,

            text="Ingrese longitud de contraseña:",

            bg="black",

            fg="white",

            font=("Arial", 11)

        ).pack()

        # Entrada longitud
        self.entry_longitud = tk.Entry(

            self.root,

            bg="#222222",

            fg="white",

            insertbackground="white",

            justify="center",

            font=("Arial", 11)

        )

        self.entry_longitud.pack(pady=10)

        # Resultado
        self.lbl_resultado = tk.Label(

            self.root,

            text=" ",

            bg="black",

            fg="lime",

            font=("Arial", 11, "bold"),

            wraplength=420,

            justify="center"

        )

        self.lbl_resultado.place(x=120, y=500)

        # Panel estadísticas
        self.frame_stats = tk.LabelFrame(

            self.root,

            text=" Estadísticas ",

            padx=10,

            pady=10,

            bg="black",

            fg="white"

        )

        self.frame_stats.pack(

            pady=10,

            fill="x",

            padx=20

        )

        # Puntaje total
        self.lbl_puntos = tk.Label(

            self.frame_stats,

            text="PUNTAJE TOTAL: 0",

            font=("Arial", 12, "bold"),

            bg="black",

            fg="cyan"

        )

        self.lbl_puntos.pack()

        # Contador de cofres
        self.lbl_contador = tk.Label(

            self.frame_stats,

            text=self.obtener_texto_stats(),

            justify="left",

            bg="black",

            fg="white",

            font=("Arial", 10)

        )

        self.lbl_contador.pack(pady=5)

        # Botón principal
        self.btn_generar = tk.Button(

            self.root,

            text="¡ABRIR COFRE!",

            command=self.jugar_ronda,

            bg="gold",

            fg="black",

            width=18,

            font=("Arial", 11, "bold"),

            activebackground="#555555",

            activeforeground="white"

        )

        self.btn_generar.place(x=165, y=330)

        # Movimiento aleatorio
        self.btn_generar.bind("<Enter>", self.on_hover)

        # Botón salir
        self.btn_salir = tk.Button(

            self.root,

            text="SALIR",

            command=self.root.destroy,

            bg="darkred",

            fg="white",

            width=10

        )

        self.btn_salir.place(x=410, y=600)

    # -----------------------------------------------------
    # Texto estadísticas
    # -----------------------------------------------------
    def obtener_texto_stats(self):

        return (

            f"Cofres Abiertos:\n\n"

            f"• Comunes (+10): {self.stats['Común']}\n"

            f"• Raros (+25): {self.stats['Raro']}\n"

            f"• Legendarios (+50): {self.stats['Legendario']}\n"

            f"• Malditos (-20): {self.stats['Maldito']}"

        )

    # -----------------------------------------------------
    # Modo normal
    # -----------------------------------------------------
    def set_modo_normal(self):

        self.modo_aleatorio = False

        self.btn_generar.place(x=165, y=330)

        messagebox.showinfo(

            "Modo",

            "Modo Normal activado."

        )

    # -----------------------------------------------------
    # Modo aleatorio
    # -----------------------------------------------------
    def set_modo_aleatorio(self):

        self.modo_aleatorio = True

        messagebox.showinfo(

            "Modo",

            "Modo Aleatorio activado.\n¡Atrapa el botón!"

        )

    # -----------------------------------------------------
    # Movimiento aleatorio del botón
    # -----------------------------------------------------
    def on_hover(self, event):

        if self.modo_aleatorio:

            nueva_x = random.randint(50, 320)
            nueva_y = random.randint(280, 430)

            self.btn_generar.place(

                x=nueva_x,
                y=nueva_y

            )

    # -----------------------------------------------------
    # About
    # -----------------------------------------------------
    def mostrar_about(self):

        info = (

            "FASE 5 - PROYECTO FINAL\n\n"

            "Juego: Cazador de Contraseñas\n\n"

            "Estudiante:\n"
            "Armando Guillermo Trout Garcia\n\n"

            "Curso: Programación\n"
            "Código: 213023\n\n"

            "Universidad Nacional Abierta y a Distancia\n"
            "UNAD - ECBTI\n\n"

            "Versión 1.0 - 2026"

        )

        messagebox.showinfo(

            "Acerca de",

            info

        )

    # -----------------------------------------------------
    # Ejecutar una ronda
    # -----------------------------------------------------
    def jugar_ronda(self):

        try:

            # Obtener valor ingresado y limpiar espacios
            valor = self.entry_longitud.get().strip()

            # Validar dato numérico 
            if not valor.isdigit():

                raise DatoNoNumericoError(

                    "Debe ingresar un número entero."

                )

            # Crear objeto contraseña
            obj = Contrasena(int(valor)) #

            # Generar contraseña
            psw = obj.generar()

            # -------------------------------------------------
            # Generar posibilidad aleatoria de fallo
            # Para permitir cofres malditos
            # -------------------------------------------------

            if random.random() < 0.20: # 20% de probabilidad de fallo

                # Romper la contraseña intencionalmente
                psw = psw[:-1] # Eliminar el último carácter para invalidarla

            # -------------------------------------------------
            # Validar contraseña
            # -------------------------------------------------

            if not obj.validar(psw):

                winsound.Beep(400, 500)

                raise ContrasenaInvalidaError(

                    "La contraseña generada es inválida."

                )

            # Sonido éxito
            winsound.Beep(1000, 200)

            # Cofre aleatorio válido
            cofre = random.choice([

                CofreComun(),
                CofreRaro(),
                CofreLegendario()

            ])

        # -----------------------------------------------------
        # Excepción contraseña inválida
        # -----------------------------------------------------
        except ContrasenaInvalidaError:

            cofre = CofreMaldito()

            winsound.Beep(300, 700)

            self.stats[cofre.tipo] += 1

            self.__puntaje_total += cofre.puntos

            self.actualizar_estadisticas()

            self.lbl_resultado.config(

                text=(
                    f"{cofre.mensaje()}\n\n"
                    f"Contraseña inválida."
                ),

                fg="red"

            )

            return

        # -----------------------------------------------------
        # Excepción longitud inválida
        # -----------------------------------------------------
        except LongitudInvalidaError as e:

            messagebox.showerror(

                "Error de Longitud",

                str(e)

            )

            return

        # -----------------------------------------------------
        # Excepción dato no numérico
        # -----------------------------------------------------
        except DatoNoNumericoError as e:

            messagebox.showerror(

                "Dato Incorrecto",

                str(e)

            )

            return

        # -----------------------------------------------------
        # Cualquier otro error
        # -----------------------------------------------------
        except Exception as e:

            messagebox.showerror(

                "Error",

                str(e)

            )

            return

        # -----------------------------------------------------
        # Actualizar estadísticas
        # -----------------------------------------------------

        self.stats[cofre.tipo] += 1

        self.__puntaje_total += cofre.puntos

        self.actualizar_estadisticas()

        # Mostrar resultado
        self.lbl_resultado.config(

            text=(
                f"{cofre.mensaje()}\n\n"
                f"Contraseña generada:\n\n{psw}"
            ),

            fg="lime"

        )

    # -----------------------------------------------------
    # Actualizar panel estadísticas
    # -----------------------------------------------------
    def actualizar_estadisticas(self):

        self.lbl_puntos.config(

            text=f"PUNTAJE TOTAL: {self.__puntaje_total}"

        )

        self.lbl_contador.config(

            text=self.obtener_texto_stats()

        )


# =========================================================
# MAIN
# =========================================================

if __name__ == "__main__":

    root = tk.Tk()

    app = JuegoCazador(root)

    root.mainloop()