def test_embedding_generation():

    from backend.embeddings import create_embeddings

    texts = [
        "Transformer architecture uses attention",
        "RAG retrieves documents before generation"
    ]

    embeddings = create_embeddings(texts)

    assert embeddings is not None
    assert len(embeddings) == 2