import tkinter as tk
from tkinter import messagebox

# Preguntas y respuestas
preguntas = [
    {
        "pregunta": "¿Cuál es el país más grande del mundo por superficie?",
        "opciones": ["China", "Estados Unidos", "Rusia", "Canadá"],
        "respuesta": "Rusia"
    },
    {
        "pregunta": "¿Quién escribió 'Cien años de soledad'?",
        "opciones": ["Mario Vargas Llosa", "Gabriel García Márquez", "Pablo Neruda", "Isabel Allende"],
        "respuesta": "Gabriel García Márquez"
    },
    {
        "pregunta": "¿Cuál es el elemento químico con el símbolo 'O'?",
        "opciones": ["Oro", "Oxígeno", "Osmio", "Óxido"],
        "respuesta": "Oxígeno"
    },
    {
        "pregunta": "¿En qué año llegó el hombre a la Luna?",
        "opciones": ["1965", "1969", "1972", "1959"],
        "respuesta": "1969"
    },
    {
        "pregunta": "¿Cuál es la capital de Australia?",
        "opciones": ["Sídney", "Melbourne", "Canberra", "Brisbane"],
        "respuesta": "Canberra"
    },
    {
        "pregunta": "¿Qué instrumento mide los sismos?",
        "opciones": ["Barómetro", "Sismógrafo", "Anemómetro", "Telurómetro"],
        "respuesta": "Sismógrafo"
    },
    {
        "pregunta": "¿Cuál es el océano más grande del mundo?",
        "opciones": ["Atlántico", "Índico", "Ártico", "Pacífico"],
        "respuesta": "Pacífico"
    },
    {
        "pregunta": "¿Qué planeta es conocido como el planeta rojo?",
        "opciones": ["Venus", "Marte", "Júpiter", "Saturno"],
        "respuesta": "Marte"
    },
    {
        "pregunta": "¿Quién pintó la Mona Lisa?",
        "opciones": ["Miguel Ángel", "Leonardo da Vinci", "Rafael", "Donatello"],
        "respuesta": "Leonardo da Vinci"
    },
    {
        "pregunta": "¿Cuál es el idioma más hablado en el mundo?",
        "opciones": ["Inglés", "Español", "Chino mandarín", "Hindi"],
        "respuesta": "Chino mandarín"
    }
]

## Ventana de Login y Registro
class Login:
    def __init__(self):
        self.root = tk.Tk("Prueba de Trivia")
        self.root.title("LOGIN")
        self.root.geometry("300x350")
        self.root.configure(bg="#2c3e50")
        self.root.resizable(False, False)

        ##Diccionario de usuarios y contraseñas
        self.login = {
            "admin":"admin123"
        }
        ##Componentes Login
        self.title = tk.Label(
            self.root,
            text="Bienvenido a la Trivia",
            fg="white",
            bg="#2c3e50",
            font=("Arial", 18)
        ).pack(pady=10)

        self.lbl_user = tk.Label(
            self.root, 
            text="Nombre de Usuario:", 
            fg = "white",
            bg = "#2c3e50",
            font=("Arial", 12)
            ).pack(pady=10)
        
        ##Entrada para el nombre de usuario
        self.entry_user = tk.Entry(
            self.root,
            font=("Arial", 12),
        )
        self.entry_user.pack(pady=10)

        self.lbl_password = tk.Label(
            self.root, 
            text="Contraseña:", 
            fg = "white",
            bg = "#2c3e50",
            font=("Arial", 12)
            ).pack(pady=10)
        
        ##Entrada para el nombre de usuario
        self.entry_password = tk.Entry(
            self.root,
            show="*",
            font=("Arial", 12),
        )
        self.entry_password.pack(pady=10)

        ##Boton de Inicio
        self.btn_login = tk.Button(
            self.root,
            text="Iniciar Sesión",
            command=self.init_menu,
            bg="#3498db",
            fg="White",
            font=("Arial", 12)
        )
        self.btn_login.pack(pady=10)

        ##Boton de Registro
        self.btn_register = tk.Button(
            self.root,
            text="Registrar Usuario",
            command=self.register_user,
            bg="#3498db",
            fg="White",
            font=("Arial", 12)
        )
        self.btn_register.pack(pady=10)

    ## Metodo para inicar la trivia
    def init_menu(self):
        ## Validar compo Vacio
        if self.entry_user.get().strip() and self.entry_password.get().strip():
            user = self.entry_user.get()
            password = self.entry_password.get()
            ##Validar usaurio y contraseña
            if user in self.login and self.login[user] == password:
                ##Ingresa al juego
                self.root.destroy()
                self.root = tk.Tk()   
                self.app = MenuTrivia(self.root)
                self.root.mainLoop()
            
            else:
              messagebox.showerror("Error","Usuario o contraseña incorrecta.")
        else:
            messagebox.showwarning("Advertencia","Ingrese un nombre de usuario.")

    def register_user(self):
        ##Metodo para registrar un nuevo usuario
        new_user = self.entry_user.get().strip()
        new_password = self.entry_password.get().strip()

        ## Validar campos vacios
        if not new_user or not new_password:
            messagebox.showwarning("Advertencia", "Por favor, complete todos los campos.")
            return

        ## Validar si el usuario ya existe
        if new_user in self.login:
            messagebox.showerror("Error", "El usuario ya existe.")
        else:
            ## Agregar el nuevo usuario al diccionario
            self.login[new_user] = new_password    
            messagebox.showinfo("Éxito", "Usuario registrado exitosamente.")
    
