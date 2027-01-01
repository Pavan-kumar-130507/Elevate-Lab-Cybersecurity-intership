import os
from datetime import datetime

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from reportlab.lib.styles import getSampleStyleSheet


def export_incident_report(alerts, output_path):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    document = SimpleDocTemplate(
        output_path,
        pagesize=A4
    )

    styles = getSampleStyleSheet()
    elements = []

    elements.append(
        Paragraph("Security Incident Report", styles["Title"])
    )

    elements.append(Spacer(1, 15))

    elements.append(
        Paragraph(
            f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            styles["Normal"]
        )
    )

    elements.append(Spacer(1, 20))

    table_data = [
        ["IP Address", "Threat", "Count", "Severity"]
    ]

    for alert in alerts:
        table_data.append([
            alert.get("ip", ""),
            alert.get("threat", ""),
            str(alert.get("count", "")),
            alert.get("severity", "")
        ])

    if len(table_data) == 1:
        table_data.append(["-", "No alerts found", "-", "-"])

    table = Table(
        table_data,
        colWidths=[100, 190, 60, 80]
    )

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#26354A")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 8),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))

    elements.append(table)

    document.build(elements)

    return output_path
