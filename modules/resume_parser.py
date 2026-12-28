
from pypdf import PdfReader
from docx import Document


def extract_resume_text(resume):

    resume_text = ""

    if resume.name.lower().endswith(".pdf"):

        pdf = PdfReader(resume)

        for page in pdf.pages:
            resume_text += page.extract_text() or ""

    elif resume.name.lower().endswith(".docx"):

        document = Document(resume)

        for paragraph in document.paragraphs:
            resume_text += paragraph.text + "\n"

    return resume_text
