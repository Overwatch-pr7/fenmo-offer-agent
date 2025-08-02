import pdfplumber

def extract_chunks_from_pdf(pdf_path: str) -> list:
    chunks = []
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if text:
                # Break at paragraph level or section headings
                page_chunks = [chunk.strip() for chunk in text.split('\n\n') if len(chunk.strip()) > 80]
                chunks.extend(page_chunks)
    return chunks
