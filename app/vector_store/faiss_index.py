import faiss
import numpy as np

dimension = 1536
index = faiss.IndexFlatL2(dimension)
documents = []

def add_document(embedding, text):
    index.add(np.array([embedding]).astype("float32"))
    documents.append(text)

def search(query_embedding, k=3):
    _, results = index.search(
        np.array([query_embedding]).astype("float32"), k
    )
    return [documents[i] for i in results[0]]