## Ventana para el Menu de Trivia
class MenuTrivia:
    def __init__(self, root):
        self.root = root
        self.root.title("LOGIN")
        self.root.geometry("300x300")
        self.root.configure(bg="#2c3e50")

        ##Componentes Menu
        self.title = tk.Label(
            self.root,
            text="TRIVIA",
            fg="white",
            bg="#2c3e50",
            font=("Arial", 18)
            ).pack(pady=10)
        
        ## Botones del Menu
        self.btn_init = tk.Button(
            self.root,
            text="Iniciar Trivia",
            command=self.init_trivia,
            bg = "#25af43",
            fg = "white",
            font=("Arial", 12)
        )
        self.btn_init.pack(pady=10)

        self.btn_instructions = tk.Button(
            self.root,
            text = "Instrucciones",
            command=self.show_instructions,
            bg = "#775621",
            fg = "white",
            font=("Arial", 12)
        )
        self.btn_instructions.pack(pady=10)

        self.btn_credits = tk.Button(
            self.root,
            text="Creditos",
            command=self.show_credits,
            bg="#924c81",
            fg = "white",
            font=("Arial", 12)
        )
        self.btn_credits.pack(pady=10)

        self.btn_exit = tk.Button(
            self.root,
            text="Salir",
            command=self.root.quit,
            bg="#c0392b",
            fg = "white",
            font=("Arial", 12)
        )
        self.btn_exit.pack(pady=10)
    
    ## Metodo para iniciar la trivia
    def init_trivia(self):
        self.root.destroy()
        self.root = tk.Tk()
        self.app = TriviaApp(self.root)
        self.root.mainloop()

    ## Metodo para mostrar las instrucciones
    def show_instructions(self):
        instrucciones = (
            "1. La trivia consta de 10 preguntas de opción múltiple.\n"
            "2. Selecciona la respuesta correcta para cada pregunta.\n"
            "3. Al finalizar, recibirás tu puntaje y una evaluación de tu cultura general.\n"
            "4. ¡Diviértete y aprende algo nuevo!"
        )
        messagebox.showinfo("Instrucciones", instrucciones)
    
    ## Metodo para mostrar los creditos
    def show_credits(self):
        creditos = (
            "Desarrollado por: Tu Gerardo Arias\n"
            "Fecha: Agosto 2025\n"
            "Gracias por jugar"
        )
        messagebox.showinfo("Créditos", creditos)

##Ventana de Juego
class TriviaApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Trivia de Cultura General")
        self.puntaje = 0
        self.pregunta_actual = 0
        self.var_respuesta = tk.StringVar()
        self.crear_interfaz()

    def crear_interfaz(self):
        ## Configuracion de Preguntas
        self.lbl_pregunta = tk.Label(
            self.root,
            bg="#104dd1",
            text="", 
            wraplength=400,
            fg="white", 
            font=("Arial", 14))
        self.lbl_pregunta.pack(pady=20)

        ## Configuracion de Opciones
        self.opciones_frame = tk.Frame(self.root,)
        self.opciones_frame.pack()


        self.botones_opciones = []
        for _ in range(4):              #Rango de opciones
            btn = tk.Radiobutton(
                self.opciones_frame, 
                text="", 
                variable=self.var_respuesta,
                value="",
                font=("Arial", 12), 
                anchor="w", 
                justify="left")
            btn.pack(anchor="w")
            self.botones_opciones.append(btn)

        ## Boton Siguiente
        self.btn_siguiente = tk.Button(
            self.root,
            bg="#104dd1",
            font=("Arias", 12), 
            text="Siguiente",
            fg="white", 
            command=self.verificar_respuesta)
        self.btn_siguiente.pack(pady=20)

        self.mostrar_pregunta()

    ## Metodo para mostrar la pregunta actual
    def mostrar_pregunta(self):
        pregunta = preguntas[self.pregunta_actual]
        self.lbl_pregunta.config(text=pregunta["pregunta"])
        self.var_respuesta.set("")
        for i, opcion in enumerate(pregunta["opciones"]):
            self.botones_opciones[i].config(text=opcion, value=opcion)

    ## Metodo para verificar la respuesta seleccionada y para volver a iniciar el juego
    def verificar_respuesta(self):
        ##condicion para verificar si se selecciono una respuesta
        if self.var_respuesta.get() == "":
            messagebox.showwarning("Advertencia", "Por favor selecciona una respuesta.")
            return

        seleccion = self.var_respuesta.get()
        ## Verificar si la respuesta es correcta
        if seleccion == preguntas[self.pregunta_actual]["respuesta"]:
            self.puntaje += 1

        self.pregunta_actual += 1
        ## Verificar si hay más preguntas
        if self.pregunta_actual < len(preguntas):
            self.mostrar_pregunta()
        else:
            ## Mostrar el resultado final
            messagebox.showinfo("Resultado", f"Tu puntaje final es: {self.puntaje} de {len(preguntas)}")
            if self.puntaje <= 3:
                messagebox.showinfo("Cultura General", "Muy bajo. Necesitas mejorar tu cultura general.")
            elif 4 <= self.puntaje <= 7:
                messagebox.showinfo("Cultura General", "Regular. Tienes conocimientos básicos.") 
            else:
                messagebox.showinfo("Cultura General", "Excelente. Eres un experto en cultura general.")
            
            ## Preguntar si quiere volver a jugar
            try_again = messagebox.askyesno("Reintentar", "¿Quieres intentar de nuevo?")
            if try_again:
                self.puntaje = 0
                self.pregunta_actual = 0
                self.mostrar_pregunta()
            else:
                self.root.destroy()
                self.root = tk.Tk()   
                self.app = MenuTrivia(self.root)
                self.root.mainLoop()
            

# Ejecutar la aplicación
if __name__ == "__main__":
    login = Login()
    login.root.mainloop()
