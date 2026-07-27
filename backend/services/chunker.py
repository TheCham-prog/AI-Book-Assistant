"""
chunker.py

Reads a PDF using PyPDF2 and converts it into chunks
that can later be stored in SQLite and indexed by FAISS.
"""

from PyPDF2 import PdfReader


# ==========================================
# Extract text from every page
# ==========================================

def extract_pdf_text(filepath):
    """
    Returns:
        pages = [
            {
                "page":1,
                "text":"...."
            },
            ...
        ]
    """

    reader = PdfReader(filepath)

    pages = []

    for page_number, page in enumerate(reader.pages, start=1):

        text = page.extract_text()

        if text is None:
            text = ""

        text = text.replace("\n", " ")

        pages.append({

            "page": page_number,

            "text": text

        })

    return pages


# ==========================================
# Split text into chunks
# ==========================================

def chunk_text(
        text,
        chunk_size=1000,
        overlap=200
):
    """
    Splits long text into overlapping chunks.

    Example

    Chunk 1 : 0-1000

    Chunk 2 : 800-1800

    Chunk 3 : 1600-2600
    """

    chunks = []

    start = 0

    while start < len(text):

        end = start + chunk_size

        chunks.append(text[start:end])

        start += chunk_size - overlap

    return chunks


# ==========================================
# Convert whole PDF into chunks
# ==========================================

def chunk_pdf(
        filepath,
        chunk_size=1000,
        overlap=200
):

    pages = extract_pdf_text(filepath)

    all_chunks = []

    chunk_number = 1

    for page in pages:

        page_chunks = chunk_text(

            page["text"],

            chunk_size,

            overlap

        )

        for chunk in page_chunks:

            all_chunks.append({

                "chunk_number": chunk_number,

                "page_number": page["page"],

                "text": chunk

            })

            chunk_number += 1

    return all_chunks