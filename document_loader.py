from pathlib import Path
import pymupdf


# Locate our documentation folder
DOCS_FOLDER = Path("docs")


def load_pdf(pdf_path):

    extracted_pages = []

    # Open the PDF
    with pymupdf.open(pdf_path) as doc:

        # Read every page
        for page_number, page in enumerate(doc, start=1):

            text = page.get_text().strip()

            if text:
                extracted_pages.append({
                    "text": text,
                    "source": str(pdf_path),
                    "page": page_number
                })

    return extracted_pages


def load_documents():

    all_documents = []

    # Find every PDF inside docs and its subfolders
    pdf_files = list(DOCS_FOLDER.rglob("*.pdf"))

    for pdf_path in pdf_files:

        pages = load_pdf(pdf_path)

        all_documents.extend(pages)

    return all_documents


if __name__ == "__main__":

    documents = load_documents()

    print(f"Total pages extracted: {len(documents)}")

    for document in documents:

        print("\nSource:", document["source"])
        print("Page:", document["page"])
        print("Text:", document["text"][:200])