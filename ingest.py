import os

print(os.path.exists("data/sample.pdf"))
print(os.path.isfile("data/sample.pdf"))
from pypdf import PdfReader
from utils import chunk_text, build_faiss_index
import pickle


def load_pdf(file_path):
    reader = PdfReader(file_path)
    text = ""

    for page in reader.pages:
        text += page.extract_text()

    return text


if __name__ == "__main__":
    print("Reading PDF...")

    text = load_pdf(r"C:\Users\acer\OneDrive\Documents\docqa.intern\data\sample.pdf")

    print("Chunking text...")
    chunks = chunk_text(text)

    print("Building FAISS index...")
    index, chunks = build_faiss_index(chunks)

    # save index
    import faiss
    faiss.write_index(index, "index.faiss")

    # save chunks
    with open("chunks.pkl", "wb") as f:
        pickle.dump(chunks, f)

    print("Done! Index created.")
    from pypdf import PdfReader
from utils import chunk_text, build_faiss_index
import faiss
import pickle


def load_pdf(file_path):
    reader = PdfReader(file_path)
    text = ""

    for page in reader.pages:
        extracted = page.extract_text()

        if extracted:
            text += extracted

    return text


if __name__ == "__main__":
    print("Reading PDF...")

    text = load_pdf("data/sample.pdf")

    print("Chunking text...")
    chunks = chunk_text(text)

    print("Building FAISS index...")
    index, chunks = build_faiss_index(chunks)

    faiss.write_index(index, "index.faiss")

    with open("chunks.pkl", "wb") as f:
        pickle.dump(chunks, f)

    print("Done! Index created.")