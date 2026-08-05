from pathlib import Path

from backend.parser import PDFParser
from backend.embeddings import EmbeddingGenerator
from backend.vector_store import VectorStore


def main():
    parser = PDFParser(chunk_size=500)
    embedder = EmbeddingGenerator()
    store = VectorStore()

    pdf_folder = Path("data/sources")
    pdf_files = list(pdf_folder.glob("*.pdf"))

    if not pdf_files:
        print("No PDF files found.")
        return

    all_chunks = []

    print(f"Found {len(pdf_files)} PDF(s)\n")

    for pdf in pdf_files:
        print(f"Processing {pdf.name}...")

        pages = parser.extract_text(str(pdf))
        chunks = parser.chunk_text(pages)

        # Store source filename with each chunk
        for chunk in chunks:
            chunk["source"] = pdf.name

        all_chunks.extend(chunks)

    print(f"\nTotal chunks: {len(all_chunks)}")

    texts = [chunk["content"] for chunk in all_chunks]

    print("Generating embeddings...")
    embeddings = embedder.generate_embeddings(texts)

    print("Saving to ChromaDB...")
    store.add_documents(all_chunks, embeddings)

    print("\nDone!")
    print(f"Indexed {len(all_chunks)} chunks.")


if __name__ == "__main__":
    main()