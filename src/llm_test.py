from llama_index.llms.ollama import Ollama

# Connect to the locally running Llama 3 model
llm = Ollama(
    model="llama3:8b",
    request_timeout=120.0
)

# Send a prompt
response = llm.complete(
    "Explain what Steamworks achievements are."
)

print(response)