import os
import pickle
import faiss
import numpy as np

from parser import PDFParser
from embeddings import EmbeddingGenerator
from utils import get_pdf_files, ensure_directory


class RAGEngine:
    def __init__(self):
        self.parser = PDFParser()
        self.embedding_model = EmbeddingGenerator()

        self.index = None
        self.metadata = []

        self.vectorstore_path = "vectorstore"
        ensure_directory(self.vectorstore_path)

    def build_index(self, data_folder="data/sources"):
        """
        Build a FAISS index from all PDFs inside data/sources.
        """

        pdf_files = get_pdf_files(data_folder)

        if not pdf_files:
            raise Exception("No PDF files found in data/sources.")

        all_chunks = []

        for pdf in pdf_files:

            pages = self.parser.extract_text(pdf)
            chunks = self.parser.chunk_text(pages)

            for chunk in chunks:

                self.metadata.append({
                    "source": os.path.basename(pdf),
                    "page": chunk["page"],
                    "content": chunk["content"]
                })

                all_chunks.append(chunk["content"])

        embeddings = self.embedding_model.generate_embeddings(all_chunks)

        embeddings = np.array(embeddings).astype("float32")

        faiss.normalize_L2(embeddings)

        dimension = embeddings.shape[1]

        self.index = faiss.IndexFlatIP(dimension)
        self.index.add(embeddings)

        faiss.write_index(
            self.index,
            os.path.join(self.vectorstore_path, "research.index")
        )

        with open(
            os.path.join(self.vectorstore_path, "metadata.pkl"),
            "wb"
        ) as f:
            pickle.dump(self.metadata, f)

        return {
            "documents": len(pdf_files),
            "chunks": len(all_chunks)
        }