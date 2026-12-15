
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

def create_embeddings(chunks):
    return model.encode(chunks)

def search_context(question, chunks, embeddings, top_k=3):
    question_embedding = model.encode([question])

    similarities = cosine_similarity(
        question_embedding, embeddings
    )[0]

    top_indices = similarities.argsort()[-top_k:][::-1]

    results = [chunks[i] for i in top_indices]

    return "\n".join(results)
