import fitz
import os
import json

INPUT_FOLDER = "data/raw/judgments"
OUTPUT_FILE = "data/processed/judgments.json"

CHUNK_SIZE = 800  # words per chunk

docs = []

for filename in os.listdir(INPUT_FOLDER):

    if filename.lower().endswith(".pdf"):

        path = os.path.join(INPUT_FOLDER, filename)
        print("Reading:", filename)

        doc = fitz.open(path)

        text = ""

        for page in doc:
            page_text = page.get_text()
            if page_text:
                text += page_text

        words = text.split()

        # split into chunks
        for i in range(0, len(words), CHUNK_SIZE):

            chunk_words = words[i:i + CHUNK_SIZE]
            chunk_text = " ".join(chunk_words)

            docs.append({
                "source": filename,
                "chunk_id": i // CHUNK_SIZE,
                "text": chunk_text
            })

print("Total chunks:", len(docs))

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(docs, f, indent=2)

print("Saved chunks to:", OUTPUT_FILE)