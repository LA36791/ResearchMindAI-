from sentence_transformers import SentenceTransformer


class EmbeddingGenerator:
    def __init__(self):
        # Lightweight and high-quality embedding model
        self.model = SentenceTransformer("all-MiniLM-L6-v2")

    def generate_embeddings(self, texts):
        """
        Generate embeddings for a list of text strings.

        Args:
            texts (list[str]): List of text chunks.

        Returns:
            numpy.ndarray: Embedding vectors.
        """
        return self.model.encode(
            texts,
            convert_to_numpy=True,
            show_progress_bar=False
        )
def create_embeddings(texts):
    """
    Wrapper function for generating embeddings.
    Used by tests and external modules.
    """
    generator = EmbeddingGenerator()
    return generator.generate_embeddings(texts)