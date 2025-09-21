import tkinter as tk
from tkinter import ttk

class DashboardApp(tk.Tk):
	def __init__(self):
		super().__init__()
		self.title("Dashboard - Gestión de Aberturas")
		self.geometry("1200x700")
		self.configure(bg="#23272e")
		self.option_add("*Font", "Helvetica 10")
		self.option_add("*Background", "#23272e")
		self.option_add("*Foreground", "#fff")
		self.option_add("*Button.Background", "#393e46")
		self.option_add("*Button.Foreground", "#fff")
		self.option_add("*Entry.Background", "#393e46")
		self.option_add("*Entry.Foreground", "#fff")
		self.option_add("*Label.Background", "#23272e")
		self.option_add("*Label.Foreground", "#fff")

		# Layout principal responsive
		self.grid_rowconfigure(0, weight=1)
		self.grid_columnconfigure(1, weight=1)

		# Frame lateral izquierdo (menú)
		self.menu_frame = tk.Frame(self, bg="#23272e", width=220)
		self.menu_frame.grid(row=0, column=0, sticky="nswe")
		self.menu_frame.grid_propagate(False)

		# Frame central (contenido dinámico)
		self.content_frame = tk.Frame(self, bg="#23272e")
		self.content_frame.grid(row=0, column=1, sticky="nswe")
		self.content_frame.grid_rowconfigure(0, weight=1)
		self.content_frame.grid_columnconfigure(0, weight=1)

if __name__ == "__main__":
	app = DashboardApp()
	app.mainloop()
