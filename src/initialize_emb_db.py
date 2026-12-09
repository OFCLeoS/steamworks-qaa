import chromadb

from llama_index.core import VectorStoreIndex
from llama_index.core import StorageContext
from llama_index.core import SimpleDirectoryReader

from llama_index.embeddings.ollama import OllamaEmbedding
from llama_index.vector_stores.chroma import ChromaVectorStore

DATA_PATH = "./data"
DB_PATH = "./embeddings"
COLLECTION_NAME = "steamworks"

# TODO: Make this run automatically?

def main():
    # We initialize the embedding model.
    # (NOTE: Ollama must be running and nomic-embed-text must be installed!)
    embed_model = OllamaEmbedding(model_name="nomic-embed-text")

    db = chromadb.PersistentClient(path=DB_PATH)
    collection = db.get_or_create_collection(name=COLLECTION_NAME)

    # Avoid accidentally inserting the same documents again.
    if collection.count() > 0:
        print("Collection already exists!")
        return

    # We Load the documents
    documents = SimpleDirectoryReader(DATA_PATH).load_data()
    print(f"Loaded {len(documents)} documents.")

    if not documents:
        print(f"No documents found in: {DATA_PATH}")
        return

    # Here, we connect LlamaIndex to ChromaDB.
    vector_store = ChromaVectorStore(chroma_collection=collection)
    storage_context = StorageContext.from_defaults(vector_store=vector_store)

    # Chunk documents, generate embeddings, and store them in ChromaDB.
    VectorStoreIndex.from_documents(documents, storage_context=storage_context, embed_model=embed_model)

    print("Database initialization complete!")
    print(f"Records in collection: {collection.count()}")


if __name__ == "__main__":
    main()