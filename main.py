import tkinter as tk
from tkinter import messagebox
import random
import string

# ==========================================
# 1. EXCEPCIONES PERSONALIZADAS [3]
# ==========================================
class LongitudInvalidaError(Exception):
    """Se lanza si la longitud es menor a 8."""
    pass

class DatoNoNumericoError(Exception):
    """Se lanza si la entrada no es un número entero."""
    pass

# ==========================================
# 2. CLASE CONTRASEÑA [3]
# ==========================================
class Contrasena:
    def __init__(self, longitud):
        self.longitud = longitud
        self.caracteres_especiales = "¿¡?=)(/¨*+-%&$#!."
        self.valor = ""

    def validar(self, psw):
        """Verifica los requisitos obligatorios de la guía [6]."""
        condiciones = [
            any(c.isupper() for c in psw),                         # Una mayúscula
            any(c.islower() for c in psw),                         # Una minúscula
            any(c.isdigit() for c in psw),                         # Un número
            any(c in self.caracteres_especiales for c in psw),     # Un especial
            len(set(psw)) == len(psw),                             # Sin repetidos
            len(psw) >= 8                                          # Mínimo 8
        ]
        return all(condiciones)

    def generar(self):
        """Genera una clave aleatoria sin orden predecible [6]."""
        if self.longitud < 8:
            raise LongitudInvalidaError("¡Error! La longitud mínima debe ser 8.")

        # Garantizar un carácter de cada tipo requerido
        pool = [
            random.choice(string.ascii_uppercase),
            random.choice(string.ascii_lowercase),
            random.choice(string.digits),
            random.choice(self.caracteres_especiales)
        ]

        # Completar hasta la longitud deseada con caracteres únicos
        todos = string.ascii_letters + string.digits + self.caracteres_especiales
        while len(pool) < self.longitud:
            car = random.choice(todos)
            if car not in pool:
                pool.append(car)

        random.shuffle(pool)  # Aleatoriedad total [6]
        self.valor = "".join(pool)
        return self.valor

# ==========================================
# 3. CLASE COFRE (HERENCIA Y POLIMORFISMO) [3]
# ==========================================
class Cofre:
    def __init__(self, tipo, puntos):
        self.tipo = tipo
        self.puntos = puntos

class CofreComun(Cofre):
    def __init__(self): super().__init__("Común", 10)

class CofreRaro(Cofre):
    def __init__(self): super().__init__("Raro", 25)

class CofreLegendario(Cofre):
    def __init__(self): super().__init__("Legendario", 50)

class CofreMaldito(Cofre):
    def __init__(self): super().__init__("- Maldito -", -20)

# ==========================================
# 4. CLASE JUEGOCAZADOR (INTERFAZ GRÁFICA) [4]
# ==========================================
class JuegoCazador:
    def __init__(self, root):
        self.root = root
        self.root.title("Cazador de Contraseñas - UNAD Fase 5")
        self.root.geometry("400x450")
        self.puntaje_total = 0
        
        # Componentes de la Interfaz
        tk.Label(root, text="CAZADOR DE CONTRASEÑAS", font=("Arial", 14, "bold")).pack(pady=10)
        
        tk.Label(root, text="Ingrese longitud de la clave (mín 8):").pack()
        self.entry_longitud = tk.Entry(root)
        self.entry_longitud.pack(pady=5)
        
        self.btn_generar = tk.Button(root, text="¡Abrir Cofre!", command=self.jugar_ronda, bg="gold")
        self.btn_generar.pack(pady=10)
        
        self.lbl_psw = tk.Label(root, text="Contraseña: ---", fg="blue")
        self.lbl_psw.pack()
        
        self.lbl_cofre = tk.Label(root, text="Cofre: Ninguno", font=("Arial", 10, "italic"))
        self.lbl_cofre.pack(pady=5)
        
        self.lbl_puntos = tk.Label(root, text="Puntaje Total: 0", font=("Arial", 12, "bold"))
        self.lbl_puntos.pack(pady=10)
        
        tk.Button(root, text="Salir del Juego", command=root.quit, bg="red", fg="white").pack(side="bottom", pady=20)

    def jugar_ronda(self):
        try:
            # Validar entrada no numérica [3]
            valor_input = self.entry_longitud.get()
            if not valor_input.isdigit():
                raise DatoNoNumericoError("Debe ingresar un número entero.")

            longitud = int(valor_input)
            obj_psw = Contrasena(longitud)
            password = obj_psw.generar()
            
            # Validación de la contraseña generada [4]
            if obj_psw.validar(password):
                cofre = random.choice([CofreComun(), CofreRaro(), CofreLegendario()])
                self.lbl_psw.config(text=f"Contraseña: {password}", fg="green")
            else:
                # Si por algún motivo fallara la validación, se asigna el maldito [3]
                cofre = CofreMaldito()
                self.lbl_psw.config(text=f"Contraseña: {password} (INVÁLIDA)", fg="red")

            # Actualizar puntaje y UI
            self.puntaje_total += cofre.puntos
            self.lbl_cofre.config(text=f"¡Obtuviste un Cofre {cofre.tipo}! ({cofre.puntos} pts)")
            self.lbl_puntos.config(text=f"Puntaje Total: {self.puntaje_total}")

        except LongitudInvalidaError as e:
            messagebox.showerror("Error de Longitud", str(e))
        except DatoNoNumericoError as e:
            messagebox.showwarning("Dato Inválido", str(e))
        except Exception as e:
            messagebox.showerror("Error Inesperado", f"Ocurrió algo: {e}")
            

# ==========================================
# INICIO DE LA APLICACIÓN
# ==========================================
if __name__ == "__main__":
    root = tk.Tk()
    app = JuegoCazador(root)
    root.mainloop()