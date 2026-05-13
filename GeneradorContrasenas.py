import tkinter as tk
from tkinter import ttk, messagebox
import random
import string
import pyperclip

class GeneradorContrasenas:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Generador de Contraseñas Seguras")
        self.ventana.geometry("550x700")
        self.ventana.resizable(False, False)
        self.ventana.configure(bg='#1a1a2e')

        self.longitud = tk.IntVar(value=12)
        self.usar_mayusculas = tk.BooleanVar(value=True)
        self.usar_minusculas = tk.BooleanVar(value=True)
        self.usar_numeros = tk.BooleanVar(value=True)
        self.usar_simbolos = tk.BooleanVar(value=True)
        self.excluir_similares = tk.BooleanVar(value=False)
        self.contraseña_generada = tk.StringVar()
        
        self.caracteres_similares = 'il1Lo0O'
        
        self.crear_interfaz()
        self.generar_contraseña()
    
    def crear_interfaz(self):
        """Crear todos los elementos de la ventana"""

        marco_principal = tk.Frame(self.ventana, bg='#1a1a2e')
        marco_principal.pack(expand=True, fill='both', padx=20, pady=20)

        titulo = tk.Label(
            marco_principal,
            text="🔐 GENERADOR DE CONTRASEÑAS",
            font=('Arial', 18, 'bold'),
            bg='#1a1a2e',
            fg='#e94560',
            pady=10
        )
        titulo.pack()

        subtitulo = tk.Label(
            marco_principal,
            text="Crea contraseñas seguras y difíciles de adivinar",
            font=('Arial', 10),
            bg='#1a1a2e',
            fg='#a8a8b5'
        )
        subtitulo.pack(pady=(0, 20))

        marco_contrasena = tk.Frame(marco_principal, bg='#0f3460', relief=tk.RAISED, bd=2)
        marco_contrasena.pack(fill='x', pady=(0, 20))
        
        self.display_contrasena = tk.Entry(
            marco_contrasena,
            textvariable=self.contraseña_generada,
            font=('Courier', 16, 'bold'),
            bg='#0f3460',
            fg='#e94560',
            relief=tk.FLAT,
            justify='center',
            readonlybackground='#0f3460',
            state='readonly'
        )
        self.display_contrasena.pack(fill='x', padx=15, pady=15, ipady=10)

        marco_botones_accion = tk.Frame(marco_principal, bg='#1a1a2e')
        marco_botones_accion.pack(fill='x', pady=(0, 20))
        
        btn_copiar = tk.Button(
            marco_botones_accion,
            text="📋 COPIAR",
            font=('Arial', 11, 'bold'),
            bg='#e94560',
            fg='white',
            activebackground='#c73d54',
            activeforeground='white',
            relief=tk.RAISED,
            bd=0,
            padx=20,
            pady=10,
            cursor='hand2',
            command=self.copiar_contraseña
        )
        btn_copiar.pack(side='left', expand=True, fill='x', padx=(0, 5))
        
        btn_regenerar = tk.Button(
            marco_botones_accion,
            text="🔄 REGENERAR",
            font=('Arial', 11, 'bold'),
            bg='#533483',
            fg='white',
            activebackground='#3a2360',
            activeforeground='white',
            relief=tk.RAISED,
            bd=0,
            padx=20,
            pady=10,
            cursor='hand2',
            command=self.generar_contraseña
        )
        btn_regenerar.pack(side='right', expand=True, fill='x', padx=(5, 0))

        marco_controles = tk.Frame(marco_principal, bg='#16213e', relief=tk.GROOVE, bd=1)
        marco_controles.pack(fill='both', expand=True, pady=(0, 20))

        tk.Label(
            marco_controles,
            text="⚙️ CONFIGURACIÓN",
            font=('Arial', 14, 'bold'),
            bg='#16213e',
            fg='#e94560',
            pady=10
        ).pack()

        marco_longitud = tk.Frame(marco_controles, bg='#16213e')
        marco_longitud.pack(fill='x', padx=20, pady=10)
        
        tk.Label(
            marco_longitud,
            text="Longitud de la contraseña:",
            font=('Arial', 11),
            bg='#16213e',
            fg='white'
        ).pack(side='left')
        
        self.label_longitud = tk.Label(
            marco_longitud,
            textvariable=self.longitud,
            font=('Arial', 12, 'bold'),
            bg='#16213e',
            fg='#e94560',
            width=5
        )
        self.label_longitud.pack(side='right')

        self.slider_longitud = tk.Scale(
            marco_controles,
            from_=4,
            to=32,
            orient='horizontal',
            variable=self.longitud,
            bg='#16213e',
            fg='white',
            highlightbackground='#16213e',
            troughcolor='#0f3460',
            activebackground='#e94560',
            length=400,
            command=self.actualizar_longitud
        )
        self.slider_longitud.pack(pady=(0, 10))
        
        frame_checkboxes = tk.Frame(marco_controles, bg='#16213e')
        frame_checkboxes.pack(fill='x', padx=20, pady=10)

        col_izq = tk.Frame(frame_checkboxes, bg='#16213e')
        col_izq.pack(side='left', expand=True, fill='both')
        
        cb_mayusculas = tk.Checkbutton(
            col_izq,
            text="Letras mayúsculas (A-Z)",
            variable=self.usar_mayusculas,
            bg='#16213e',
            fg='white',
            selectcolor='#16213e',
            activebackground='#16213e',
            activeforeground='white',
            font=('Arial', 10),
            command=self.generar_contraseña
        )
        cb_mayusculas.pack(anchor='w', pady=5)
        
        cb_numeros = tk.Checkbutton(
            col_izq,
            text="Números (0-9)",
            variable=self.usar_numeros,
            bg='#16213e',
            fg='white',
            selectcolor='#16213e',
            activebackground='#16213e',
            activeforeground='white',
            font=('Arial', 10),
            command=self.generar_contraseña
        )
        cb_numeros.pack(anchor='w', pady=5)

        col_der = tk.Frame(frame_checkboxes, bg='#16213e')
        col_der.pack(side='right', expand=True, fill='both')
        
        cb_minusculas = tk.Checkbutton(
            col_der,
            text="Letras minúsculas (a-z)",
            variable=self.usar_minusculas,
            bg='#16213e',
            fg='white',
            selectcolor='#16213e',
            activebackground='#16213e',
            activeforeground='white',
            font=('Arial', 10),
            command=self.generar_contraseña
        )
        cb_minusculas.pack(anchor='w', pady=5)
        
        cb_simbolos = tk.Checkbutton(
            col_der,
            text="Símbolos (!@#$%^&*)",
            variable=self.usar_simbolos,
            bg='#16213e',
            fg='white',
            selectcolor='#16213e',
            activebackground='#16213e',
            activeforeground='white',
            font=('Arial', 10),
            command=self.generar_contraseña
        )
        cb_simbolos.pack(anchor='w', pady=5)
        
        cb_excluir = tk.Checkbutton(
            marco_controles,
            text="Excluir caracteres similares (i, l, 1, L, o, 0, O)",
            variable=self.excluir_similares,
            bg='#16213e',
            fg='white',
            selectcolor='#16213e',
            activebackground='#16213e',
            activeforeground='white',
            font=('Arial', 10),
            command=self.generar_contraseña
        )
        cb_excluir.pack(anchor='w', padx=20, pady=10)
        
        marco_seguridad = tk.Frame(marco_principal, bg='#1a1a2e')
        marco_seguridad.pack(fill='x', pady=(0, 10))
        
        tk.Label(
            marco_seguridad,
            text="Nivel de seguridad:",
            font=('Arial', 11),
            bg='#1a1a2e',
            fg='white'
        ).pack(side='left', padx=(0, 10))
        
        self.label_seguridad = tk.Label(
            marco_seguridad,
            text="",
            font=('Arial', 11, 'bold'),
            bg='#1a1a2e'
        )
        self.label_seguridad.pack(side='left')
        
        self.barra_seguridad = ttk.Progressbar(
            marco_principal,
            length=400,
            mode='determinate',
            style='seguro.Horizontal.TProgressbar'
        )
        self.barra_seguridad.pack(pady=(0, 20))
        
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('seguro.Horizontal.TProgressbar', 
                       background='#e94560',
                       troughcolor='#0f3460',
                       bordercolor='#1a1a2e',
                       lightcolor='#e94560',
                       darkcolor='#e94560')
        
        marco_consejos = tk.Frame(marco_principal, bg='#0f3460', relief=tk.SUNKEN, bd=1)
        marco_consejos.pack(fill='x')
        
        tk.Label(
            marco_consejos,
            text="💡 CONSEJOS DE SEGURIDAD:",
            font=('Arial', 10, 'bold'),
            bg='#0f3460',
            fg='#e94560',
            pady=5
        ).pack()
        
        consejos = [
            "• Usa contraseñas diferentes para cada cuenta",
            "• Activa la autenticación de dos factores cuando sea posible",
            "• No compartas tus contraseñas con nadie",
            "• Cambia tus contraseñas importantes cada 3-6 meses"
        ]
        
        for consejo in consejos:
            tk.Label(
                marco_consejos,
                text=consejo,
                font=('Arial', 9),
                bg='#0f3460',
                fg='#a8a8b5',
                anchor='w'
            ).pack(fill='x', padx=10, pady=2)
    
    def actualizar_longitud(self, valor):
        """Actualizar el label de longitud cuando se mueve el slider"""
        self.longitud.set(int(float(valor)))
        self.generar_contraseña()
    
    def obtener_caracteres(self):
        """Obtener los caracteres permitidos según las opciones seleccionadas"""
        caracteres = ""
        
        if self.usar_mayusculas.get():
            caracteres += string.ascii_uppercase
        if self.usar_minusculas.get():
            caracteres += string.ascii_lowercase
        if self.usar_numeros.get():
            caracteres += string.digits
        if self.usar_simbolos.get():
            caracteres += "!@#$%^&*()_+-=[]{}|;:,.<>?"
        
        if self.excluir_similares.get():
            for char in self.caracteres_similares:
                caracteres = caracteres.replace(char, '')
        
        return caracteres
    
    def calcular_seguridad(self, contrasena):
        """Calcular el nivel de seguridad de la contraseña"""
        puntuacion = 0
        
        if len(contrasena) >= 12:
            puntuacion += 2
        elif len(contrasena) >= 8:
            puntuacion += 1
        
        if any(c.isupper() for c in contrasena):
            puntuacion += 1
        if any(c.islower() for c in contrasena):
            puntuacion += 1
        if any(c.isdigit() for c in contrasena):
            puntuacion += 1
        if any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in contrasena):
            puntuacion += 2
        
        porcentaje = min(int((puntuacion / 7) * 100), 100)
        
        if porcentaje >= 80:
            nivel = "🔒 MUY SEGURA"
            color = "#27ae60"
        elif porcentaje >= 60:
            nivel = "⚠️ SEGURA"
            color = "#f39c12"
        elif porcentaje >= 40:
            nivel = "⚠️ DÉBIL"
            color = "#e67e22"
        else:
            nivel = "❌ MUY DÉBIL"
            color = "#e74c3c"
        
        return porcentaje, nivel, color
    
    def generar_contraseña(self):
        """Generar una nueva contraseña"""
        caracteres = self.obtener_caracteres()
        
        if not caracteres:
            messagebox.showwarning("Advertencia", "Selecciona al menos un tipo de caracteres")
            self.contraseña_generada.set("")
            return
        
        longitud = self.longitud.get()
        contrasena = ''.join(random.choice(caracteres) for _ in range(longitud))
        
        if self.usar_mayusculas.get() and not any(c.isupper() for c in contrasena):
            contrasena = self.asegurar_caracter(contrasena, string.ascii_uppercase)
        if self.usar_minusculas.get() and not any(c.islower() for c in contrasena):
            contrasena = self.asegurar_caracter(contrasena, string.ascii_lowercase)
        if self.usar_numeros.get() and not any(c.isdigit() for c in contrasena):
            contrasena = self.asegurar_caracter(contrasena, string.digits)
        if self.usar_simbolos.get() and not any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in contrasena):
            contrasena = self.asegurar_caracter(contrasena, "!@#$%^&*()_+-=[]{}|;:,.<>?")
        
        self.contraseña_generada.set(contrasena)
        
        porcentaje, nivel, color = self.calcular_seguridad(contrasena)
        self.barra_seguridad['value'] = porcentaje
        self.label_seguridad.config(text=nivel, fg=color)
    
    def asegurar_caracter(self, contrasena, conjunto):
        """Asegurar que la contraseña tenga al menos un caracter del conjunto"""
        pos = random.randint(0, len(contrasena) - 1)
        nuevo_caracter = random.choice(conjunto)
        contrasena = contrasena[:pos] + nuevo_caracter + contrasena[pos+1:]
        return contrasena
    
    def copiar_contraseña(self):
        """Copiar la contraseña al portapapeles"""
        contrasena = self.contraseña_generada.get()
        if contrasena:
            pyperclip.copy(contrasena)
            messagebox.showinfo("Éxito", "¡Contraseña copiada al portapapeles!")
        else:
            messagebox.showwarning("Advertencia", "No hay contraseña para copiar")

if __name__ == "__main__":
    ventana = tk.Tk()
    app = GeneradorContrasenas(ventana)
    ventana.mainloop()