from PyPDF2 import PdfReader


def read_pdf(filepath):

    reader = PdfReader(filepath)

    text = ""

    for page in reader.pages:

        page_text = page.extract_text()

        if page_text:

            text += page_text + "\n"

    return text

def read_page(filepath, page_number):

    reader = PdfReader(filepath)

    if page_number < 0 or page_number >= len(reader.pages):
        return ""

    page = reader.pages[page_number]

    return page.extract_text()

def read_chapter(filepath, start_page, end_page):

    reader = PdfReader(filepath)

    text = ""

    for i in range(start_page, end_page + 1):

        if i < len(reader.pages):

            page = reader.pages[i]

            page_text = page.extract_text()

            if page_text:

                text += page_text + "\n"

    return text