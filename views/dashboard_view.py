import tkinter as tk

class Dashboard(tk.Frame):
    def __init__(self, master=None, usuario=None, **kwargs):
        super().__init__(master, **kwargs)
        self.usuario = usuario
        self.pack(fill="both", expand=True)
        self.configure(bg="#222831")

        # Main dashboard frame (dark style)
        self.main_frame = tk.Frame(self, bg="#222831")
        self.main_frame.pack(fill="both", expand=True)

        # --- SIDEBAR WITH MENU AND SUBMENUS ---
        self.sidebar = tk.Frame(self.main_frame, width=200, bg="#23272e")
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        # Menu definitions: label and submenu actions
        self.menu_definitions = [
            ("Clientes",    ["Create", "Search", "List", "Update", "Delete"]),
            ("Facturas",    ["Create", "Search", "List", "Update", "Delete"]),
            ("Materiales",  ["Create", "Search", "List", "Update", "Delete"]),
            ("Presupuestos",["Create", "Search", "List", "Update", "Delete"]),
            ("Reportes",    ["Search", "List"]),
            ("Usuarios",    ["Create", "Search", "List", "Update", "Delete"]),
            ("Configuración",["Create", "Update", "Delete"]),
            ("Proveedores", ["Create", "Search", "List", "Update", "Delete"]),
            ("Productos",   ["Create", "Search", "List", "Update", "Delete"]),
        ]

        self.menu_buttons = []
        self.submenu_frames = []
        for idx, (label, actions) in enumerate(self.menu_definitions):
            btn = tk.Button(self.sidebar, text=label, font=("Helvetica", 11, "bold"), bg="#23272e", fg="#fff", activebackground="#393e46", activeforeground="#fff", relief="flat", anchor="w", command=lambda i=idx: self.toggle_submenu(i))
            btn.pack(fill="x", padx=10, pady=(6 if idx==0 else 2, 0))
            self.menu_buttons.append(btn)
            # Submenu frame (hidden by default)
            submenu = tk.Frame(self.sidebar, bg="#23272e")
            for action in actions:
                sub_btn = tk.Button(submenu, text=f"   {action}", font=("Helvetica", 10), bg="#23272e", fg="#b0b3b8", activebackground="#393e46", activeforeground="#fff", relief="flat", anchor="w", command=lambda l=label, a=action: self.menu_action(l, a))
                sub_btn.pack(fill="x", padx=30, pady=1)
            submenu.pack(fill="x", padx=0, pady=0)
            submenu.forget()  # Hide initially
            self.submenu_frames.append(submenu)

    def toggle_submenu(self, idx):
        # Hide all submenus except the selected one
        for i, submenu in enumerate(self.submenu_frames):
            if i == idx:
                if submenu.winfo_ismapped():
                    submenu.forget()
                else:
                    submenu.pack(after=self.menu_buttons[i], fill="x")
            else:
                submenu.forget()

    def menu_action(self, label, action):
        # Placeholder for submenu actions
        print(f"Selected: {label} - {action}")
