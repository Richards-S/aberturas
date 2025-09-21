import sqlite3

def get_connection():
	"""
	Retorna una conexión a la base de datos SQLite del sistema.
	"""
	return sqlite3.connect("proyecto_aberturas.db")
