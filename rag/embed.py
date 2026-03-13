from sentence_transformers import SentenceTransformer
import faiss
import json
import numpy as np

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

with open("data/processed/judgments.json", "r", encoding="utf-8") as f:
    docs = json.load(f)

texts = [d["text"] for d in docs]

print("Embedding", len(texts), "chunks")

embeddings = model.encode(texts)

embeddings = np.array(embeddings)

dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)
index.add(embeddings)

faiss.write_index(index, "embeddings/legal.index")

print("FAISS index created with", len(texts), "chunks")