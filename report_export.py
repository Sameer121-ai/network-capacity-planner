import pandas as pd
from reportlab.lib.pagesizes import landscape, A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from datetime import datetime

def export_to_excel(recommendations, filename="capacity_plan.xlsx"):
    df = pd.DataFrame(recommendations)
    with pd.ExcelWriter(filename, engine="openpyxl") as writer:
        df.to_excel(writer, sheet_name="Capacity Plan", index=False)
    return filename

def export_to_pdf(recommendations, filename="capacity_plan.pdf"):
    doc = SimpleDocTemplate(filename, pagesize=landscape(A4))
    styles = getSampleStyleSheet()
    elements = []
    elements.append(Paragraph("Network Capacity Planning Report", styles["Title"]))
    elements.append(Paragraph(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}", styles["Normal"]))
    elements.append(Spacer(1, 12))
    headers = ["Site Name", "Region", "Device Type", "Capacity (Gbps)", "Traffic (Gbps)", "Utilization (%)", "Action", "Priority"]
    rows = [headers]
    for r in recommendations:
        rows.append([r["Site Name"], r["Region"], r["Device Type"], str(r["Total Capacity (Gbps)"]), str(r["Current Traffic (Gbps)"]), str(r["Utilization (%)"]), r["Action"], r["Priority"]])
    t = Table(rows, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.lightgrey]),
    ]))
    elements.append(t)
    doc.build(elements)
    return filename
