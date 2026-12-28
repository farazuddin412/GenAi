from app.agent.order_agent import chat_with_orderpilot

response = chat_with_orderpilot(
    "Find me a laptop under 60000"
)

print("\nOrderPilot AI:")
print(response)