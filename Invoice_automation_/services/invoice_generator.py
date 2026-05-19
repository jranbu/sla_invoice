from docx import Document
from docx.shared import Inches
from docx.shared import Pt
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
import os


def generate_invoice(profile, result):

    # --------------------------------
    # Create Word Document
    # --------------------------------
    doc = Document()

    # --------------------------------
    # Title
    # --------------------------------
    title = doc.add_heading(
        "SLA Invoice Report",
        level=1
    )

    title.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER

    # --------------------------------
    # Company / Project Info
    # --------------------------------
    project_para = doc.add_paragraph()

    project_para.add_run(
        f"Profile Type: {profile}\n"
    ).bold = True

    project_para.add_run(
        f"Month: {result.get('month', 'N/A')}\n"
    )

    # --------------------------------
    # Add Space
    # --------------------------------
    doc.add_paragraph("")

    # --------------------------------
    # SLA Summary Table
    # --------------------------------
    table = doc.add_table(
        rows=1,
        cols=2
    )

    table.style = "Table Grid"

    # Header Row
    hdr_cells = table.rows[0].cells

    hdr_cells[0].text = "Metric"

    hdr_cells[1].text = "Value"

    # --------------------------------
    # Add Result Rows
    # --------------------------------
    for key, value in result.items():

        row_cells = table.add_row().cells

        row_cells[0].text = str(key)

        row_cells[1].text = str(value)

    # --------------------------------
    # Footer
    # --------------------------------
    doc.add_paragraph("")

    footer = doc.add_paragraph(
        "This document was generated automatically by SLA Invoice Automation System."
    )

    footer.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER

    # --------------------------------
    # Create outputs folder
    # --------------------------------
    os.makedirs("outputs", exist_ok=True)

    # --------------------------------
    # File Name
    # --------------------------------
    file_name = (
        f"{profile}_Invoice.docx"
    )

    output_path = os.path.join(
        "outputs",
        file_name
    )

    # --------------------------------
    # Save Document
    # --------------------------------
    doc.save(output_path)

    return output_path