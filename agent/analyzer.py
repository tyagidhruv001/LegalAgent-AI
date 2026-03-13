def analyze_legal_text(docs):

    combined_text = ""

    for d in docs:
        combined_text += d["text"] + "\n"

    # limit context so LLM doesn't explode
    return combined_text[:4000]