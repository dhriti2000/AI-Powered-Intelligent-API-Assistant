from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")

with open("api_docs.txt", "r", encoding="utf-8") as file:
    documents = [
        doc.strip()
        for doc in file.read().split("\n\n")
        if doc.strip()
    ]

embeddings = model.encode(documents)

def search_docs(query):

    query_embedding = model.encode([query])

    scores = cosine_similarity(
        query_embedding,
        embeddings
    )[0]

    best_index = np.argmax(scores)

    return documents[best_index]