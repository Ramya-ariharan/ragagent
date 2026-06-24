# test_rag.py

from services.rag import ask_question

question = input("Ask Question: ")

answer = ask_question(question)

print("\nAnswer:")
print(answer)