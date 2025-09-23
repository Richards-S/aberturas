from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from openpyxl import Workbook
import os


def exportar_presupuesto_pdf(presupuesto, detalles, ruta):
    c = canvas.Canvas(ruta, pagesize=letter)
    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, 750, f"Presupuesto #{presupuesto['PresupuestoID']}")
    c.setFont("Helvetica", 12)
    c.drawString(50, 730, f"Cliente: {presupuesto['ClienteID']}")
    c.drawString(50, 710, f"Fecha: {presupuesto['FechaCreacion']}")
    c.drawString(50, 690, f"Estado: {presupuesto['Estado']}")
    c.drawString(50, 670, f"Total: ${presupuesto['TotalEstimado']}")
    c.drawString(50, 650, "Detalle:")
    y = 630
    c.setFont("Helvetica", 10)
    for d in detalles:
        c.drawString(
            60,
            y,
            f"{d['TipoItem'].capitalize()} {d['ItemID']} x {d['Cantidad']} @ ${d['PrecioUnitario']} = ${d['Subtotal']}",
        )
        y -= 18
        if y < 50:
            c.showPage()
            y = 750
    c.save()


def exportar_presupuesto_excel(presupuesto, detalles, ruta):
    wb = Workbook()
    ws = wb.active
    ws.title = "Presupuesto"
    ws.append(["PresupuestoID", "ClienteID", "Fecha", "Estado", "Total"])
    ws.append(
        [
            presupuesto["PresupuestoID"],
            presupuesto["ClienteID"],
            presupuesto["FechaCreacion"],
            presupuesto["Estado"],
            presupuesto["TotalEstimado"],
        ]
    )
    ws.append([])
    ws.append(["TipoItem", "ItemID", "Cantidad", "PrecioUnitario", "Subtotal"])
    for d in detalles:
        ws.append(
            [
                d["TipoItem"],
                d["ItemID"],
                d["Cantidad"],
                d["PrecioUnitario"],
                d["Subtotal"],
            ]
        )
    wb.save(ruta)
