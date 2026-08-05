import fitz
from pathlib import Path


class PDFParser:
    def __init__(self, chunk_size: int = 500):
        self.chunk_size = chunk_size

    def extract_text(self, pdf_path: str):
        document = fitz.open(pdf_path)
        pages = []

        try:
            for page_number, page in enumerate(document, start=1):
                text = page.get_text("text").strip()

                if text:
                    pages.append({
                        "page": page_number,
                        "text": text
                    })
        finally:
            document.close()

        return pages

    def chunk_text(self, pages):
        chunks = []

        for page in pages:
            text = page["text"]

            for i in range(0, len(text), self.chunk_size):
                chunk = text[i:i + self.chunk_size].strip()

                if chunk:
                    chunks.append({
                        "page": page["page"],
                        "content": chunk
                    })

        return chunks


if __name__ == "__main__":
    parser = PDFParser(chunk_size=500)

    pdf_folder = Path("../data/sources")

    pdf_files = list(pdf_folder.glob("*.pdf"))

    if not pdf_files:
        print("No PDF files found.")
    else:
        total_chunks = 0

        for pdf in pdf_files:
            print(f"\nProcessing: {pdf.name}")

            pages = parser.extract_text(str(pdf))
            chunks = parser.chunk_text(pages)

            print(f" Pages : {len(pages)}")
            print(f" Chunks: {len(chunks)}")

            total_chunks += len(chunks)

        print("\n========================")
        print(f"Processed {len(pdf_files)} PDFs")
        print(f"Total Chunks: {total_chunks}")