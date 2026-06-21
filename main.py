import faiss
import pickle
from utils import search_index, ask_llm


# load index
index = faiss.read_index("index.faiss")

# load chunks
with open("chunks.pkl", "rb") as f:
    chunks = pickle.load(f)


print("📄 Document Q&A System Ready!")
print("Type 'exit' to stop\n")

while True:
    question = input("Ask a question: ")

    if question.lower() == "exit":
        break

    results = search_index(question, index, chunks)

    context = "\n".join(results)

    answer = ask_llm(question, context)

    print("\n🤖 Answer:\n", answer)
    print("\n" + "-"*50 + "\n")
    import faiss
import pickle
from utils import search_index, ask_llm


index = faiss.read_index("index.faiss")

with open("chunks.pkl", "rb") as f:
    chunks = pickle.load(f)


print("📄 Document Q&A System Ready!")
print("Type 'exit' to stop.\n")

while True:
    question = input("Ask a question: ")

    if question.lower() == "exit":
        break

    results = search_index(question, index, chunks)

    context = "\n".join(results)

    answer = ask_llm(question, context)

    print("\n🤖 Answer:")
    print(answer)

    print("\n" + "-" * 50 + "\n")