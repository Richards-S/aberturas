import tkinter as tk
from tkinter import messagebox
from models.usuarios import Usuario


class UsuarioForm(tk.Toplevel):
    """
    Formulario de alta/edición de usuario.
    Valida campos y ejecuta callback al guardar.
    """

    def __init__(self, master, on_save, usuario=None):
        super().__init__(master)
        self.title("Usuario")
        self.on_save = on_save
        self.usuario = usuario
        self.build_ui()
        if usuario:
            self.cargar_datos(usuario)

    def build_ui(self):
        # Tema oscuro y elegante
        bg = "#181c24"
        fg = "#f5f6fa"
        accent = "#00b894"
        font_label = ("Segoe UI", 15)
        font_entry = ("Segoe UI", 15)
        font_btn = ("Segoe UI", 15, "bold")
        self.configure(bg=bg)

        for i in range(7):
            self.grid_rowconfigure(i, pad=8)
        self.grid_columnconfigure(0, pad=12)
        self.grid_columnconfigure(1, pad=12)

        self.label_nombre = tk.Label(
            self, text="Nombre:", font=font_label, bg=bg, fg=fg
        )
        self.label_nombre.grid(row=0, column=0, sticky="e")
        self.entry_nombre = tk.Entry(
            self,
            font=font_entry,
            bg="#232946",
            fg=fg,
            insertbackground=fg,
            relief="flat",
            width=22,
        )
        self.entry_nombre.grid(row=0, column=1)

        self.label_apellido = tk.Label(
            self, text="Apellido:", font=font_label, bg=bg, fg=fg
        )
        self.label_apellido.grid(row=1, column=0, sticky="e")
        self.entry_apellido = tk.Entry(
            self,
            font=font_entry,
            bg="#232946",
            fg=fg,
            insertbackground=fg,
            relief="flat",
            width=22,
        )
        self.entry_apellido.grid(row=1, column=1)

        self.label_email = tk.Label(self, text="Email:", font=font_label, bg=bg, fg=fg)
        self.label_email.grid(row=2, column=0, sticky="e")
        self.entry_email = tk.Entry(
            self,
            font=font_entry,
            bg="#232946",
            fg=fg,
            insertbackground=fg,
            relief="flat",
            width=22,
        )
        self.entry_email.grid(row=2, column=1)

        self.label_rol = tk.Label(self, text="Rol:", font=font_label, bg=bg, fg=fg)
        self.label_rol.grid(row=3, column=0, sticky="e")
        self.combo_rol = tk.StringVar()
        self.entry_rol = tk.OptionMenu(
            self, self.combo_rol, "Administrador", "Vendedor", "Operario"
        )
        self.entry_rol.config(
            font=font_entry,
            bg="#232946",
            fg=fg,
            activebackground=accent,
            activeforeground=bg,
        )
        self.entry_rol.grid(row=3, column=1)

        self.label_estado = tk.Label(
            self, text="Estado:", font=font_label, bg=bg, fg=fg
        )
        self.label_estado.grid(row=4, column=0, sticky="e")
        self.combo_estado = tk.StringVar()
        self.entry_estado = tk.OptionMenu(
            self, self.combo_estado, "Activo", "Inactivo", "Bloqueado"
        )
        self.entry_estado.config(
            font=font_entry,
            bg="#232946",
            fg=fg,
            activebackground=accent,
            activeforeground=bg,
        )
        self.entry_estado.grid(row=4, column=1)

        self.label_password = tk.Label(
            self, text="Contraseña:", font=font_label, bg=bg, fg=fg
        )
        self.label_password.grid(row=5, column=0, sticky="e")
        self.entry_password = tk.Entry(
            self,
            show="*",
            font=font_entry,
            bg="#232946",
            fg=fg,
            insertbackground=fg,
            relief="flat",
            width=22,
        )
        self.entry_password.grid(row=5, column=1)

        self.btn_guardar = tk.Button(
            self,
            text="Guardar",
            command=self.guardar,
            font=font_btn,
            bg=accent,
            fg=bg,
            activebackground="#00cec9",
            activeforeground=bg,
            relief="flat",
            width=16,
            height=2,
            cursor="hand2",
        )
        self.btn_guardar.grid(row=6, column=0, columnspan=2, pady=14)

    def cargar_datos(self, usuario):
        self.entry_nombre.insert(0, usuario["Nombre"])
        self.entry_apellido.insert(0, usuario["Apellido"])
        self.entry_email.insert(0, usuario["Email"])
        self.combo_rol.set(usuario["Rol"])
        self.combo_estado.set(usuario["Estado"])

    def guardar(self):
        try:
            usuario = Usuario(
                nombre=self.entry_nombre.get(),
                apellido=self.entry_apellido.get(),
                email=self.entry_email.get(),
                telefono="",
                rol=self.combo_rol.get(),
                estado=self.combo_estado.get(),
                password_hash="",  # Se debe hashear y setear correctamente
                salt="",  # Generar salt
                fecha_creacion="",
                ultimo_acceso="",
            )
            # Validar contraseña si es nuevo
            if not self.usuario and not self.entry_password.get():
                raise ValueError("La contraseña es obligatoria para nuevos usuarios.")
        except Exception as e:
            messagebox.showerror("Error", str(e))
            return
        self.on_save(usuario)
        self.destroy()
