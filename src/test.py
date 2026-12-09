from llama_index.embeddings.ollama import OllamaEmbedding

embed_model = OllamaEmbedding(
    model_name="nomic-embed-text"
)

# Test document embedding
embedding = embed_model.get_text_embedding(
    "This is a test document."
)

print("Embedding type:", type(embedding))
print("Embedding length:", len(embedding))
print("First 5 values:", embedding[:5])

# Test query embedding
query_embedding = embed_model.get_query_embedding(
    "What is this document about?"
)

print("\nQuery embedding type:", type(query_embedding))
print("Query embedding length:", len(query_embedding))
print("First 5 values:", query_embedding[:5])