from openai import OpenAI
import numpy as np

client = OpenAI()

documents = [
    "RAG combines retrieval with generation using embeddings.",
    "Prompt engineering improves output reliability.",
    "Embeddings convert text into numerical vectors for similarity search."
]

def embed(text):
    return client.embeddings.create(
        model="text-embedding-3-small",
        input=text
    ).data[0].embedding

doc_embeddings = [embed(doc) for doc in documents]

query = "What is RAG?"
query_embedding = embed(query)

scores = [np.dot(query_embedding, d) for d in doc_embeddings]
best_match = documents[scores.index(max(scores))]

print("Best answer:", best_match)
