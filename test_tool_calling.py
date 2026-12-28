
from langchain_ollama import ChatOllama
from app.tools.product_tools import search_products

llm = ChatOllama(
    model="qwen2.5:1.5b",
    temperature=0
)

llm_with_tools = llm.bind_tools([search_products])

messages = [
    (
        "user",
        "Find me a laptop under 60000"
    )
]

# Ask Qwen to select a tool
response = llm_with_tools.invoke(messages)

# Execute the requested tool
for tool_call in response.tool_calls:

    if tool_call["name"] == "search_products":

        result = search_products.invoke(
            tool_call["args"]
        )

        # Send tool execution result back to Qwen
        messages.append(response)

        from langchain_core.messages import ToolMessage

        messages.append(
            ToolMessage(
                content=str(result),
                tool_call_id=tool_call["id"]
            )
        )

# Ask Qwen to generate the final answer
final_response = llm_with_tools.invoke(messages)

print("\nOrderPilot AI:")
print(final_response.content)
