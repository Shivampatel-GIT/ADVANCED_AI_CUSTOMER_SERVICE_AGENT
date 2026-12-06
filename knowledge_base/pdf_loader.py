
from pathlib import Path
from pypdf import PdfReader


def load_pdf_documents(folder="knowledge_base/policies"):

    documents = []

    for pdf_path in Path(folder).glob("*.pdf"):

        reader = PdfReader(str(pdf_path))

        for page_number, page in enumerate(reader.pages, start=1):

            text = page.extract_text() or ""

            if text.strip():

                documents.append({
                    "source": pdf_path.name,
                    "page": page_number,
                    "content": text
                })

    return documents
