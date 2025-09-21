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

        # Placeholder for sidebar and main content (to be implemented in next steps)
        # Sidebar will go here
        # Main content area will go here
