

def obtener_metrica_total_presupuestos(self):
    return self.conexion.execute("SELECT COUNT(*) FROM presupuestos").fetchone()[0]

def obtener_metrica_total_acumulado(self):
    return self.conexion.execute("SELECT SUM(total) FROM presupuestos").fetchone()[0]

def obtener_metrica_promedio(self):
    return self.conexion.execute("SELECT AVG(total) FROM presupuestos").fetchone()[0]

def obtener_metrica_ultima_fecha(self):
    return self.conexion.execute("SELECT MAX(fecha) FROM presupuestos").fetchone()[0]
