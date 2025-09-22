import tkinter as tk
from tkinter import messagebox
from controllers.usuarios_controller import obtener_usuario_por_email
import hashlib

class LoginView(tk.Frame):
	"""
	Vista de Login para el sistema de aberturas.
	Valida usuario y contraseña, muestra mensajes de error y redirige al dashboard si es exitoso.
	"""
	def __init__(self, master, on_login_success=None):
		super().__init__(master)
		self.master = master
		self.on_login_success = on_login_success
		self.build_ui()
		self.cargar_sesion() 


	def build_ui(self):
		# Tema oscuro y elegante
		bg = "#181c24"
		fg = "#f5f6fa"
		accent = "#00b894"
		font_title = ("Segoe UI", 28, "bold")
		font_label = ("Segoe UI", 16)
		font_entry = ("Segoe UI", 16)
		font_btn = ("Segoe UI", 16, "bold")
		self.configure(bg=bg)

		self.label_title = tk.Label(self, text="Iniciar Sesión", font=font_title, bg=bg, fg=accent)
		self.label_title.pack(pady=30)

		self.label_email = tk.Label(self, text="Email:", font=font_label, bg=bg, fg=fg)
		self.label_email.pack()
		self.entry_email = tk.Entry(self, font=font_entry, bg="#232946", fg=fg, insertbackground=fg, relief="flat", width=28)
		self.entry_email.pack(pady=8)

		self.label_password = tk.Label(self, text="Contraseña:", font=font_label, bg=bg, fg=fg)
		self.label_password.pack()
		self.entry_password = tk.Entry(self, show="*", font=font_entry, bg="#232946", fg=fg, insertbackground=fg, relief="flat", width=28)
		self.entry_password.pack(pady=8)

		self.var_recordarme = tk.BooleanVar()
		self.chk_recordarme = tk.Checkbutton(self, text="Recordarme", variable=self.var_recordarme, bg=bg, fg=accent, font=font_label, selectcolor=bg, activebackground=bg, activeforeground=accent)
		self.chk_recordarme.pack(pady=4)

		self.btn_login = tk.Button(self, text="Ingresar", command=self.login, font=font_btn, bg=accent, fg=bg, activebackground="#00cec9", activeforeground=bg, relief="flat", width=18, height=2, cursor="hand2")
		self.btn_login.pack(pady=16)

		self.btn_registro = tk.Button(self, text="Registrarse", command=self.abrir_registro, font=font_btn, bg="#232946", fg=accent, activebackground=accent, activeforeground=bg, relief="flat", width=18, height=2, cursor="hand2")
		self.btn_registro.pack(pady=6)

		self.btn_reset = tk.Button(self, text="¿Olvidó su contraseña?", command=self.abrir_reset_password, font=font_label, bg=bg, fg="#636e72", activebackground=bg, activeforeground=accent, relief="flat", cursor="hand2")
		self.btn_reset.pack(pady=6)

	def abrir_reset_password(self):
		win = tk.Toplevel(self)
		win.title("Recuperar Contraseña")
		win.geometry("350x250")
		tk.Label(win, text="Email:").pack()
		entry_email = tk.Entry(win)
		entry_email.pack()
		tk.Label(win, text="Nueva contraseña:").pack()
		entry_password = tk.Entry(win, show="*")
		entry_password.pack()
		tk.Label(win, text="Repetir contraseña:").pack()
		entry_password2 = tk.Entry(win, show="*")
		entry_password2.pack()

		def resetear():
			from controllers.usuarios_controller import obtener_usuario_por_email, resetear_password
			from utils.auditoria import registrar_evento_auditoria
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

		tk.Button(win, text="Restablecer", command=resetear).pack(pady=15)

	def abrir_registro(self):
		win = tk.Toplevel(self)
		win.title("Registro de Usuario")
		win.geometry("350x400")
		# Campos de registro
		tk.Label(win, text="Nombre:").pack()
		entry_nombre = tk.Entry(win)
		entry_nombre.pack()
		tk.Label(win, text="Apellido:").pack()
		entry_apellido = tk.Entry(win)
		entry_apellido.pack()
		tk.Label(win, text="Email:").pack()
		entry_email = tk.Entry(win)
		entry_email.pack()
		tk.Label(win, text="Teléfono:").pack()
		entry_telefono = tk.Entry(win)
		entry_telefono.pack()
		tk.Label(win, text="Contraseña:").pack()
		entry_password = tk.Entry(win, show="*")
		entry_password.pack()
		tk.Label(win, text="Repetir Contraseña:").pack()
		entry_password2 = tk.Entry(win, show="*")
		entry_password2.pack()
		tk.Label(win, text="Rol:").pack()
		rol_var = tk.StringVar(value="Vendedor")
		tk.OptionMenu(win, rol_var, "Vendedor", "Operario").pack()

		def registrar():
			from controllers.usuarios_controller import crear_usuario, obtener_usuario_por_email
			from models.usuarios import Usuario
			from utils.auditoria import registrar_evento_auditoria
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

		tk.Button(win, text="Registrar", command=registrar).pack(pady=15)

	def login(self):
		import json, os
		from utils.auditoria import registrar_evento_auditoria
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

	def pack(self, *args, **kwargs):
		self.cargar_sesion()
		super().pack(*args, **kwargs)
