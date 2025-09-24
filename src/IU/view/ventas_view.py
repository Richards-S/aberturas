from tkinter import Frame, Label, Entry, Button, messagebox
from dao.ventas_dao import VentaDAO

    
class VentasDAO(VentaDAO):
    def mostrar_formulario_ventas(parent):
        frame = Frame(parent, bg="#f4f4f4")
        frame.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)

        Label(frame, text="🧾 Registrar Venta", font=("Arial", 14, "bold"), bg="#f4f4f4").grid(row=0, column=0, columnspan=2, pady=(0, 10))

        Label(frame, text="PresupuestoID:", bg="#f4f4f4").grid(row=1, column=0, sticky="w")
        entry_presupuesto = Entry(frame)
        entry_presupuesto.grid(row=1, column=1, sticky="ew")

        Label(frame, text="Fecha (YYYY-MM-DD):", bg="#f4f4f4").grid(row=2, column=0, sticky="w")
        entry_fecha = Entry(frame)
        entry_fecha.grid(row=2, column=1, sticky="ew")

        Label(frame, text="Total:", bg="#f4f4f4").grid(row=3, column=0, sticky="w")
        entry_total = Entry(frame)
        entry_total.grid(row=3, column=1, sticky="ew")

        def guardar_venta():
            try:
                presupuesto_id = int(entry_presupuesto.get())
                fecha = entry_fecha.get()
                total = float(entry_total.get())

                dao = VentasDAO()
                dao.crear_venta(presupuesto_id, fecha, total)
                messagebox.showinfo("✅ Venta registrada", "La venta fue creada correctamente.")
            except ValueError as e:
                messagebox.showerror("Error", str(e))
            except Exception as ex:
                messagebox.showerror("Error inesperado", str(ex))

        Button(frame, text="💾 Guardar venta", command=guardar_venta).grid(row=4, column=0, columnspan=2, pady=10)

        return frame