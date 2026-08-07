import uuid
import chromadb
from backend.embeddings import EmbeddingGenerator


class VectorStore:

    def __init__(self):
        self.client = chromadb.PersistentClient(path="database")

        self.collection = self.client.get_or_create_collection(
            name="researchmind"
        )

        self.embedder = EmbeddingGenerator()

    def add_documents(self, chunks, embeddings):

        ids = []
        documents = []
        metadatas = []
        vectors = embeddings.tolist()

        for chunk in chunks:

            ids.append(str(uuid.uuid4()))

            documents.append(chunk["content"])

            metadatas.append({
                "page": chunk["page"],
                "source": chunk["source"]
            })

        self.collection.add(
            ids=ids,
            documents=documents,
            embeddings=vectors,
            metadatas=metadatas
        )

    def search(self, embedding, k=5):

        return self.collection.query(
            query_embeddings=[embedding.tolist()],
            n_results=k
        )

    def retrieve(self, question, k=5):

        embedding = self.embedder.generate_embeddings(
            [question]
        )[0]

        return self.collection.query(
            query_embeddings=[embedding.tolist()],
            n_results=k
        )