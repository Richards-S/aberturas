from openpyxl import Workbook


def exportar_factura_pdf(factura, ruta):
    from reportlab.lib.pagesizes import letter
    from reportlab.pdfgen import canvas
    from reportlab.lib import colors
    from reportlab.lib.utils import ImageReader
    import os

    c = canvas.Canvas(ruta, pagesize=letter)
    width, height = letter
    # Fondo con logo tenue
    logo_path = os.path.join(os.path.dirname(__file__), "../assets/logo_empresa.png")
    if os.path.exists(logo_path):
        logo = ImageReader(logo_path)
        c.saveState()
        c.translate(width / 2 - 150, height / 2 - 150)
        c.setFillAlpha(0.10)
        c.drawImage(logo, 0, 0, width=300, height=300, mask="auto")
        c.restoreState()
    # Encabezado profesional
    c.setFont("Times-Bold", 22)
    c.setFillColor(colors.HexColor("#1a237e"))
    c.drawString(50, 750, f"FACTURA")
    c.setFont("Times-Roman", 12)
    c.setFillColor(colors.black)
    c.drawString(400, 750, f"N°: {factura['FacturaID']}")
    c.line(50, 745, 560, 745)
    c.setFont("Times-Roman", 12)
    c.drawString(50, 720, f"Venta: {factura['VentaID']}")
    c.drawString(50, 700, f"Cliente: {factura['ClienteID']}")
    c.drawString(50, 680, f"Fecha Emisión: {factura['FechaEmision']}")
    c.drawString(50, 660, f"Estado: {factura['EstadoPago']}")
    c.drawString(50, 640, f"Total: ${factura['MontoTotal']}")
    c.drawString(50, 620, f"Método de pago: {factura['MetodoPago']}")
    c.setFont("Times-Italic", 11)
    c.setFillColor(colors.HexColor("#616161"))
    c.drawString(50, 600, f"Observaciones: {factura['Observaciones']}")
    c.save()


def exportar_factura_excel(factura, ruta):
    wb = Workbook()
    ws = wb.active
    ws.title = "Factura"
    ws.append(
        [
            "FacturaID",
            "VentaID",
            "ClienteID",
            "FechaEmision",
            "EstadoPago",
            "MontoTotal",
            "MetodoPago",
            "Observaciones",
        ]
    )
    ws.append(
        [
            factura["FacturaID"],
            factura["VentaID"],
            factura["ClienteID"],
            factura["FechaEmision"],
            factura["EstadoPago"],
            factura["MontoTotal"],
            factura["MetodoPago"],
            factura["Observaciones"],
        ]
    )
    wb.save(ruta)


def exportar_reporte_general_excel(nombre, columnas, filas, ruta):
    wb = Workbook()
    ws = wb.active
    ws.title = nombre
    ws.append(columnas)
    for fila in filas:
        ws.append(fila)
    wb.save(ruta)
