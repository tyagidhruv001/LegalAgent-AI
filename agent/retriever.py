from sentence_transformers import SentenceTransformer
import faiss
import json
import numpy as np

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

index = faiss.read_index("embeddings/legal.index")

with open("data/processed/judgments.json", "r", encoding="utf-8") as f:
    docs = json.load(f)

def retrieve(query, k=3):

    q_emb = model.encode([query])
    distances, indices = index.search(np.array(q_emb), k)

    results = []

    for i in indices[0]:
        results.append(docs[i])

    return results