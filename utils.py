import os
import numpy as np
import faiss
from dotenv import load_dotenv
from openai import OpenAI
from sentence_transformers import SentenceTransformer

load_dotenv()

# OpenRouter client
client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

# Local embedding model (free)
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")


# -------- TEXT CHUNKING --------
def chunk_text(text, chunk_size=800):
    words = text.split()
    chunks = []

    for i in range(0, len(words), chunk_size):
        chunk = " ".join(words[i:i + chunk_size])
        chunks.append(chunk)

    return chunks


# -------- EMBEDDINGS --------
def get_embedding(text):
    return embedding_model.encode(text)


# -------- BUILD VECTOR DB --------
def build_faiss_index(chunks):
    embeddings = np.array(
        [get_embedding(chunk) for chunk in chunks]
    ).astype("float32")

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings)

    return index, chunks


# -------- SEARCH --------
def search_index(query, index, chunks, k=3):
    query_embedding = np.array(
        [get_embedding(query)]
    ).astype("float32")

    distances, indices = index.search(query_embedding, k)

    return [chunks[i] for i in indices[0]]


# -------- ANSWER USING OPENROUTER --------
def ask_llm(question, context):
    response = client.chat.completions.create(
        model="openai/gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": (
                    "Answer only from the provided context. "
                    "If the answer is not in the context, say "
                    "'I could not find that information in the document.'"
                ),
            },
            {
                "role": "user",
                "content": f"Context:\n{context}\n\nQuestion:\n{question}",
            },
        ],
    )

    return response.choices[0].message.content