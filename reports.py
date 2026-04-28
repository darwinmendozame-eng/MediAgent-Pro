import csv
from patients import list_patients

from reportlab.lib.pagesizes import letter
from reportlab.platypus import (
    SimpleDocTemplate,
    Table,
    TableStyle,
    Paragraph,
    Spacer
)
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet


def export_patients_csv():
    patients = list_patients()

    file_name = "reporte_pacientes.csv"

    with open(file_name, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow([
            "ID",
            "Nombre",
            "Documento",
            "Edad",
            "Telefono",
            "EPS"
        ])

        for p in patients:
            writer.writerow(p)

    return file_name


def export_patients_pdf():
    patients = list_patients()

    file_name = "reporte_pacientes.pdf"

    doc = SimpleDocTemplate(
        file_name,
        pagesize=letter
    )

    styles = getSampleStyleSheet()

    elements = []

    title = Paragraph(
        "MEDIAGENT PRO - REPORTE PACIENTES",
        styles["Title"]
    )

    elements.append(title)
    elements.append(Spacer(1, 20))

    data = [
        [
            "ID",
            "Nombre",
            "Documento",
            "Edad",
            "Telefono",
            "EPS"
        ]
    ]

    for p in patients:
        data.append(list(p))

    table = Table(data)

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.green),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 1, colors.black),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ]))

    elements.append(table)

    doc.build(elements)

    return file_name