from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4

def generate_pdf(text, filename="optimized_resume.pdf"):
    doc = SimpleDocTemplate(filename, pagesize=A4)

    styles = getSampleStyleSheet()
    style = styles["Normal"]

    content = []

    # Split into lines (simulate structure)
    lines = text.split("\n")

    for line in lines:
        if line.strip():
            content.append(Paragraph(line, style))
            content.append(Spacer(1, 5))

    doc.build(content)

    return filename