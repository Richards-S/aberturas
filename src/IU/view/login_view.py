
import os
import json
import tkinter as tk
from tkinter import messagebox
from scripts.auditoria import registrar_evento_auditoria
import hashlib
from controllers.usuarios_controller import obtener_usuario_por_email


class LoginView(tk.Frame):

    def __init__(self, master, on_login_success, **kwargs):
        super().__init__(master, bg="#181c24", **kwargs)
        self.on_login_success = on_login_success
        self.build_ui()

    # Construcción de la UI
    def build_ui(self):
        container = tk.Frame(self, bg="#181c24")
        container.grid(row=0, column=0, sticky="nsew")
        self.rowconfigure(0, weight=1)
        self.columnconfigure(0, weight=1)
        container.rowconfigure(0, weight=1)
        container.columnconfigure(0, weight=1)

        form_frame = tk.Frame(container, bg="#181c24")
        form_frame.grid(row=0, column=0, sticky="nsew", padx=100, pady=100)

        font_title = ("Segoe UI", 28, "bold")
        font_label = ("Segoe UI", 16)
        font_entry = ("Segoe UI", 16)
        font_btn = ("Segoe UI", 16, "bold")
        fg = "#f5f6fa"
        accent = "#00b894"

        tk.Label(form_frame, text="Iniciar Sesión", font=font_title, bg="#181c24", fg=accent).grid(row=0, column=0, pady=(20, 20))

        tk.Label(form_frame, text="Email:", font=font_label, bg="#181c24", fg=fg).grid(row=1, column=0, sticky="ew", padx=40)
        self.entry_email = tk.Entry(form_frame, font=font_entry, bg="#232946", fg=fg, insertbackground=fg, relief="flat")
        self.entry_email.grid(row=2, column=0, pady=8, padx=40, sticky="ew")

        tk.Label(form_frame, text="Contraseña:", font=font_label, bg="#181c24", fg=fg).grid(row=3, column=0, sticky="ew", padx=40)
        self.entry_password = tk.Entry(form_frame, show="*", font=font_entry, bg="#232946", fg=fg, insertbackground=fg, relief="flat")
        self.entry_password.grid(row=4, column=0, pady=8, padx=40, sticky="ew")

        self.btn_login = tk.Button(form_frame, text="Ingresar", command=self.validar_credenciales, font=font_btn,
                                   bg=accent, fg="#181c24", activebackground="#00cec9", activeforeground="#181c24",
                                   relief="flat", height=2, cursor="hand2")
        self.btn_login.grid(row=5, column=0, pady=16, padx=40, sticky="ew")

    # 🔐 Ventana de restablecimiento de contraseña
    def abrir_reset_password(self):
        win = tk.Toplevel(self)
        win.title("Recuperar Contraseña")
        win.geometry("350x250")
        tk.Label(win, text="Email:").grid()
        entry_email = tk.Entry(win)
        entry_email.grid()
        tk.Label(win, text="Nueva contraseña:").grid()
        entry_password = tk.Entry(win, show="*")
        entry_password.grid()
        tk.Label(win, text="Repetir contraseña:").grid()
        entry_password2 = tk.Entry(win, show="*")
        entry_password2.grid()

        def resetear():
            from controllers.usuarios_controller import resetear_password, obtener_usuario_por_email
            from scripts.auditoria import registrar_evento_auditoria
            import hashlib, os
            email = entry_email.get().strip()
            password = entry_password.get()
            password2 = entry_password2.get()
            if not (email and password and password2):
                messagebox.showerror("Error", "Todos los campos son obligatorios.")
                return
            if password != password2:
                messagebox.showerror("Error", "Las contraseñas no coinciden.")
                return
            usuario = obtener_usuario_por_email(email)
            if not usuario:
                messagebox.showerror("Error", "No existe un usuario con ese email.")
                return
            salt = os.urandom(8).hex()
            password_hash = hashlib.sha256((password + salt).encode()).hexdigest()
            resetear_password(email, password_hash, salt)
            registrar_evento_auditoria(usuario['UsuarioID'], "reset_password", f"Reset de contraseña para {email}")
            messagebox.showinfo("Listo", "Contraseña actualizada. Ya puede iniciar sesión.")
            win.destroy()

        tk.Button(win, text="Restablecer", command=resetear).grid(pady=15)

    # 📝 Ventana de registro de nuevo usuario
    def abrir_registro(self):
        win = tk.Toplevel(self)
        win.title("Registro de Usuario")
        win.geometry("350x400")
        # Campos de registro
        tk.Label(win, text="Nombre:").grid()
        entry_nombre = tk.Entry(win)
        entry_nombre.grid()
        tk.Label(win, text="Apellido:").grid()
        entry_apellido = tk.Entry(win)
        entry_apellido.grid()
        tk.Label(win, text="Email:").grid()
        entry_email = tk.Entry(win)
        entry_email.grid()
        tk.Label(win, text="Teléfono:").grid()
        entry_telefono = tk.Entry(win)
        entry_telefono.grid()
        tk.Label(win, text="Contraseña:").grid()
        entry_password = tk.Entry(win, show="*")
        entry_password.grid()
        tk.Label(win, text="Repetir Contraseña:").grid()
        entry_password2 = tk.Entry(win, show="*")
        entry_password2.grid()
        tk.Label(win, text="Rol:").grid()
        rol_var = tk.StringVar(value="Vendedor")
        tk.OptionMenu(win, rol_var, "Vendedor", "Operario").grid()

        def registrar():
            from controllers.usuarios_controller import crear_usuario, obtener_usuario_por_email
            from models.usuarios import Usuario
            from scripts.auditoria import registrar_evento_auditoria
            import hashlib, os, datetime
            nombre = entry_nombre.get().strip()
            apellido = entry_apellido.get().strip()
            email = entry_email.get().strip()
            telefono = entry_telefono.get().strip()
            password = entry_password.get()
            password2 = entry_password2.get()
            rol = rol_var.get()
            if not (nombre and apellido and email and password and password2):
                messagebox.showerror("Error", "Todos los campos son obligatorios.")
                return
            if password != password2:
                messagebox.showerror("Error", "Las contraseñas no coinciden.")
                return
            if obtener_usuario_por_email(email):
                messagebox.showerror("Error", "El email ya está registrado.")
                return
            salt = os.urandom(8).hex()
            password_hash = hashlib.sha256((password + salt).encode()).hexdigest()
            now = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            try:
                usuario = Usuario(nombre, apellido, email, telefono, rol, "Activo", password_hash, salt, now, now)
                crear_usuario(usuario)
                # Auditoría
                registrar_evento_auditoria(None, "registro", f"Usuario registrado: {email}")
                messagebox.showinfo("Registro exitoso", "Usuario registrado correctamente. Ya puede iniciar sesión.")
                win.destroy()
            except Exception as e:
                messagebox.showerror("Error", str(e))

        tk.Button(win, text="Registrar", command=registrar).grid(pady=15)

    # 🔐 Lógica de login
    def login(self):
        
        #------------MODO SIMULADO ----------------
        #aqui empieza el bloque del modo simulado
        from main import MODO_SIMULADO  # Asegurate de importar el flag
        email = self.entry_email.get().strip()
        password = self.entry_password.get().strip()

        if not email or not password:
            messagebox.showerror("Error", "Ingrese email y contraseña.")
            return

        # 🔁 Modo simulado: omite validaciones reales
        if MODO_SIMULADO:
            usuario = {
                "UsuarioID": 0,
                "Nombre": "Simulado",
                "Apellido": "Admin",
                "Email": email,
                "Estado": "Activo"
            }
            messagebox.showinfo("Bienvenido", f"Bienvenido {usuario['Nombre']} {usuario['Apellido']}")
        if self.var_recordarme.get():
            with open(".session.json", "w") as f:
                json.dump({"email": email, "token": usuario['PasswordHash']}, f)
        if self.on_login_success:
            self.on_login_success(usuario)

        # aquí termina el bloque del modo simulado
        
        
        
        #----- si está en modo simulado, omite todo y va directo al dashboard------                                  
        email = self.entry_email.get().strip()
        password = self.entry_password.get().strip()
        if not email or not password:
            messagebox.showerror("Error", "Ingrese email y contraseña.")
            return
        usuario = obtener_usuario_por_email(email)
        if not usuario:
            messagebox.showerror("Error", "Usuario no encontrado.")
            return
        # Validar hash de contraseña
        hash_input = hashlib.sha256((password + usuario['Salt']).encode()).hexdigest()
        if hash_input != usuario['PasswordHash']:
            messagebox.showerror("Error", "Contraseña incorrecta.")
            registrar_evento_auditoria(usuario.get('UsuarioID') if usuario else None, "login_fallido", f"Intento fallido para {email}")
            return
        if usuario['Estado'] != 'Activo':
            messagebox.showerror("Error", "Usuario inactivo o bloqueado.")
            registrar_evento_auditoria(usuario['UsuarioID'], "login_bloqueado", f"Intento login bloqueado para {email}")
            return
        # Persistencia de sesión
        if self.var_recordarme.get():
            try:
                with open(".session.json", "w") as f:
                    json.dump({"email": email, "token": usuario['PasswordHash']}, f)
                registrar_evento_auditoria(usuario['UsuarioID'], "login_recordarme", f"Login con recordarme para {email}")
            except Exception:
                pass
        else:
            if os.path.exists(".session.json"):
                os.remove(".session.json")
            registrar_evento_auditoria(usuario['UsuarioID'], "login", f"Login normal para {email}")
        messagebox.showinfo("Bienvenido", f"Bienvenido {usuario['Nombre']} {usuario['Apellido']}" )
        if self.on_login_success:
            self.on_login_success(usuario)           
        return
    
    # 💾 Cargar sesión si existe
    def cargar_sesion(self):
        import json, os
        if os.path.exists(".session.json"):
            try:
                with open(".session.json", "r") as f:
                    data = json.load(f)
                email = data.get("email", "")
                self.entry_email.insert(0, email)
                self.var_recordarme.set(True)
            except Exception:
                pass

    # 🧩 Override del método grid para cargar sesión al mostrar el frame
    def grid(self, *args, **kwargs):
        self.cargar_sesion()
        super().grid(*args, **kwargs)
