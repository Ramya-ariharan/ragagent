# services/pdf_loader.py

from pypdf import PdfReader
import os

DOCS_FOLDER = "documents"

def load_all_pdfs():
    documents = []

    for file in os.listdir(DOCS_FOLDER):
        if file.endswith(".pdf"):
            path = os.path.join(DOCS_FOLDER, file)

            reader = PdfReader(path)

            text = ""

            for page in reader.pages:
                text += page.extract_text() + "\n"

            documents.append({
                "source": file,
                "content": text
            })

    return documents