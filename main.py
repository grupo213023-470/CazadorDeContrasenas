import tkinter as tk
from tkinter import messagebox, Menu
import random
import string
import webbrowser
import winsound

# ==========================================
# 1. EXCEPCIONES PERSONALIZADAS
# ==========================================
class LongitudInvalidaError(Exception): pass
class DatoNoNumericoError(Exception): pass

# ==========================================
# 2. CLASE CONTRASEÑA
# ==========================================
class Contrasena:
    def __init__(self, longitud):
        self.longitud = longitud
        self.caracteres_especiales = "¿¡?=)(/¨*+-%&$#!."
        self.valor = ""

    def validar(self, psw):
        condiciones = [
            any(c.isupper() for c in psw),
            any(c.islower() for c in psw),
            any(c.isdigit() for c in psw),
            any(c in self.caracteres_especiales for c in psw),
            len(set(psw)) == len(psw)
        ]
        return all(condiciones) and len(psw) >= 8

    def generar(self):
        if self.longitud < 8:
            raise LongitudInvalidaError("La longitud mínima debe ser 8.")

        pool = [
            random.choice(string.ascii_uppercase),
            random.choice(string.ascii_lowercase),
            random.choice(string.digits),
            random.choice(self.caracteres_especiales)
        ]

        todos = string.ascii_letters + string.digits + self.caracteres_especiales

        while len(pool) < self.longitud:
            car = random.choice(todos)
            if car not in pool:
                pool.append(car)

        random.shuffle(pool)
        self.valor = "".join(pool)
        return self.valor

# ==========================================
# 3. CLASE COFRE
# ==========================================
class Cofre:
    def __init__(self, tipo, puntos):
        self.tipo = tipo
        self.puntos = puntos

class CofreComun(Cofre):
    def __init__(self):
        super().__init__("Común", 10)

class CofreRaro(Cofre):
    def __init__(self):
        super().__init__("Raro", 25)

class CofreLegendario(Cofre):
    def __init__(self):
        super().__init__("Legendario", 50)

class CofreMaldito(Cofre):
    def __init__(self):
        super().__init__("Maldito", -20)

