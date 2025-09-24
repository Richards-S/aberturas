from tkinter import Frame, Label, Entry, Button, messagebox
from dao.facturas_dao import FacturaDAO

class FacturasDAO(FacturaDAO):
    def mostrar_formulario_facturas(parent):
        frame = Frame(parent, bg="#f4f4f4")
        frame.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)

        Label(frame, text="📄 Registrar Factura", font=("Arial", 14, "bold"), bg="#f4f4f4").grid(row=0, column=0, columnspan=2, pady=(0, 10))

        Label(frame, text="VentaID:", bg="#f4f4f4").grid(row=1, column=0, sticky="w")
        entry_venta = Entry(frame)
        entry_venta.grid(row=1, column=1, sticky="ew")

        Label(frame, text="EstadoPago (pendiente/pagado):", bg="#f4f4f4").grid(row=2, column=0, sticky="w")
        entry_estado = Entry(frame)
        entry_estado.grid(row=2, column=1, sticky="ew")

        Label(frame, text="MontoTotal:", bg="#f4f4f4").grid(row=3, column=0, sticky="w")
        entry_monto = Entry(frame)
        entry_monto.grid(row=3, column=1, sticky="ew")

        Label(frame, text="FechaEmision (YYYY-MM-DD):", bg="#f4f4f4").grid(row=4, column=0, sticky="w")
        entry_fecha = Entry(frame)
        entry_fecha.grid(row=4, column=1, sticky="ew")

        def guardar_factura():
            try:
                venta_id = int(entry_venta.get())
                estado = entry_estado.get().lower()
                monto = float(entry_monto.get())
                fecha = entry_fecha.get()

                if estado not in ("pendiente", "pagado"):
                    raise ValueError("⚠️ EstadoPago debe ser 'pendiente' o 'pagado'.")

                dao = FacturasDAO()
                dao.crear_factura(venta_id, estado, monto, fecha)
                messagebox.showinfo("✅ Factura registrada", "La factura fue creada correctamente.")
            except ValueError as e:
                messagebox.showerror("Error", str(e))
            except Exception as ex:
                messagebox.showerror("Error inesperado", str(ex))

        Button(frame, text="💾 Guardar factura", command=guardar_factura).grid(row=5, column=0, columnspan=2, pady=10)

        return frame