
from langchain_ollama import ChatOllama

# Initialize the local language model
llm = ChatOllama(
    model="qwen2.5:1.5b",
    temperature=0.3
)

# Send a message
response = llm.invoke(
    "You are OrderPilot AI. Explain how you can help customers track orders."
)

print(response.content)
