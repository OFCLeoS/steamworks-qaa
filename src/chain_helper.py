from llama_index.llms.ollama import Ollama
from llama_index.core.llms import ChatMessage

def generate_output(llm: Ollama, system_prompt: str, user_prompt : str):
    response = llm.chat([
    ChatMessage(
        role="system",
        content=system_prompt
    ),
    ChatMessage(
        role="user",
        content=user_prompt
    )
    ])

    return response.message.content

def generate_json_output(llm: Ollama, system_prompt: str, user_prompt : str, schema):
    response = llm.chat([
    ChatMessage(
        role="system",
        content=system_prompt
    ),
    ChatMessage(
        role="user",
        content=user_prompt
    )
    ], format = schema)

    return response.message.content