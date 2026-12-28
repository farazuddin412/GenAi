
import json

from langchain_ollama import ChatOllama
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    ToolMessage,
)

from app.tools.product_tools import search_products


llm = ChatOllama(
    model="qwen2.5:1.5b",
    temperature=0
)

tools = [search_products]

llm_with_tools = llm.bind_tools(tools)


SYSTEM_PROMPT = """
You are OrderPilot AI, a product and order assistant.

Rules:
1. Use the search_products tool for product searches.
2. Only recommend products returned by the tool.
3. Product prices are in Indian Rupees (INR).
4. Never invent product names, prices, ratings, specifications,
   warranties, stock availability, or discounts.
5. If the tool returns no products, clearly tell the user
   that no matching products were found in the catalogue.
6. Only use information present in the tool results.
7. Keep responses clear and concise.
"""


def chat_with_orderpilot(user_message: str) -> str:

    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(content=user_message),
    ]

    # Ask the model whether a tool is required.
    response = llm_with_tools.invoke(messages)

    # No tool required.
    if not response.tool_calls:
        return response.content

    # Add the assistant's tool-call message to conversation history.
    messages.append(response)

    # Execute requested tools.
    for tool_call in response.tool_calls:

        if tool_call["name"] == "search_products":

            result = search_products.invoke(
                tool_call["args"]
            )

            print("PRODUCT MATCH COUNT:", len(result))

            messages.append(
                ToolMessage(
                    content=json.dumps(
                        result,
                        ensure_ascii=False
                    ),
                    tool_call_id=tool_call["id"]
                )
            )

    # Generate the final answer using actual tool results.
    final_response = llm.invoke(messages)

    return final_response.content
