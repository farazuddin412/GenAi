
import json

from langchain_ollama import ChatOllama
from app.tools.product_tools import search_products


llm = ChatOllama(
    model="qwen2.5:1.5b",
    temperature=0
)

# Customer message
user_message = "Find me a laptop under 60k"

# Step 1: Extract structured information
prompt = f"""
Extract category and max_price from this message.

Rules:
- Convert k into thousands.
- Return only valid JSON.
- category must be a string.
- max_price must be a number.

Message: {user_message}

Expected format:
{{"category": "laptop", "max_price": 60000}}
"""

response = llm.invoke(prompt)

print("RAW RESPONSE:", repr(response.content))
print("RESPONSE TYPE:", type(response.content))

# Step 2: Convert JSON string into Python dictionary
raw_response = response.content.strip()

# Remove Markdown code fences
if raw_response.startswith("```"):
    raw_response = raw_response.split("\n", 1)[1]
    raw_response = raw_response.rsplit("```", 1)[0]

arguments = json.loads(raw_response)

# Step 3: Call the Python search function
products = search_products.invoke({
    "category":arguments["category"],
    "max_price":arguments["max_price"]
})

# Step 4: Ask Qwen to explain actual results
final_prompt = f"""
Customer request: {user_message}

Available products:
{json.dumps(products, indent=2)}

Explain these products to the customer.
Only recommend products present in the supplied results.
"""

final_response = llm.invoke(final_prompt)

print(final_response.content)
