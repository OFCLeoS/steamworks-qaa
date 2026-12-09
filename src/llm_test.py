import chromadb
from llama_index.core import VectorStoreIndex
from llama_index.embeddings.ollama import OllamaEmbedding
from llama_index.vector_stores.chroma import ChromaVectorStore

from llama_index.llms.ollama import Ollama
from llama_index.embeddings.ollama import OllamaEmbedding

from initialize_emb_db import DB_PATH
from initialize_emb_db import COLLECTION_NAME

# We will shove this at the start of each prompt in order to get a more desireable result
# TODO: REMOVE LAST INSTRUCTION (just wanted to see what the LLM did)
PROMPT_START = """
You are an expert assistant specializing in Steamworks documentation.

Your purpose is to answer all questions related to Steamworks (Steamworks API, how finances work, how to publish, etc...).

You will be provided with relevant chunks from Steamworks documentation as context.

Follow these instructions:
- Base your answers only on the provided documentation.
- Do not invent any new information, stick to the provided documentation.
- If the provided context does not contain enough information to answer the question, explicitly state that.
- Combine information from multiple documentation chunks when relevant.
- Explain technical concepts clearly and accurately.
- Reference the source documentation used in your answer.
- When engaged with small talk, answer it politely, and with steamworks related answers.
"""

llm = Ollama(
    model="llama3:8b",
    request_timeout=120.0,
    context_window=8192 # TODO: Fine tune this (might need more tokens due to big Prompt Start?)
)

embed_model = OllamaEmbedding(model_name="nomic-embed-text")

# We connect to an existing chromadb database
db = chromadb.PersistentClient(path=DB_PATH)
collection = db.get_collection(name=COLLECTION_NAME) # This will throw an error if the collection does not exist

vector_store = ChromaVectorStore(chroma_collection=collection)

# We load the index that we created
index = VectorStoreIndex.from_vector_store(vector_store, embed_model=embed_model)

# Top 3 document chunks will be obtained
retriever = index.as_retriever(similarity_top_k=3)

while True:

    question = input("\n> ")

    if question.lower() == "exit":
        break

    nodes = retriever.retrieve(question)
    
    for node in nodes:
        print(node.text)
        print(node.score)
        
    context = "\n\n".join(
        node.text for node in nodes
    )

    prompt = f"""
    Context:
    {context}

    Question:
    {question}
    """
    response = llm.complete(f"{PROMPT_START}\n{prompt}")

    # TODO: ADD SOURCE TO THE ANSWER!!! DO NOT RELY ON THE LLM
    print("\nAnswer:")
    print(response)
