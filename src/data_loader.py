import os
import PyPDF2
from docx import Document

def extract_text_from_pdf(path):
    text = ""
    with open(path, "rb") as file:
        pdf = PyPDF2.PdfReader(file)
        for page in pdf.pages:
            text += page.extract_text() or ""
    return text


def extract_text_from_docx(path):
    doc = Document(path)
    text = ""
    for para in doc.paragraphs:
        text += para.text + " "
    return text


def load_all_resumes(folder_path):
    resumes = []

    for file in os.listdir(folder_path):

        full_path = os.path.join(folder_path, file)

        if file.lower().endswith(".pdf"):
            text = extract_text_from_pdf(full_path)

        elif file.lower().endswith(".docx"):
            text = extract_text_from_docx(full_path)

        else:
            continue

        resumes.append({
            "file_name": file,
            "text": text
        })

    return resumes