# ==========================================
# 4. CLASE JUEGOCAZADOR
# ==========================================
class JuegoCazador:
    def __init__(self, root):
        self.root = root
        self.root.title("Cazador de Contraseñas - Proyecto Final UNAD")

        # Fondo negro principal
        self.root.configure(bg="black")

        # Centrar ventana
        self.centrar_ventana(500, 600)

        self.puntaje_total = 0
        self.modo_aleatorio = False

        self.stats = {
            "Común": 0,
            "Raro": 0,
            "Legendario": 0,
            "Maldito": 0
        }

        self.crear_menu()
        self.crear_interfaz()

    def centrar_ventana(self, ancho, alto):
        ancho_pantalla = self.root.winfo_screenwidth()
        alto_pantalla = self.root.winfo_screenheight()

        x = (ancho_pantalla // 2) - (ancho // 2)
        y = (alto_pantalla // 2) - (alto // 2)

        self.root.geometry(f"{ancho}x{alto}+{x}+{y}")

    def crear_menu(self):
        barra_menu = Menu(self.root)
        self.root.config(menu=barra_menu)

        menu_juego = Menu(barra_menu, tearoff=0)
        barra_menu.add_cascade(label="Modo de Juego", menu=menu_juego)

        menu_juego.add_command(
            label="Modo Normal (Estatico)",
            command=self.set_modo_normal
        )

        menu_juego.add_command(
            label="Modo Aleatorio (Dificultad)",
            command=self.set_modo_aleatorio
        )

        barra_menu.add_cascade(
            label="About",
            command=self.mostrar_about
        )

    def crear_interfaz(self):

        tk.Label(
            self.root,
            text="CAZADOR DE CONTRASEÑAS",
            font=("Arial", 14, "bold"),
            bg="black",
            fg="gold"
        ).pack(pady=10)

        tk.Label(
            self.root,
            text="Longitud de clave:",
            bg="black",
            fg="white"
        ).pack()

        self.entry_longitud = tk.Entry(
            self.root,
            bg="#222222",
            fg="white",
            insertbackground="white"
        )

        self.entry_longitud.pack(pady=5)
        
        
        self.lbl_resultado = tk.Label(
            self.root,
            text="Aquí aparecerán los cofres abiertos...",
            bg="black",
            fg="green",
            font=("Arial", 11, "bold"),
            wraplength=400,
            justify="center"
        )

        self.lbl_resultado.place(x=50, y=470)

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
            pady=5,
            fill="x",
            padx=20
        )

        self.lbl_puntos = tk.Label(
            self.frame_stats,
            text="PUNTAJE TOTAL: 0",
            font=("Arial", 12, "bold"),
            bg="black",
            fg="cyan"
        )

        self.lbl_puntos.pack()

        self.lbl_contador = tk.Label(
            self.frame_stats,
            text=self.obtener_texto_stats(),
            justify="left",
            bg="black",
            fg="white"
        )

        self.lbl_contador.pack(pady=5)

        # Botón principal
        self.btn_generar = tk.Button(
            self.root,
            text="¡ABRIR COFRE!",
            command=self.jugar_ronda,
            bg="gold",
            fg="black",
            activebackground="#666666",
            activeforeground="white",
            width=15
        )

        self.btn_generar.place(x=185, y=300)
        self.btn_generar.bind("<Enter>", self.on_hover)

    def obtener_texto_stats(self):
        return (
            f"Cofres Abiertos:\n"
            f"• Comunes (+10): {self.stats['Común']}\n"
            f"• Raros (+25): {self.stats['Raro']}\n"
            f"• Legendarios (+50): {self.stats['Legendario']}\n"
            f"• Malditos (-20): {self.stats['Maldito']}"
        )

    def set_modo_normal(self):
        self.modo_aleatorio = False
        self.btn_generar.place(x=185, y=300)

        messagebox.showinfo(
            "Modo",
            "Modo Normal activado: El botón es estático."
        )

    def set_modo_aleatorio(self):
        self.modo_aleatorio = True

        messagebox.showinfo(
            "Modo",
            "Modo Aleatorio activado: ¡Caza el botón!"
        )

    def on_hover(self, event):
        if self.modo_aleatorio:
            nueva_x = random.randint(50, 350)
            nueva_y = random.randint(280, 400)

            self.btn_generar.place(
                x=nueva_x,
                y=nueva_y
            )

    def mostrar_about(self):
        info = (
            "FASE 5 - PROYECTO FINAL - PROGRAMACIÓN\n"
            "Juego: Cazador de Contraseñas\n"
            "Estudiante: Armando Guillermo Trout Garcia\n"
            "Grupo: 213023_470\n"
            "Ingeniería electrónica\n"
            "UNAD - ECBTI\n"
            "Versión: 1.0 - 2026\n"
        )

        messagebox.showinfo("Acerca de", info)

    def jugar_ronda(self):
        try:
            val = self.entry_longitud.get().strip()

            if not val.isdigit():
                raise DatoNoNumericoError(
                    "Ingrese un número entero."
                )

            obj = Contrasena(int(val))
            psw = obj.generar()

            if obj.validar(psw):
                winsound.Beep(1000, 200) 
                cofre = random.choice([
                    CofreComun(),
                    CofreRaro(),
                    CofreLegendario()
                ])
            else:
                winsound.Beep(400, 500)
                cofre = CofreMaldito()

            self.stats[cofre.tipo] += 1
            self.puntaje_total += cofre.puntos

            self.lbl_puntos.config(
                text=f"PUNTAJE TOTAL: {self.puntaje_total}"
            )

            self.lbl_contador.config(
                text=self.obtener_texto_stats()
            )
            
            

            self.lbl_resultado.config(
                text=f"¡Abriste un Cofre {cofre.tipo}!\n\n"
                     f"Clave Generada:\n{psw}"
            )

        except Exception as e:
            messagebox.showerror("Error", str(e))

# ==========================================
# MAIN
# ==========================================
if __name__ == "__main__":
    root = tk.Tk()
    app = JuegoCazador(root)
    root.mainloop()