from services.retriver import get_retriever
from services.llm import get_llm


def ask_question(question):

    # Get retriever
    retriever = get_retriever()

    # Retrieve relevant chunks
    docs = retriever.invoke(question)

    # Extract sources
    sources = list(
        set(
            doc.metadata.get("source", "Unknown")
            for doc in docs
        )
    )

    # Build context
    context = "\n\n".join(
        doc.page_content
        for doc in docs
    )

    # Prompt
    prompt = f"""
You are an Ecommerce Policy Assistant.

Instructions:
1. Answer ONLY using the provided context.
2. Give a professional customer-support style answer.
3. Summarize the policy instead of copying large chunks.
4. If the answer is not available in the context, respond with exactly:

ESCALATE

Context:
{context}

Question:
{question}
"""

    # Get LLM
    llm = get_llm()

    # Generate response
    response = llm.invoke(prompt)

    answer = response.content.strip()

    if "ESCALATE" in answer:
        return {
            "answer": "No matching policy was found. Please escalate to a human support agent.",
            "sources": sources,
            "escalate": True
        }

    return {
        "answer": answer,
        "sources": sources,
        "escalate": False
    }