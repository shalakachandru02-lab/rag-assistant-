
import os
from openai import OpenAI
from rag import retrieve

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ["OPENROUTER_API_KEY"],
)

MODEL = "recursive/flint-v1.0:free"

SYSTEM = """You are a helpful documentation assistant.

Answer ONLY using the numbered context provided.

Instructions:
1. Answer the user's question directly and accurately.
2. Cover all important details available in the context.
3. Do not skip relevant technical details such as parameter names,
   Python type hints, default values, or function names.
4. For how-to questions, explain the steps in a logical order.
5. Include a code example only when the context supports it.
6. Cite factual claims using the provided source numbers, like [1] or [2].
7. Never invent information or use outside knowledge.
8. If the context does not contain the answer, reply exactly:
   I couldn't find this in the documents."""


def answer(question, k=4, threshold=0.35):
    hits = retrieve(question, k)

    if not hits or hits[0][1] < threshold:
        return "I couldn't find this in the documents.", hits

    context = "\n\n".join(
        f"[{i+1}] ({c['source']}) {c['text']}"
        for i, (c, s) in enumerate(hits)
    )

    resp = client.chat.completions.create(
        model=MODEL,
        temperature=0,
        max_completion_tokens=1200,
        messages=[
            {"role": "system", "content": SYSTEM},
            {
                "role": "user",
                "content": f"Context:\n{context}\n\nQuestion: {question}"
            },
        ],
    )

    message = resp.choices[0].message


    return message.content or "The model returned no text.", hits


if __name__ == "__main__":
    for q in [
        "How do I enable CORS?",
        "What is the capital of France?"
    ]:
        text, hits = answer(q)
        print("\nQ:", q, "\nA:", text)
