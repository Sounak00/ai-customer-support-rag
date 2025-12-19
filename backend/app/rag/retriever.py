from app.rag.embedder import embed

def retrieve(vector_store, query, top_k=3):
    query_embedding = embed([query])
    return vector_store.search(query_embedding, top_k)
