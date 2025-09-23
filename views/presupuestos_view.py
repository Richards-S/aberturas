import tkinter as tk
from tkinter import messagebox
from models.presupuestos import Presupuesto


class PresupuestoForm(tk.Toplevel):
    """
    Formulario de alta/edición de presupuesto.
    Valida campos y ejecuta callback al guardar.
    """

    def __init__(self, master, on_save, presupuesto=None):
        super().__init__(master)
        self.title("Presupuesto")
        self.on_save = on_save
        self.presupuesto = presupuesto
        self.build_ui()
        if presupuesto:
            self.cargar_datos(presupuesto)

    def build_ui(self):
        self.label_cliente = tk.Label(self, text="Cliente ID:")
        self.label_cliente.grid(row=0, column=0, sticky="e")
        self.entry_cliente = tk.Entry(self)
        self.entry_cliente.grid(row=0, column=1)

        self.label_usuario = tk.Label(self, text="Usuario ID:")
        self.label_usuario.grid(row=1, column=0, sticky="e")
        self.entry_usuario = tk.Entry(self)
        self.entry_usuario.grid(row=1, column=1)

        self.label_fecha_creacion = tk.Label(self, text="Fecha Creación:")
        self.label_fecha_creacion.grid(row=2, column=0, sticky="e")
        self.entry_fecha_creacion = tk.Entry(self)
        self.entry_fecha_creacion.grid(row=2, column=1)

        self.label_fecha_vencimiento = tk.Label(self, text="Fecha Vencimiento:")
        self.label_fecha_vencimiento.grid(row=3, column=0, sticky="e")
        self.entry_fecha_vencimiento = tk.Entry(self)
        self.entry_fecha_vencimiento.grid(row=3, column=1)

        self.label_estado = tk.Label(self, text="Estado:")
        self.label_estado.grid(row=4, column=0, sticky="e")
        self.combo_estado = tk.StringVar()
        self.entry_estado = tk.OptionMenu(
            self, self.combo_estado, "Pendiente", "Aprobado", "Rechazado", "Vencido"
        )
        self.entry_estado.grid(row=4, column=1)

        self.label_total = tk.Label(self, text="Total Estimado:")
        self.label_total.grid(row=5, column=0, sticky="e")
        self.entry_total = tk.Entry(self)
        self.entry_total.grid(row=5, column=1)

        self.label_obs = tk.Label(self, text="Observaciones:")
        self.label_obs.grid(row=6, column=0, sticky="e")
        self.entry_obs = tk.Entry(self)
        self.entry_obs.grid(row=6, column=1)

        self.btn_guardar = tk.Button(self, text="Guardar", command=self.guardar)
        self.btn_guardar.grid(row=7, column=0, columnspan=2, pady=10)

        # Botón para aprobar presupuesto si está pendiente
        self.btn_aprobar = tk.Button(
            self,
            text="Aprobar",
            command=self.aprobar_presupuesto,
            fg="white",
            bg="#00b894",
        )
        self.btn_aprobar.grid(row=8, column=0, columnspan=2, pady=6)
        self.btn_aprobar.config(
            state=(
                "normal"
                if (
                    self.presupuesto
                    and self.presupuesto.get("Estado", "Pendiente") == "Pendiente"
                )
                else "disabled"
            )
        )

    def aprobar_presupuesto(self):
        if not self.presupuesto:
            messagebox.showerror("Error", "No hay presupuesto cargado.")
            return
        if self.presupuesto.get("Estado") != "Pendiente":
            messagebox.showinfo(
                "No permitido", "Solo se puede aprobar un presupuesto pendiente."
            )
            return
        if not messagebox.askyesno(
            "Aprobar", "¿Está seguro de aprobar este presupuesto?"
        ):
            return
        # Actualizar estado en la base de datos
        try:
            from controllers.presupuestos_controller import actualizar_presupuesto

            actualizar_presupuesto(
                self.presupuesto["PresupuestoID"], {"Estado": "Aprobado"}
            )
            messagebox.showinfo("Aprobado", "Presupuesto aprobado correctamente.")
            self.destroy()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def cargar_datos(self, presupuesto):
        self.entry_cliente.insert(0, presupuesto["ClienteID"])
        self.entry_usuario.insert(0, presupuesto["UsuarioID"])
        self.entry_fecha_creacion.insert(0, presupuesto["FechaCreacion"])
        self.entry_fecha_vencimiento.insert(0, presupuesto["FechaVencimiento"])
        self.combo_estado.set(presupuesto["Estado"])
        self.entry_total.insert(0, presupuesto["TotalEstimado"])
        self.entry_obs.insert(0, presupuesto["Observaciones"])

    def guardar(self):
        try:
            presupuesto = Presupuesto(
                cliente_id=self.entry_cliente.get(),
                usuario_id=self.entry_usuario.get(),
                fecha_creacion=self.entry_fecha_creacion.get(),
                fecha_vencimiento=self.entry_fecha_vencimiento.get(),
                estado=self.combo_estado.get(),
                total_estimado=self.entry_total.get(),
                observaciones=self.entry_obs.get(),
            )
        except Exception as e:
            messagebox.showerror("Error", str(e))
            return
        self.on_save(presupuesto)
        self.destroy()
