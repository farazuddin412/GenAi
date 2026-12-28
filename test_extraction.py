
from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="qwen2.5:1.5b",
    temperature=0
)

prompt = """
Extract the product category and maximum budget
from the customer's message.

Convert k into thousands.

Return ONLY valid JSON with these keys:
- category
- max_price

Customer message:
Find me a laptop under 60k.
"""

response = llm.invoke(prompt)

print(response.content)
