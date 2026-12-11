import chromadb
from llama_index.core import VectorStoreIndex
from llama_index.embeddings.ollama import OllamaEmbedding
from llama_index.vector_stores.chroma import ChromaVectorStore

from llama_index.core.llms import ChatMessage
from llama_index.llms.ollama import Ollama
from llama_index.embeddings.ollama import OllamaEmbedding

from initialize_emb_db import DB_PATH
from initialize_emb_db import COLLECTION_NAME

import prompt_chaining as p
from chain_helper import generate_output
from chain_helper import generate_json_output

import json

BASE_TEMP = 0.2

llm = Ollama(
    model="llama3:8b",
    request_timeout=120.0,
    context_window=32768, # Big context window due to RAG AND prompt chaining
    temperature= BASE_TEMP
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

def start_session():
    while True:

        question = input("\n\n> ")
        
        if question.lower() == "exit":
            break
        print("Generating...")
        print()

        # Prompt Chaining Starts here
        query_understanding = generate_output(llm, p.get_query_understanding_system_prompt(),question)
        llm.temperature = 0.05 # Structured output, we went with a low temperature
        query_transformation = generate_json_output(llm, p.get_query_transformation_system_prompt(),p.get_query_transformation_user_prompt(question, query_understanding), p.QUERY_TRANSFORMATION_SCHEMA)
        llm.temperature = BASE_TEMP
        
        # We really only used the assertion to keep the IDE quiet
        assert query_transformation is not None
        qt_json = json.loads(query_transformation)
        
        sources = []
        contexts = []

        for query in qt_json["queries"]:
            results = retriever.retrieve(query)
            contexts.extend(results)
            
        for node in contexts:
            metadata = node.metadata
            file_path = metadata.get("file_path")
            # This is not very efficient
            with open(file_path, "r", encoding="utf-8") as file:
                file.readline()  # We skip first line
                source = file.readline().split("source:", 1)[1].strip()
                if (source not in sources):
                    sources.append(f"- {source}")

        context = "\n\n".join(node.text for node in contexts)
        
        context_analysis = generate_output(llm, p.get_context_analysis_system_prompt(), p.get_context_analysis_user_prompt(question, query_understanding, context))
        
        # print(f"Query Understanding:\n{query_understanding}\n---------\nQuery Transformation:\n{query_transformation}\n---------\nContext Analysis:\n{context_analysis}")
        
        # print(f"Final: {p.get_final_user_prompt(question,query_understanding,context_analysis, context)}")

        print("\nAnswer:")
        for r in llm.stream_chat([
            ChatMessage(role = "system", content = p.get_final_system_prompt()),
            ChatMessage(role = "user", content = p.get_final_user_prompt(question,query_understanding, context_analysis, context))]):
            print(r.delta, end="", flush=True)

        
        print(f"\nSources:\n{"\n".join(source for source in sources)}")
        
# We will use this for comparisons (It's a duplicate of the above, just without the typewritter effect)!
def generate(question):
    # Prompt Chaining Starts here
    query_understanding = generate_output(llm, p.get_query_understanding_system_prompt(),question)
    llm.temperature = 0.05 # Structured output, we went with a low temperature
    query_transformation = generate_json_output(llm, p.get_query_transformation_system_prompt(),p.get_query_transformation_user_prompt(question, query_understanding), p.QUERY_TRANSFORMATION_SCHEMA)
    llm.temperature = BASE_TEMP
    
    # We really only used the assertion to keep the IDE quiet
    assert query_transformation is not None
    qt_json = json.loads(query_transformation)
    
    sources = []
    contexts = []

    for query in qt_json["queries"]:
        results = retriever.retrieve(query)
        contexts.extend(results)
        
    for node in contexts:
        metadata = node.metadata
        file_path = metadata.get("file_path")
        # This is not very efficient
        with open(file_path, "r", encoding="utf-8") as file:
            file.readline()  # We skip first line
            source = file.readline().split("source:", 1)[1].strip()
            if (source not in sources):
                sources.append(f"- {source}")

    context = "\n\n".join(node.text for node in contexts)
    
    context_analysis = generate_output(llm, p.get_context_analysis_system_prompt(), p.get_context_analysis_user_prompt(question, query_understanding, context))

    return generate_output(llm, p.get_final_system_prompt(), p.get_final_user_prompt(question,query_understanding, context_analysis, context))
    
# Retrieves only contexts (for comparison only)
def get_contexts_only(question):
    # Prompt Chaining Starts here
    query_understanding = generate_output(llm, p.get_query_understanding_system_prompt(),question)
    llm.temperature = 0.05 # Structured output, we went with a low temperature
    query_transformation = generate_json_output(llm, p.get_query_transformation_system_prompt(),p.get_query_transformation_user_prompt(question, query_understanding), p.QUERY_TRANSFORMATION_SCHEMA)
    llm.temperature = BASE_TEMP
    
    # We really only used the assertion to keep the IDE quiet
    assert query_transformation is not None
    qt_json = json.loads(query_transformation)
    
    contexts = []
    
    # Array of paths that have been added to results.
    paths = []

    for query in qt_json["queries"]:
        results = retriever.retrieve(query)
        contexts.extend(results)
        
    results = []
    
    for node in contexts:
        metadata = node.metadata
        file_path = metadata.get("file_path")
        if file_path not in paths:
            paths.append(file_path)
            results.append({"id": file_path, "text" : node.text})

    return results

if __name__ == "__main__":
    start_session()