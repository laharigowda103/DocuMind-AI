
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np


# Load the embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


def create_vector_database(chunks):

    texts = [chunk["text"] for chunk in chunks]

    embeddings = model.encode(
        texts,
        convert_to_numpy=True
    )

    embeddings = np.asarray(
        embeddings,
        dtype="float32"
    )

    faiss.normalize_L2(embeddings)

    index = faiss.IndexFlatIP(
        embeddings.shape[1]
    )

    index.add(embeddings)

    return index, chunks


def search_documents(question, index, chunks, top_k=4):

    query_embedding = model.encode(
        [question],
        convert_to_numpy=True
    )

    query_embedding = np.asarray(
        query_embedding,
        dtype="float32"
    )

    faiss.normalize_L2(query_embedding)

    scores, indices = index.search(
        query_embedding,
        min(top_k, len(chunks))
    )

    results = []

    for score, i in zip(scores[0], indices[0]):

        if i >= 0:

            results.append({
                "text": chunks[i]["text"],
                "page": chunks[i]["page"],
                "score": float(score)
            })

    return results
