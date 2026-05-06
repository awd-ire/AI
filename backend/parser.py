import fitz  # PyMuPDF
import docx
import os
import uuid

def parse_pdf(content):
    text = ""
    try:
        with fitz.open(stream=content, filetype="pdf") as doc:
            for page in doc:
                text += page.get_text()
    except Exception:
        return ""
    return text


def parse_docx(content):
    filename = f"temp_{uuid.uuid4()}.docx"

    try:
        with open(filename, "wb") as f:
            f.write(content)

        doc = docx.Document(filename)
        text = "\n".join([p.text for p in doc.paragraphs])

    except Exception:
        text = ""
    finally:
        if os.path.exists(filename):
            os.remove(filename)

    return text


def parse_resume(content, filename):
    if filename.lower().endswith(".pdf"):
        return parse_pdf(content)
    elif filename.lower().endswith(".docx"):
        return parse_docx(content)
    else:
        return ""