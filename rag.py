from ollama import chat
from search_embeddings import get_top_k_chunks

def ask_question(query):

    chunks = get_top_k_chunks(query)

    context = "\n\n".join(
        [chunk["chunk"] for chunk in chunks]
    )

    prompt = f"""
You are a document question answering assistant.

Answer ONLY from the provided context.

If the answer is not found in the context, say:

"I could not find the answer in the document."

Context:
{context}

Question:
{query}
"""

    response = chat(
        model="llama3.1:8b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"], chunks