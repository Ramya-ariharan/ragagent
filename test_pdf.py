from services.retriver import get_retriever

retriever = get_retriever()

query = "Can I get a refund for a gift card?"

results = retriever.invoke(query)

print(f"Retrieved {len(results)} documents\n")

for i, doc in enumerate(results, start=1):

    print("=" * 60)
    print(f"RESULT {i}")
    print("=" * 60)

    print("SOURCE:", doc.metadata.get("source"))

    print("\nCONTENT:")
    print(doc.page_content[:500])

    print()