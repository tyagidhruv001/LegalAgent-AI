import ollama

def generate_answer(query, context, mode):

    system_prompt = """
You are a legal research assistant.
Answer questions only using the provided legal context.
If information is unclear, say so.
Provide clear explanations and mention the case name if possible.
"""

    response = ollama.chat(
        model="llama3",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"Context:\n{context}\n\nQuestion:\n{query}"}
        ]
    )

    return response["message"]["content"]